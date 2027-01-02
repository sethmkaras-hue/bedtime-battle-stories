"""Portable creature IDs are one-based reference catalog positions plus the roster additions."""

import json
import re
from functools import lru_cache
from . import recordings, battles


@lru_cache
def names():
    rows = json.loads((battles.DATA / "catalog.json").read_bytes())["creatures"]
    result = {str(i): r["name"] for i, r in enumerate(rows, 1)}
    for i, p in battles.PROFILES.items():
        if result.setdefault(str(i), p["local_name"]) != p["local_name"]:
            raise ValueError("Reference creature mapping changed")
    return result


def validate(data):
    entries = data["creatures"]
    if (
        data["schema_version"] != 1
        or not re.fullmatch("pronunciations-george-v[0-9]+", data["version"])
        or data["profile"]
        != "a3cfa520528a2a87b6bbdb65bcd191f7b12a29cdb746d5c135d0d7dd25f1cec3"
        or entries.keys() != names().keys()
        or len({e["sha256"] for e in entries.values()}) != len(entries)
    ):
        raise ValueError("Incompatible pronunciation library")
    for k, r in entries.items():
        if (
            str(r["creature_id"]) != k
            or r["display_name"] != names()[k]
            or r["path"] != f"pronunciations/{k}.mp3"
            or not re.fullmatch("[0-9a-f]{64}", r["sha256"])
            or not 0 < r["size"] < 200000
            or not 0.45 < r["duration"] < 6
        ):
            raise ValueError("Invalid pronunciation " + k)
    return entries


def media_row(row):
    return dict(row, path=row["sha256"] + "/" + row["path"])


@lru_cache(maxsize=1)
def load(path, identity):
    data = json.loads(path.read_bytes(), object_pairs_hook=recordings.unique)
    return {e["display_name"].casefold(): e for e in validate(data).values()}


def active():
    path = recordings.root() / ".bbs/names.json"
    try:
        stat = path.stat()
        return load(path, (stat.st_ino, stat.st_mtime_ns))
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        return {}


def option(row):
    return dict(
        url=f"/api/story/names/{row['creature_id']}/{row['sha256']}",
        voice="bm_george",
        provider="recorded",
        speed=1,
    )
