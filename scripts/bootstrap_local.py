"""Import missing scripts only. Never change edits or existing review states."""

import hashlib
import json
import os
import shutil
import subprocess
import tempfile
from pathlib import Path
from app import battles, main, library
from app.chapters import pronunciation, store


def setup():
    main.initialize_database()
    if main.SAMPLE or not main.CATALOG:
        raise ValueError("Production requires the catalog database")
    with store.connection(main.DB) as conn:
        conn.execute("BEGIN IMMEDIATE")
        battles.activate(conn)
        existing = battles.stored(conn)
        missing = [
            s
            for p in sorted((battles.ROOT / "batches").glob("*.json"))
            for s in battles.Batch.validate_json(p.read_bytes())
            if s.story_id not in existing
        ]
        if missing:
            battles.save(conn, missing)
        print(
            "Imported",
            len(missing),
            "missing stories. Preserved",
            len(existing),
            "existing stories.",
        )
        print(
            "Approved:",
            conn.execute(
                "SELECT count(*) FROM battle_scripts WHERE json_extract(document,'$.review')='approved'"
            ).fetchone()[0],
        )
    # Production names arrive via the verified audio release. Preserve legacy clips.


def names():
    engine = shutil.which("espeak-ng") or shutil.which("espeak")
    if not engine:
        print("Install espeak-ng and rerun to supply missing name previews.")
        return
    root = Path(os.getenv("BBS_AUDIO_CACHE", main.ROOT / "data/audio_cache"))
    directory = root / "pronunciation"
    directory.mkdir(parents=True, exist_ok=True)
    with store.connection(main.DB) as c:
        for cid, raw in c.execute(
            "SELECT creature_id,record_json FROM creature_profiles"
        ).fetchall():
            record = json.loads(raw)
            if library.audio_options(c, cid, record, root) or pronunciation.options(
                c, cid, record, root
            ):
                continue
            text, basis, signature = pronunciation.recipe(record)
            with tempfile.NamedTemporaryFile(dir=directory, suffix=".wav") as temp:
                subprocess.run(
                    [engine, "-v", "en-us", "-s", "135", "-w", temp.name, "--stdin"],
                    input=text,
                    text=True,
                    check=True,
                )
                key = hashlib.sha256(Path(temp.name).read_bytes()).hexdigest()
                path = directory / (key + ".wav")
                if not path.exists():
                    path.hardlink_to(temp.name)
                metadata = dict(sha256=key, basis=basis)
                if not pronunciation.valid(path, metadata):
                    raise ValueError("Invalid name audio")
                c.execute(
                    "INSERT OR REPLACE INTO spoken_name_assets VALUES(?,?,?,?,?,?,?,?)",
                    (
                        cid,
                        signature,
                        key,
                        "espeak",
                        "en-us",
                        1,
                        json.dumps(metadata),
                        store.now(),
                    ),
                )


if __name__ == "__main__":
    setup()
