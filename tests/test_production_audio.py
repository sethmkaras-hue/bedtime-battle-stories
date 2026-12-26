import json
import sqlite3
import shutil
from zipfile import ZipFile

import pytest

from app import battles, recordings
from scripts import (
    production_audio as prod,
    audio_release as release,
    sync_recordings as sync,
)


@pytest.fixture
def story():
    return battles.Batch.validate_json(
        (battles.ROOT / "batches/001.json").read_bytes()
    )[0]


def test_resume(tmp_path, story, monkeypatch):
    from scripts import storytelling

    calls = []

    def fake(provider, text, path):
        calls.append(text)
        if len(calls) == 1:
            raise RuntimeError("temporary")
        path.write_bytes(b"test")

    monkeypatch.setattr(storytelling, "render", fake)
    monkeypatch.setattr(
        prod,
        "inspect",
        lambda path: dict(audio_sha256=prod.digest(path), duration=21, size=4),
    )
    task = (tmp_path, tmp_path, story)
    row = prod.generate(task)
    assert row["status"] == "staged" and row == prod.generate(task)
    assert len(calls) == 2
    assert not prod.receipt(tmp_path, story.model_copy(update={"text": "changed"}))
    (tmp_path / row["filename"]).write_bytes(b"broken")
    assert not prod.receipt(tmp_path, story)


@pytest.mark.skipif(
    not shutil.which("ffmpeg") or not shutil.which("ffprobe"), reason="requires ffmpeg"
)
def test_silence(tmp_path):
    f = tmp_path / "quiet.mp3"
    prod.subprocess.run(
        [
            "ffmpeg",
            "-v",
            "error",
            "-f",
            "lavfi",
            "-i",
            "anullsrc=r=24000:cl=mono",
            "-t",
            "14",
            "-b:a",
            "128k",
            f,
        ],
        check=True,
    )
    with pytest.raises(ValueError):
        prod.inspect(f)


def test_package_and_progress(tmp_path, story, monkeypatch):
    key = story.story_id
    rows = release.blank({key: story})
    path = tmp_path / rows[key]["filename"]
    path.write_bytes(b"mp3")
    monkeypatch.setattr(
        prod,
        "inspect",
        lambda p: dict(audio_sha256=prod.digest(p), duration=22, size=3),
    )
    monkeypatch.setattr(release, "inspect", prod.inspect)
    rows[key] = prod.record(tmp_path, story, 2)
    with pytest.raises(ValueError):
        release.package(
            tmp_path,
            "batch_001",
            rows,
            tmp_path,
            {key: story},
            {prod.digest(path): "other"},
        )
    report = release.package(tmp_path, "batch_001", rows, tmp_path, {key: story}, {})
    release.summarize(tmp_path, rows, {"batch_001": report}, "batch_001")
    assert (
        json.loads((tmp_path / "generation_progress.json").read_text())["uploaded"] == 0
    )
    assert release.load(tmp_path, {key: story})[0] == rows
    monkeypatch.setattr(
        release, "upload", lambda *args: (_ for _ in ()).throw(ValueError("failed"))
    )
    with pytest.raises(ValueError):
        release.publish(tmp_path, tmp_path, rows, {"batch_001": report}, "batch_001")
    assert not report["verified"] and rows[key]["status"] == "staged"


def test_sync_and_playback(tmp_path, story, monkeypatch):
    db = tmp_path / "books.db"
    root = tmp_path / "battle_audio"
    root.mkdir()
    monkeypatch.setattr(battles, "DATA", tmp_path)
    key = story.story_id
    with sqlite3.connect(db) as c:
        battles.migrate(c)
        battles.save(c, [story])
        c.executemany("INSERT INTO battle_roster VALUES(?,?)", [(101, 1), (113, 13)])
        c.executescript("""CREATE TABLE story_battles(id, simulation);
        INSERT INTO story_battles VALUES('b','{"winner_id":101}');
        CREATE TABLE story_chapters(battle_id,settings,narrative,audio,status);
        INSERT INTO story_chapters(battle_id) VALUES('b');""")
    row = dict(
        **prod.identity(story),
        size=3,
        audio_sha256=prod.sha(b"mp3"),
        duration=20,
        generated_at="t",
    )
    archive = tmp_path / "archive.zip"
    with ZipFile(archive, "w") as z:
        z.writestr(row["filename"], b"mp3")
    with pytest.raises(ValueError):
        sync.install(db, root, dict(row, audio_sha256="0" * 64), archive)
    assert sync.install(db, root, row, archive)
    assert sync.install(db, root, row)
    with sqlite3.connect(db) as c:
        prefs = {"duration_seconds": 20}
        assert not recordings.prepare(c, "b", 101, 113, prefs)
        c.execute(
            "UPDATE battle_scripts SET document=json_set(document,'$.review','approved')"
        )
        assert recordings.prepare(c, "b", 101, 113, prefs)
        assert prefs["recording_id"] == key
        assert not recordings.lookup(c, key, "stale")
        path, _ = recordings.lookup(c, key, story.text)
        path.write_bytes(b"bad")
        assert not recordings.lookup(c, key, story.text)


def test_release_round_trip_required(tmp_path, monkeypatch):
    f = tmp_path / "batch_001.zip"
    f.write_bytes(b"source")
    monkeypatch.setattr(release, "releases", lambda: {"batch_001": {f.name: {}}})

    def fake(*args, **kwargs):
        assert args[1:3] == ("release", "download")
        (tmp_path / "verified" / f.name).write_bytes(b"wrong")

    monkeypatch.setattr(release, "run", fake)
    with pytest.raises(ValueError, match="Remote archive"):
        release.upload("batch_001", f, tmp_path / "verified")


def test_range_resume(tmp_path, monkeypatch):
    tag = "batch_001"
    data = b"beginend"
    report = dict(
        asset=tag + ".zip", sha256=prod.sha(data), verified=True, bytes=len(data)
    )
    (tmp_path / (tag + ".part")).write_bytes(b"begin")
    monkeypatch.setattr(
        sync,
        "api",
        lambda url: {"assets": [dict(id=12, name=report["asset"], size=len(data))]},
    )

    def resume(cmd, stdout, check):
        assert cmd[-1] == "Range: bytes=5-"
        stdout.write(b"end")

    monkeypatch.setattr(sync.subprocess, "run", resume)
    assert sync.fetch(tmp_path, tag, report).read_bytes() == data
    assert sync.fetch(tmp_path, tag, report).read_bytes() == data


def test_resume_remote_pending_metadata(tmp_path, monkeypatch, story):
    from argparse import Namespace

    remote = tmp_path / "metadata"
    remote.mkdir()
    rows = release.blank({story.story_id: story})
    report = dict(
        verified=False, bytes=3, asset="batch_001.zip", sha256=prod.sha(b"zip")
    )
    release.summarize(remote, rows, {"batch_001": report}, "batch_001")
    monkeypatch.setattr(release, "library", lambda: {story.story_id: story})
    monkeypatch.setattr(release, "checkout", lambda work: remote)
    monkeypatch.setattr(release, "releases", lambda: {})
    args = Namespace(work=tmp_path, stage_only=False, publish_only=True)
    with pytest.raises(FileNotFoundError, match="Restore batch_001"):
        release.main(args)
    (tmp_path / report["asset"]).write_bytes(b"zip")
    calls = []
    monkeypatch.setattr(release, "publish", lambda *a: calls.append(a[-1]))
    release.main(args)
    assert calls == ["batch_001"]


def test_scoped_upload(tmp_path, monkeypatch):
    import httpx

    source = tmp_path / "profile.sha256"
    source.write_bytes(b"probe")
    monkeypatch.setenv("BBS_RELEASE_TOKEN", "test-only")
    monkeypatch.setattr(release, "releases", lambda: {"probe": {}})

    def api(*args):
        if args[1] == "api":
            return "123"
        assert args[1:3] == ("release", "download")
        (tmp_path / "verified" / source.name).write_bytes(b"probe")

    def post(url, **kwargs):
        assert (
            url
            == f"https://uploads.github.com/repos/{release.REPO}/releases/123/assets"
        )
        assert kwargs["headers"]["Authorization"] == "Bearer test-only"
        assert kwargs["follow_redirects"] is False
        assert kwargs["content"].read() == b"probe"
        return httpx.Response(201, request=httpx.Request("POST", url))

    monkeypatch.setattr(release, "run", api)
    monkeypatch.setattr(httpx, "post", post)
    release.upload("probe", source, tmp_path / "verified")
