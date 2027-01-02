"""Offline publication catalog. Media is immutable and addressed by digest."""

import hashlib
import json
import logging
import math
import os
import re
import threading
from functools import lru_cache
from pathlib import Path

from . import battles

log = logging.getLogger("uvicorn.error")
lock = threading.Lock()
_cache = None


def production():
    return os.getenv("BBS_PRODUCTION") == "1" or bool(os.getenv("BBS_AUDIO_DIR"))


def root():
    return (
        Path(
            os.getenv(
                "BBS_AUDIO_DIR", battles.DATA.parents[1] / "bedtime-stories-audio"
            )
        )
        .expanduser()
        .resolve()
    )


def unique(pairs):
    data = dict(pairs)
    if len(data) != len(pairs):
        raise ValueError("Duplicate manifest key")
    return data


def digest(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


@lru_cache(maxsize=1)
def canonical():
    rows = {}
    for path in sorted((battles.ROOT / "batches").glob("*.json")):
        for s in json.loads(path.read_bytes()):
            key = s["story_id"]
            if key in rows:
                raise ValueError("Duplicate canonical story")
            rows[key] = (
                s["matchup_id"],
                hashlib.sha256(s["text"].encode()).hexdigest(),
            )
    if rows.keys() != battles.SLOTS.keys() or sorted(rows) != sorted(
        json.loads((battles.ROOT / "manifest.json").read_bytes())
    ):
        raise ValueError("Story library drift")
    return rows


def validate(data, sources):
    entries = data["stories"]
    if (
        data["schema_version"] != 1
        or data["validation_status"] not in ("review", "automated_pass")
        or data["total_audio_files"] != len(sources)
        or data["total_story_count"] != len(sources)
        or entries.keys() != sources.keys()
    ):
        raise ValueError("Unsupported schema or incomplete coverage")
    hashes = set()
    for k, r in entries.items():
        h = r["sha256"]
        if (
            not re.fullmatch(r"(terrestrial|aquatic)-\d+-\d+-w\d+-v[1-5]", k)
            or not re.fullmatch("[a-f0-9]{64}", h)
            or h in hashes
            or r["story_id"] != k
            or r["matchup_id"] != sources[k][0]
            or r["path"] != f"{h}/{k}.mp3"
            or r["format"] != "mp3"
            or not 0 < r["size"] <= 2000000
            or not 12 <= r["duration"] <= 45
        ):
            raise ValueError("Invalid entry " + k)
        hashes.add(h)
    if data["total_bytes"] != sum(
        r["size"] for r in entries.values()
    ) or not math.isclose(
        data["total_duration_seconds"],
        sum(r["duration"] for r in entries.values()),
        abs_tol=0.001,
    ):
        raise ValueError("Invalid manifest totals")
    return entries


def catalog():
    global _cache
    base = root()
    path = base / ".bbs" / "active.json"
    with lock:
        try:
            stat = path.stat()
            identity = (path, stat.st_ino, stat.st_mtime_ns)
            if not _cache or _cache[0] != identity:
                data = json.loads(path.read_bytes(), object_pairs_hook=unique)
                entries = validate(data, canonical())
                _cache = (identity, entries)
                log.info(
                    "Loaded %s offline recordings, version %s",
                    len(entries),
                    data["audio_library_version"],
                )
            return _cache[1]
        except (ValueError, KeyError, OSError, TypeError, AttributeError) as exc:
            if not _cache or _cache[0] != path:
                log.warning("Audio unavailable, using text only: %s", exc)
            _cache = (path, {})
            return {}


def media(base, row):
    directory = base / "media"
    path = directory / row["path"]
    try:
        if (
            path.resolve() != path
            or not path.is_relative_to(directory)
            or ".." in path.parts
            or not path.is_file()
            or path.stat().st_size != row["size"]
            or digest(path) != row["sha256"]
        ):
            return None
    except (OSError, RuntimeError):
        return None
    return path


def text_matches(key, text):
    return (
        key in canonical()
        and canonical()[key][1] == hashlib.sha256(text.encode()).hexdigest()
    )


def lookup(conn, key, text):
    row = catalog().get(key)
    if not row or not text_matches(key, text):
        return
    script = conn.execute(
        "SELECT document,edited FROM battle_scripts WHERE id=?", (key,)
    ).fetchone()
    if script:
        doc = json.loads(script[0])
        if eligible(doc, script[1]) and doc["story_id"] == key and doc["text"] == text:
            path = media(root(), row)
            if path:
                return path, row["duration"]


def prepare(conn, bid, prefs):
    """Choose only after simulation. A missing file never changes the outcome or script."""
    from .chapters import narrative

    row = conn.execute("SELECT * FROM story_battles WHERE id=?", (bid,)).fetchone()
    sim = json.loads(row["simulation"])
    ids = dict(conn.execute("SELECT local_id,reference_id FROM battle_roster"))
    left, right = row["left_id"], row["right_id"]
    story = None
    if left in ids and right in ids:
        a, b = sorted((ids[left], ids[right]))
        prefix = (
            f"{battles.PROFILES[a]['environment']}-{a}-{b}-w{ids[sim['winner_id']]}-v"
        )
        candidates = conn.execute(
            """SELECT s.document,s.edited FROM battle_scripts s LEFT JOIN battle_usage u ON s.id=u.id
            WHERE s.id GLOB ? ORDER BY coalesce(u.last_used,0),s.id""",
            (prefix + "[1-5]",),
        )
        for raw, edited in candidates:
            doc = json.loads(raw)
            if eligible(doc, edited):
                story = battles.Story.model_validate(doc)
                break
    if story:
        conn.execute(
            "INSERT OR REPLACE INTO battle_usage SELECT ?,coalesce(max(last_used),0)+1 FROM battle_usage",
            (story.story_id,),
        )
        ending = (
            "T. rex"
            if story.winner_id == 1
            else battles.PROFILES[story.winner_id]["name"]
        ) + " wins!"
        if not story.text.endswith(ending):
            raise ValueError("Invalid story ending")
        content = dict(
            title="Battle story",
            paragraphs=[story.text[: -len(ending)].rstrip()],
            ending=ending,
        )
        prefs["recording_id"] = story.story_id
    else:
        tournament = json.loads(
            conn.execute(
                "SELECT data FROM story_tournaments WHERE id=?", (row["tournament_id"],)
            ).fetchone()[0]
        )
        snapshots = tournament["snapshots"]
        previous = [
            {"chapter_number": v[0]}
            for v in conn.execute(
                "SELECT number FROM story_battles WHERE tournament_id=? AND number<? AND completed IS NOT NULL ORDER BY number",
                (row["tournament_id"], row["number"]),
            )
        ]
        content = narrative.generate(
            snapshots[str(left)],
            snapshots[str(right)],
            sim,
            row["number"],
            tournament["outline"],
            previous,
            prefs,
        )
    conn.execute(
        "UPDATE story_chapters SET status='ready',settings=?,narrative=?,audio=NULL,error=NULL WHERE battle_id=?",
        (json.dumps(prefs), json.dumps(content), bid),
    )


def resolve(conn, chapter):
    if chapter and chapter["narrative"]:
        key = json.loads(chapter["settings"]).get("recording_id")
        if key:
            data = json.loads(chapter["narrative"])
            return lookup(conn, key, " ".join([*data["paragraphs"], data["ending"]]))


@lru_cache(maxsize=1)
def library_id():
    return hashlib.sha256(json.dumps(canonical(), sort_keys=True).encode()).hexdigest()


def eligible(doc, edited):
    if doc["review"] == "approved":
        return True
    return (
        not edited
        and doc["review"] == "pending"
        and bool(os.getenv("BBS_PARENT_LIBRARY"))
        and os.environ["BBS_PARENT_LIBRARY"] == library_id()
        and text_matches(doc["story_id"], doc["text"])
    )


def diagnostics(conn):
    from . import name_library

    base = root()
    path = base / ".bbs/active.json"
    errors = []
    sources = canonical()
    report = dict(
        directory=str(base),
        production_manifest=str(base / "production_audio_manifest.json"),
        active_manifest=str(path),
        version=None,
        manifest_valid=False,
        canonical_stories=len(sources),
        manifest_entries=0,
        matched_ids=0,
        available_files=0,
        errors=errors,
        name_recordings=len(name_library.active()),
        approved=0,
        eligible=0,
        library_id=library_id(),
    )
    try:
        data = json.loads(path.read_bytes(), object_pairs_hook=unique)
        rows = data["stories"]
        report.update(
            version=data["audio_library_version"],
            manifest_entries=len(rows),
            matched_ids=len(rows.keys() & sources.keys()),
        )
        validate(data, sources)
        report["manifest_valid"] = True
        for key, row in rows.items():
            file = base / "media" / row["path"]
            try:
                if (
                    file.stat().st_size != row["size"]
                    or not os.access(file, os.R_OK)
                    or file.resolve() != file
                ):
                    raise ValueError("Unreadable, unsafe or wrong size")
                report["available_files"] += 1
            except (OSError, RuntimeError, ValueError) as exc:
                if len(errors) < 3:
                    errors.append(f"{key}: {exc}")
    except (ValueError, KeyError, OSError, TypeError, AttributeError) as exc:
        errors.append(f"Check BBS_AUDIO_DIR and run ./sync-audio.sh --force: {exc}")
    report["missing_files"] = len(sources) - report["available_files"]
    report["available"] = report["manifest_valid"] and not report["missing_files"]
    for key, raw, edited in conn.execute(
        "SELECT id,document,edited FROM battle_scripts"
    ):
        doc = json.loads(raw)
        report["approved"] += int(doc["review"] == "approved")
        if (
            eligible(doc, edited)
            and key == doc["story_id"]
            and text_matches(key, doc["text"])
        ):
            report["eligible"] += 1
    available_names = sum(bool(media(base, name_library.media_row(row))) for row in name_library.active().values())
    report["available_names"] = available_names
    if available_names != len(name_library.names()):
        errors.append(f"George names: {available_names} available. Check .bbs/names.json and run ./sync-audio.sh --force")
    if not report["eligible"]:
        errors.append(
            "No eligible scripts. Check import, parental review and exact text."
        )
    if (
        os.getenv("BBS_PARENT_LIBRARY")
        and os.getenv("BBS_PARENT_LIBRARY") != library_id()
    ):
        errors.append("Parent library selection does not match this edition")
    return report
