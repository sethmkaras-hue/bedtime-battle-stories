import json
import hashlib
import subprocess
from zipfile import ZipFile

import pytest
from fastapi.testclient import TestClient

from app import main, recordings, battles
from app.chapters.store import connection
from scripts import deployment as deploy, sync_audio as sync


def write(path, data):
    path.write_text(json.dumps(data))


def fixture(root, key, text, data=b"0123456789"):
    h = hashlib.sha256(data).hexdigest()
    src = hashlib.sha256(text.encode()).hexdigest()
    pair = key.split("-w")[0]
    entry = dict(
        story_id=key,
        matchup_id=pair,
        sha256=h,
        size=len(data),
        path=f"{h}/{key}.mp3",
        format="mp3",
        duration=20,
    )
    manifest = dict(
        schema_version=1,
        validation_status="review",
        audio_library_version="test",
        stories={key: entry},
        total_story_count=1,
        total_audio_files=1,
        total_bytes=len(data),
        total_duration_seconds=20,
    )
    write(root / "production_audio_manifest.json", manifest)
    row = dict(
        batch="batch_001",
        status="complete",
        validation="passed",
        story_id=key,
        source_sha256=src,
        audio_sha256=h,
    )
    bundle = root / "batch_001.zip"
    with ZipFile(bundle, "w") as z:
        z.writestr(key + ".mp3", data)
    report = dict(
        records={key: row},
        asset=bundle.name,
        verified=True,
        sha256=recordings.digest(bundle),
        bytes=bundle.stat().st_size,
    )
    write(
        root / "audio_manifest.json",
        dict(stories={key: row}, batches={"batch_001": report}),
    )
    return {key: (pair, src)}, entry


def test_activation_and_rollback(tmp_path, monkeypatch):
    monkeypatch.setenv("BBS_AUDIO_DIR", str(tmp_path))
    key = "aquatic-1-2-w1-v1"
    sources, entry = fixture(tmp_path, key, "abc")
    monkeypatch.setattr(recordings, "canonical", lambda: sources)
    monkeypatch.setattr(sync, "canonical", lambda: sources)

    def fetch(*args):
        return tmp_path / "batch_001.zip"

    sync.sync(tmp_path, sources, "first", fetch)
    assert recordings.catalog()[key] == entry
    sync.sync(tmp_path, sources, "first", lambda *_: pytest.fail("redownload"))
    _, second = fixture(tmp_path, key, "abc", b"changed")
    with pytest.raises(ValueError):
        sync.sync(
            tmp_path, sources, "second", lambda *_: (_ for _ in ()).throw(ValueError())
        )
    assert recordings.catalog()[key] == entry
    sync.sync(tmp_path, sources, "second", fetch)
    assert recordings.catalog()[key] == second
    sync.main("--rollback")
    assert recordings.catalog()[key] == entry
    assert recordings.media(tmp_path, second).read_bytes() == b"changed"
    p = tmp_path / "media" / entry["path"]
    p.unlink()
    p.symlink_to(tmp_path / "batch_001.zip")
    assert not recordings.media(tmp_path, entry)
    m = sync.read(tmp_path / "production_audio_manifest.json")
    m["stories"][key]["path"] = "../secret.mp3"
    with pytest.raises(ValueError):
        recordings.validate(m, sources)
    with pytest.raises(ValueError):
        recordings.validate(m, {})
    with pytest.raises(ValueError):
        recordings.unique([("id", 1), ("id", 2)])


def test_local_approved_chapter(tmp_path, monkeypatch):
    db = tmp_path / "test.sqlite3"
    monkeypatch.setattr(main, "DB", db)
    monkeypatch.setattr(main, "importer_root", lambda: tmp_path)
    monkeypatch.setenv("BBS_AUDIO_DIR", str(tmp_path))
    monkeypatch.setattr(
        main, "create_service", lambda: pytest.fail("started generator")
    )
    main.initialize_database()
    story = battles.Batch.validate_json(
        (battles.ROOT / "batches/001.json").read_bytes()
    )[0].model_copy(update={"review": "approved"})
    sources, entry = fixture(tmp_path, story.story_id, story.text)
    monkeypatch.setattr(recordings, "canonical", lambda: sources)
    monkeypatch.setattr(sync, "canonical", lambda: sources)
    sync.sync(tmp_path, sources, "one", lambda *_: tmp_path / "batch_001.zip")
    with connection(db) as c:
        battles.activate(c)
        battles.save(c, [story])
        local = dict(c.execute("SELECT reference_id,local_id FROM battle_roster"))
    ids = [local[story.first_id], local[story.second_id]]
    ids += [
        v
        for k, v in local.items()
        if battles.PROFILES[k]["environment"] == "terrestrial" and v not in ids
    ][:6]
    headers = {"X-Bedtime-Client": "app"}
    with TestClient(main.app, headers=headers) as client:
        assert client.get("/healthz").json()["recordings"] == 1
        health = client.get("/healthz/audio").json()
        assert health["available"] and health["eligible"] == health["matched_ids"] == 1
        assert client.post("/api/audio", json={}).status_code == 404
        state = client.post(
            "/api/story/tournaments", json=dict(creature_ids=ids, request_key="a" * 20)
        ).json()
        base = f"/api/story/tournaments/{state['id']}/battles/"
        url = base + state["chapter"]["battle_id"]
        r = client.post(
            url + "/begin",
            json=dict(skipped=True, desired_winner_id=local[story.winner_id]),
        ).json()
        assert r["status"] == "ready" and not r["simulation"]
        clip = r["audio"]["url"]
        assert story.story_id not in clip
        part = client.get(clip, headers={"Range": "bytes=2-4"})
        assert part.status_code == 206 and part.content == b"234"
        assert client.get(clip, headers={"Range": "bytes=50-"}).status_code == 416
        assert client.head(clip).headers["content-type"] == "audio/mpeg"
        path = recordings.media(tmp_path, entry)
        path.write_bytes(b"9876543210")
        assert client.get(clip).status_code == 404
        assert client.get(url).json()["audio"] is None
        path.unlink()
        health = client.get("/healthz/audio").json()
        assert health["missing_files"] == 1 and health["errors"]
        assert client.get(clip).status_code == 404
        assert client.post(url + "/complete").status_code == 200
        url2 = base + state["rounds"][0]["matches"][1]["battle_id"]
        fallback = client.post(url2 + "/begin", json={"skipped": True}).json()
        assert fallback["narrative"] and fallback["audio"] is None
        with connection(db) as c:
            assert not c.execute(
                "SELECT 1 FROM story_jobs WHERE kind='chapter'"
            ).fetchone()


def test_fast_forward_and_failed_health(tmp_path, monkeypatch):
    def run(*cmd):
        subprocess.run(["git", *cmd], cwd=tmp_path, check=True, capture_output=True)

    run("init", "-b", "main")
    run("config", "user.email", "test@example.org")
    run("config", "user.name", "Test")
    run("commit", "--allow-empty", "-m", "one")
    run("clone", "-q", ".", "live")
    live = tmp_path / "live"
    monkeypatch.setattr(deploy, "ROOT", live)
    monkeypatch.setattr(deploy, "STATE", tmp_path / "state")
    monkeypatch.setattr(deploy, "preflight", lambda _: None)
    calls = []

    def restart():
        calls.append(deploy.git("rev-parse", "HEAD"))
        if len(calls) == 1:
            raise RuntimeError("health")

    monkeypatch.setattr(deploy, "restart", restart)
    old = deploy.git("rev-parse", "HEAD")
    deploy.update("--auto")
    assert not calls
    run("commit", "--allow-empty", "-m", "broken")
    with pytest.raises(RuntimeError):
        deploy.update("--auto")
    assert calls[-1] == old and len(calls) == 2
    deploy.update("--auto")
    assert len(calls) == 2
    run("commit", "--allow-empty", "-m", "fixed")
    deploy.update("--auto")
    assert len(calls) == 3 and calls[-1] != old
    (live / "local").write_text("keep")
    with pytest.raises(ValueError):
        deploy.update("--auto")
    assert (live / "local").read_text() == "keep"


def test_name_preparation_is_reusable(tmp_path, monkeypatch):
    import wave
    from scripts import bootstrap_local as bootstrap

    monkeypatch.setattr(main, "DB", tmp_path / "test.sqlite3")
    monkeypatch.setenv("BBS_AUDIO_CACHE", str(tmp_path))
    main.initialize_database()
    calls = []

    def speak(cmd, **kwargs):
        calls.append(kwargs["input"])
        with wave.open(cmd[cmd.index("-w") + 1], "wb") as f:
            f.setparams((1, 2, 22050, 0, "NONE", "NONE"))
            f.writeframes(bytes(200))

    monkeypatch.setattr(bootstrap.shutil, "which", lambda name: name)
    monkeypatch.setattr(bootstrap.subprocess, "run", speak)
    bootstrap.names()
    assert calls
    calls.clear()
    bootstrap.names()
    assert not calls


def test_full_library_match_and_explicit_parent_selection(monkeypatch):
    rows = recordings.canonical()
    assert len(rows) == 9700
    assert rows.keys() == battles.SLOTS.keys()
    assert all(pair == battles.SLOTS[k]["matchup_id"] for k, (pair, _) in rows.items())
    doc = json.loads((battles.ROOT / "batches/001.json").read_bytes())[0]
    monkeypatch.delenv("BBS_PARENT_LIBRARY", raising=False)
    assert not recordings.eligible(doc, 0)
    monkeypatch.setenv("BBS_PARENT_LIBRARY", "another-edition")
    assert not recordings.eligible(doc, 0)
    monkeypatch.setenv("BBS_PARENT_LIBRARY", recordings.library_id())
    assert recordings.eligible(doc, 0)
    assert not recordings.eligible(doc, 1)
    for status in ("replace", "rejected"):
        assert not recordings.eligible(dict(doc, review=status), 0)
    assert not recordings.eligible(dict(doc, text="changed"), 0)


def test_name_release(tmp_path, monkeypatch):
    from app import name_library as names

    monkeypatch.setenv("BBS_AUDIO_DIR", str(tmp_path))
    assert len(names.names()) == 167
    with connection(tmp_path / "health.db") as conn:
        battles.migrate(conn)
        health = recordings.diagnostics(conn)
        assert not health["available"] and "BBS_AUDIO_DIR" in health["errors"][0]
    assert not names.active()
    archive = tmp_path / "names.zip"
    entries = {}
    with ZipFile(archive, "w") as z:
        for k, label in names.names().items():
            data = k.encode()
            path = "pronunciations/" + k + ".mp3"
            z.writestr(path, data)
            entries[k] = dict(
                creature_id=int(k),
                display_name=label,
                path=path,
                sha256=hashlib.sha256(data).hexdigest(),
                size=len(data),
                duration=2,
            )
    manifest = dict(
        schema_version=1,
        version="pronunciations-george-v1",
        profile="a3cfa520528a2a87b6bbdb65bcd191f7b12a29cdb746d5c135d0d7dd25f1cec3",
        creatures=entries,
        sha256=recordings.digest(archive),
    )
    path = tmp_path / "pronunciations/manifest.json"
    path.parent.mkdir()
    write(path, manifest)
    sync.sync_names(tmp_path, lambda *_: archive)
    assert len(names.active()) == 167
    first = names.active()["tyrannosaurus"]
    assert recordings.media(tmp_path, names.media_row(first)).read_bytes() == b"1"
    entries["1"]["path"] = "../escape"
    write(path, manifest)
    with pytest.raises(ValueError):
        sync.sync_names(tmp_path)
    assert names.active()["tyrannosaurus"] == first
    monkeypatch.setattr(main, "DB", tmp_path / "mapped.sqlite3")
    monkeypatch.setattr(main, "importer_root", lambda: tmp_path)
    main.initialize_database()
    with connection(main.DB) as conn:
        conn.execute(
            "INSERT INTO creatures(id,name,category,habitat) VALUES(999,'Local alias','dinosaur','land')"
        )
        conn.execute("INSERT INTO battle_roster VALUES(999,1)")
    with TestClient(main.app) as client:
        url = "/api/story/names/999"
        assert client.get(url).content == b"1"
        assert client.head(url).headers["content-type"] == "audio/mpeg"
        assert client.get(url, headers={"Range": "bytes=0-0"}).status_code == 206
        assert (
            client.get("/api/library/pronunciations/999/" + "0" * 64).status_code == 404
        )
        recordings.media(tmp_path, names.media_row(first)).write_bytes(b"x")
        assert client.get(url).status_code == 503
        assert client.get("/healthz/audio").json()["available_names"] == 166
