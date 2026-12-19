"""Run from the repository root with python -m scripts.battles."""

import argparse
import json
from pathlib import Path
from collections import Counter
from app.battles import ROOT, SLOTS, Batch, audit, activate, save, stored


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "action",
        choices=["validate", "import", "export", "missing", "manifest", "status"],
    )
    parser.add_argument("files", nargs="*", type=Path)
    args = parser.parse_args()
    if args.action == "manifest":
        (ROOT / "manifest.json").write_text(json.dumps(list(SLOTS), indent=2) + "\n")
        (ROOT / "schema.json").write_text(
            json.dumps(Batch.json_schema(), indent=2) + "\n"
        )
        return
    if json.loads((ROOT / "manifest.json").read_text()) != list(SLOTS):
        raise ValueError("Manifest drift")
    if args.action in ("export", "status", "import"):
        from app.main import DB, ensure_database, SAMPLE, CATALOG
        from app.chapters.store import connection

        if SAMPLE or not CATALOG:
            raise ValueError("Use a catalog database")
        ensure_database()
    if args.action in ("export", "status"):
        with connection(DB) as c:
            records = list(stored(c).values())
            print(
                "audio",
                list(
                    map(
                        tuple,
                        c.execute(
                            "SELECT status,count(*) FROM battle_audio GROUP BY status"
                        ),
                    )
                ),
            )
        if args.action == "export":
            (dest,) = args.files
            dest.mkdir()
            for i in range(0, len(records), 50):
                (dest / f"batch-{i//50+1:03}.json").write_bytes(
                    Batch.dump_json(records[i : i + 50], indent=2) + b"\n"
                )
    else:
        records = []
        for path in args.files or sorted((ROOT / "batches").glob("*.json")):
            records.extend(Batch.validate_json(path.read_bytes()))
    warnings = audit(records)
    if args.action == "import":
        with connection(DB) as c:
            c.execute("BEGIN IMMEDIATE")
            activate(c)
            warnings = save(c, records)
            records = list(stored(c).values())
    for w in warnings:
        print("Review:", w)
    missing = SLOTS.keys() - {s.story_id for s in records}
    if args.action == "missing":
        print(*sorted(missing), sep="\n")
    print(
        len(records),
        "of",
        len(SLOTS),
        "missing",
        len(missing),
        dict(Counter(s.review for s in records)),
    )


if __name__ == "__main__":
    main()
