"""Portable story identifiers use reference IDs. Only battle_roster knows local IDs."""

import json
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
from typing import Literal
from pydantic import BaseModel, ConfigDict, Field, TypeAdapter, model_validator

DATA = Path(__file__).resolve().parents[1] / "data"
ROOT = DATA / "battle_library"
PROFILES = {
    p["id"]: p for p in json.loads((DATA / "creature_combat_profiles.json").read_text())
}


def slots():
    for a, b in combinations(sorted(PROFILES), 2):
        env = PROFILES[a]["environment"]
        if env != PROFILES[b]["environment"]:
            continue
        matchup = f"{env}-{a}-{b}"
        for winner, loser in ((a, b), (b, a)):
            for v in range(1, 6):
                key = f"{matchup}-w{winner}-v{v}"
                yield key, dict(
                    story_id=key,
                    matchup_id=matchup,
                    first_id=a,
                    second_id=b,
                    winner_id=winner,
                    loser_id=loser,
                    environment=env,
                    variation=v,
                )


SLOTS = dict(slots())


class Story(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    story_id: str
    matchup_id: str
    first_id: int
    second_id: int
    winner_id: int
    loser_id: int
    environment: Literal["terrestrial", "aquatic"]
    variation: int = Field(ge=1, le=5)
    text: str = Field(max_length=1500)
    word_count: int = Field(ge=50, le=65)
    intensity: Literal["moderate", "strong"]
    version: int = Field(ge=1)
    review: Literal["pending", "approved", "rejected", "replace"]

    @model_validator(mode="after")
    def consistent(self):
        if self.story_id not in SLOTS or any(
            getattr(self, k) != v for k, v in SLOTS[self.story_id].items()
        ):
            raise ValueError("Invalid matchup, participants, winner or variation")
        if len(self.text.split()) != self.word_count:
            raise ValueError("Incorrect word count")
        return self


Batch = TypeAdapter(list[Story])


def audit(records):
    seen = set()
    texts = set()
    index = defaultdict(list)
    warns = []
    for s in records:
        words = "".join(c for c in s.text.lower() if c.isalnum() or c.isspace()).split()
        key = tuple(words)
        if key in texts or s.story_id in seen:
            raise ValueError("Duplicate story " + s.story_id)
        seen.add(s.story_id)
        texts.add(key)
        grams = set(zip(words, words[1:], words[2:]))
        hits = Counter(other for g in grams for other in index[g])
        for other, n in hits.items():
            if n >= max(5, len(grams) * 0.4):
                warns.append(f"{s.story_id} resembles {other}")
        for g in grams:
            index[g].append(s.story_id)
        name = PROFILES[s.winner_id]["name"]
        if not s.text.endswith(
            (name + " wins!", ("T. rex" if s.winner_id == 1 else name) + " wins!")
        ):
            warns.append(s.story_id + " check winner announcement")
        if (
            not 5
            <= sum(w.endswith((".", "!", "?")) and w != "T." for w in s.text.split())
            <= 7
        ):
            warns.append(s.story_id + " check pacing")
    return warns


def migrate(c):
    c.execute(
        "CREATE TABLE IF NOT EXISTS battle_roster(local_id INTEGER PRIMARY KEY REFERENCES creatures(id), reference_id INTEGER UNIQUE NOT NULL)"
    )
    c.execute(
        "CREATE TABLE IF NOT EXISTS battle_scripts(id TEXT PRIMARY KEY,document TEXT NOT NULL,edited INTEGER NOT NULL DEFAULT 0)"
    )
    c.execute("""CREATE TABLE IF NOT EXISTS battle_audio(
    story_id TEXT REFERENCES battle_scripts(id),version INTEGER NOT NULL,engine TEXT NOT NULL,voice TEXT NOT NULL,
    duration REAL,path TEXT,status TEXT NOT NULL,generated_at TEXT,
    PRIMARY KEY(story_id,version,engine,voice))""")
    c.execute(
        "CREATE TABLE IF NOT EXISTS battle_usage(id TEXT PRIMARY KEY REFERENCES battle_scripts(id),last_used INTEGER NOT NULL)"
    )


def activate(c):
    from .library import bootstrap

    for i, p in PROFILES.items():
        name = p["local_name"]
        rows = c.execute(
            "SELECT id,category,habitat FROM creatures WHERE name=? COLLATE NOCASE",
            (name,),
        ).fetchall()
        habitat = "land" if p["environment"] == "terrestrial" else "marine"
        if not rows and i in (165, 166, 167):
            c.execute(
                """INSERT INTO creatures(name,category,habitat,diet,description,pronunciation)
            VALUES(?,?,?,'meat','Game entry awaiting taxonomy review',?)""",
                (name, p["category"], habitat, p["pronunciation"]),
            )
            rows = [
                (
                    c.execute("SELECT last_insert_rowid()").fetchone()[0],
                    p["category"],
                    habitat,
                )
            ]
        if (
            len(rows) != 1
            or rows[0][1] != p["category"]
            or rows[0][2] not in (habitat, "semi_aquatic")
        ):
            raise ValueError("Missing or ambiguous local mapping: " + name)
        c.execute(
            "INSERT INTO battle_roster VALUES(?,?) ON CONFLICT(local_id) DO UPDATE SET reference_id=excluded.reference_id",
            (rows[0][0], i),
        )
    bootstrap(c)


def stored(c):
    return {
        r[0]: Story.model_validate_json(r[1])
        for r in c.execute("SELECT id,document FROM battle_scripts")
    }


def save(c, records, manual=False):
    current = stored(c)
    audit(records)
    changes = []
    for s in records:
        old = current.get(s.story_id)
        if old == s:
            continue
        if old and (
            s.version <= old.version
            or (
                not manual
                and c.execute(
                    "SELECT edited FROM battle_scripts WHERE id=?", (s.story_id,)
                ).fetchone()[0]
            )
        ):
            raise ValueError("Protected edit or stale version: " + s.story_id)
        current[s.story_id] = s
        changes.append(s)
    warnings = audit(current.values())
    for s in changes:
        c.execute(
            "UPDATE battle_audio SET status='outdated' WHERE story_id=?", (s.story_id,)
        )
        c.execute(
            """INSERT INTO battle_scripts VALUES(?,?,?) ON CONFLICT(id)
        DO UPDATE SET document=excluded.document,edited=excluded.edited""",
            (s.story_id, s.model_dump_json(), manual),
        )
    return warnings


def reserve(c, left, right, winner, engine=None):
    """Within the caller's write transaction, rotate approved stories with ready narration."""
    ids = dict(c.execute("SELECT local_id,reference_id FROM battle_roster"))
    if left not in ids or right not in ids or winner not in (left, right):
        return
    a, b = sorted((ids[left], ids[right]))
    prefix = f"{PROFILES[a]['environment']}-{a}-{b}-w{ids[winner]}-v"
    row = c.execute(
        """SELECT s.document FROM battle_scripts s LEFT JOIN battle_usage u ON s.id=u.id
    JOIN battle_audio a ON a.story_id=s.id AND a.version=json_extract(document,'$.version')
    WHERE s.id GLOB ? AND json_extract(document,'$.review')='approved' AND a.status='ready' AND a.path IS NOT NULL
    AND (? IS NULL OR a.engine=?) ORDER BY coalesce(u.last_used,0),s.id LIMIT 1""",
        (prefix + "[1-5]", engine, engine),
    ).fetchone()
    if row:
        story = Story.model_validate_json(row[0])
        c.execute(
            "INSERT OR REPLACE INTO battle_usage SELECT ?,coalesce(max(last_used),0)+1 FROM battle_usage",
            (story.story_id,),
        )
        return story
