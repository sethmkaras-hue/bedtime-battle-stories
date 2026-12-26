"""Serve only approved local recordings matching the selected chapter snapshot."""

import hashlib
import json
from . import battles

ENGINE = "george-storytelling-v1"


def lookup(conn, key, text):
    row = conn.execute(
        """SELECT a.path,a.duration,s.document FROM battle_audio a
        JOIN battle_scripts s ON s.id=a.story_id WHERE a.story_id=? AND a.engine=?
        AND a.status='ready' AND a.voice='bm_george' AND a.version=json_extract(s.document,'$.version')
        AND json_extract(s.document,'$.review')='approved'""",
        (key, ENGINE),
    ).fetchone()
    if not row or not row[0] or json.loads(row[2])["text"] != text:
        return
    root = (battles.DATA / "battle_audio").resolve()
    path = (root / row[0]).resolve()
    if not path.is_relative_to(root) or path.name != key + ".mp3" or not path.is_file():
        return
    if hashlib.sha256(path.read_bytes()).hexdigest() != path.parent.name:
        return
    return path, row[1]


def prepare(conn, bid, left, right, prefs):
    if not conn.execute(
        "SELECT 1 FROM sqlite_master WHERE name='battle_audio'"
    ).fetchone():
        return False
    sim = json.loads(
        conn.execute(
            "SELECT simulation FROM story_battles WHERE id=?", (bid,)
        ).fetchone()[0]
    )
    conn.execute("SAVEPOINT pick_recording")
    story = battles.reserve(conn, left, right, sim["winner_id"], engine=ENGINE)
    result = story and lookup(conn, story.story_id, story.text)
    if not result:
        conn.execute("ROLLBACK TO pick_recording")
    conn.execute("RELEASE pick_recording")
    if not result:
        return False
    ending = battles.PROFILES[story.winner_id]["name"] + " wins!"
    if story.winner_id == 1:
        ending = "T. rex wins!"
    if not story.text.endswith(ending):
        return False
    narrative = dict(
        title="Battle story",
        paragraphs=[story.text[: -len(ending)].rstrip()],
        ending=ending,
    )
    prefs["recording_id"] = story.story_id
    audio = dict(
        url=f"/api/story/recordings/{bid}",
        actual_seconds=result[1],
        requested_seconds=prefs["duration_seconds"],
        prerecorded=True,
    )
    conn.execute(
        "UPDATE story_chapters SET status='ready',settings=?,narrative=?,audio=? WHERE battle_id=?",
        (json.dumps(prefs), json.dumps(narrative), json.dumps(audio), bid),
    )
    return True
