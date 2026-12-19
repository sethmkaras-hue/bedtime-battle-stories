import json
from collections import Counter

import pytest
from fastapi.testclient import TestClient
from app import battles as lib, main
from app.chapters.store import connection
from app.importer.auth import password_record


def records():
    return lib.Batch.validate_json((lib.ROOT / "batches/001.json").read_bytes())


@pytest.fixture
def database(tmp_path, monkeypatch):
    monkeypatch.setattr(main, "DB", tmp_path / "books.sqlite3")
    monkeypatch.setattr(main, "SAMPLE", False)
    monkeypatch.setattr(main, "CATALOG", True)
    monkeypatch.setattr(main, "importer_root", lambda: tmp_path)
    monkeypatch.setenv("BBS_AUDIO_CACHE", str(tmp_path / "cache"))
    monkeypatch.setenv("BBS_DISABLE_CHAPTER_WORKER", "1")
    main.initialize_database()
    with connection(main.DB) as c:
        lib.activate(c)
        lib.save(c, records())
    return main.DB


def test_coverage():
    assert json.loads((lib.ROOT / "manifest.json").read_text()) == list(lib.SLOTS)
    assert Counter(x["environment"] for x in lib.SLOTS.values()) == {
        "terrestrial": 7800,
        "aquatic": 1900,
    }
    assert len(records()) == 50
    assert not lib.audit(records())
    assert len(lib.PROFILES) == 60
    assert all(all(p.values()) for p in lib.PROFILES.values())


@pytest.mark.parametrize(
    "field,value",
    [
        ("first_id", 111),
        ("variation", 6),
        ("winner_id", 13),
        ("loser_id", 1),
        ("word_count", 49),
        ("environment", "aquatic"),
        ("text", "Too short"),
    ],
)
def test_invalid(field, value):
    with pytest.raises(ValueError):
        lib.Story.model_validate({**records()[0].model_dump(), field: value})


def test_duplicates():
    a, b = records()[:2]
    with pytest.raises(ValueError):
        lib.audit([a, b.model_copy(update=dict(text=a.text, word_count=a.word_count))])
    assert lib.audit(
        [
            a,
            b.model_copy(
                update=dict(
                    text=a.text.replace("drinking", "resting"), word_count=a.word_count
                )
            ),
        ]
    )


def test_roster(database):
    with connection(database) as c:
        lib.activate(c)
        lib.save(c, records())
        assert len(lib.stored(c)) == 50
    rows = main.creatures()
    assert len(rows) == 167
    assert Counter(x["category"] for x in rows if x["eligible_for_tournament"]) == {
        "dinosaur": 40,
        "shark": 15,
        "marine_reptile": 5,
    }
    with TestClient(main.app) as client:
        for ids, code in [
            ([1, 2, 3, 4, 5, 6, 7, 19], 422),
            ([1, 2, 3, 4, 5, 6, 7, 111], 422),
            ([111, 112, 113, 114, 153, 154, 155, 166], 200),
        ]:
            assert (
                client.post("/api/tournament", json=dict(creature_ids=ids)).status_code
                == code
            )
            r = client.post(
                "/api/story/tournaments",
                headers={"origin": "http://testserver", "x-bedtime-client": "app"},
                json=dict(creature_ids=ids, request_key="battle-library-test-12345"),
            )
            assert r.status_code == (201 if code == 200 else 409), r.text


def test_review(database, tmp_path):
    path = "/api/admin/battles"
    password = "local fixture passphrase"
    (tmp_path / "parent-auth.json").write_text(json.dumps(password_record(password)))
    with TestClient(main.app) as client:
        assert client.get(path).status_code == 401
        client.headers["origin"] = "http://testserver"
        assert client.post("/api/admin/login", json=dict(password=password)).is_success
        doc = records()[0].model_dump()
        assert client.post(path, json=[doc]).status_code == 403
        client.headers["x-parent-csrf"] = client.get("/api/admin/session").json()[
            "csrf"
        ]
        assert client.post(path, json=[doc]).is_success
        assert client.put(
            path, json={**doc, "review": "approved", "version": 2}
        ).is_success
        assert client.post(path, json=[{**doc, "version": 3}]).status_code == 409
        assert (
            client.get(path).json()["stories"][doc["story_id"]]["review"] == "approved"
        )


def test_rotation(database):
    with connection(database) as c:
        assert lib.reserve(c, 1, 13, 1) is None
        approved = [
            s.model_copy(update={"review": "approved", "version": 2})
            for s in records()[:5]
        ]
        lib.save(c, approved, True)
        for story in approved:
            c.execute(
                "INSERT INTO battle_audio VALUES(?,2,'Piper','test',26,'test.wav','ready',CURRENT_TIMESTAMP)",
                (story.story_id,),
            )
        assert lib.reserve(c, 1, 13, 13) is None
        assert [lib.reserve(c, 13, 1, 1).variation for _ in range(6)] == [
            1,
            2,
            3,
            4,
            5,
            1,
        ]
        lib.save(
            c,
            [approved[0].model_copy(update={"version": 3, "review": "replace"})],
            True,
        )
        assert (
            c.execute(
                "SELECT status FROM battle_audio WHERE story_id=?",
                (approved[0].story_id,),
            ).fetchone()[0]
            == "outdated"
        )
