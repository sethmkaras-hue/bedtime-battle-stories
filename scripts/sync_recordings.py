"""Read-only GitHub sync. Authenticate gh using a fine-grained Contents read token."""

import fcntl
import json
import logging
import re
import subprocess
from pathlib import Path
from zipfile import ZipFile

from app.battles import DATA
from app.chapters.store import connection
from scripts.production_audio import REPO, VERSION, VOICE, digest, library, matches, sha

BASE = "repos/" + REPO


def api(endpoint, accept="application/vnd.github+json"):
    return json.loads(
        subprocess.check_output(
            ["gh", "api", BASE + endpoint, "-H", "Accept: " + accept]
        )
    )


def fetch(cache, tag, report):
    if (
        not re.fullmatch(r"batch_\d{3,}", tag)
        or report["asset"] != tag + ".zip"
        or not report["verified"]
    ):
        raise ValueError("Unverified release")
    target = cache / report["asset"]
    if target.exists() and digest(target) == report["sha256"]:
        return target
    assets = api("/releases/tags/" + tag)["assets"]
    (asset,) = [
        a for a in assets if a["name"] == target.name and a["size"] == report["bytes"]
    ]
    partial = target.with_suffix(".part")
    offset = partial.stat().st_size if partial.exists() else 0
    cmd = [
        "gh",
        "api",
        BASE + "/releases/assets/" + str(int(asset["id"])),
        "-H",
        "Accept: application/octet-stream",
    ]
    if 0 < offset < asset["size"]:
        with partial.open("ab") as f:
            subprocess.run(
                cmd + ["-H", f"Range: bytes={offset}-"], stdout=f, check=True
            )
    if not partial.exists() or digest(partial) != report["sha256"]:
        with partial.open("wb") as f:
            subprocess.run(cmd, stdout=f, check=True)
    if digest(partial) != report["sha256"]:
        raise ValueError("Archive checksum failed")
    partial.replace(target)
    return target


def install(db, root, row, archive=None):
    key = row["story_id"]
    h = row["audio_sha256"]
    if not re.fullmatch("[a-f0-9]{64}", h) or row["filename"] != key + ".mp3":
        raise ValueError("Invalid recording identity")
    dest = root / h / row["filename"]
    if not dest.exists() or digest(dest) != h:
        if archive is None:
            return False
        with ZipFile(archive) as z:
            entry = z.getinfo(dest.name)
            if entry.file_size != row["size"] or entry.file_size > 2_000_000:
                raise ValueError("Unexpected MP3 size")
            data = z.read(entry)
        if sha(data) != h:
            raise ValueError("Recording checksum failed")
        dest.parent.mkdir(exist_ok=True)
        tmp = dest.with_suffix(".part")
        tmp.write_bytes(data)
        tmp.replace(dest)
    with connection(db) as c:
        c.execute("BEGIN IMMEDIATE")
        doc = c.execute(
            "SELECT document FROM battle_scripts WHERE id=?", (key,)
        ).fetchone()
        if not doc or sha(json.loads(doc[0])["text"].encode()) != row["source_sha256"]:
            logging.warning("Skipped edited or absent story %s", key)
            return True
        version = json.loads(doc[0])["version"]
        c.execute(
            """INSERT INTO battle_audio VALUES(?,?,?,?,?,?,'ready',?)
                     ON CONFLICT(story_id,version,engine,voice) DO UPDATE SET
                     duration=excluded.duration,path=excluded.path,status='ready',generated_at=excluded.generated_at
                     WHERE path IS NOT excluded.path OR status!='ready'""",
            (
                key,
                version,
                VERSION,
                VOICE,
                row["duration"],
                str(dest.relative_to(root)),
                row["generated_at"],
            ),
        )
    return True


def sync(db, root):
    cache = root / ".downloads"
    cache.mkdir(parents=True, exist_ok=True)
    lock = (cache / "sync.lock").open("a")
    fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    if not Path(db).is_file() or not api("")["private"]:
        raise ValueError("Check database and private repository")
    manifest = api("/contents/audio_manifest.json", "application/vnd.github.raw+json")
    stories = library()
    archives = {}
    for key, row in manifest["stories"].items():
        if row["status"] != "complete":
            continue
        tag = row["batch"]
        report = manifest["batches"][tag]
        if (
            not matches(row, stories[key])
            or row["validation"] != "passed"
            or not report["verified"]
            or row["audio_sha256"] != report["records"][key]["audio_sha256"]
        ):
            raise ValueError("Unverified or stale story " + key)
        if not install(db, root, row):
            if tag not in archives:
                archives[tag] = fetch(cache, tag, report)
            install(db, root, row, archives[tag])
            logging.info("Verified %s", key)
    logging.info("Sync finished, %d archives used", len(archives))


if __name__ == "__main__":
    from app.main import DB

    logging.basicConfig(level=logging.INFO)
    sync(DB, DATA / "battle_audio")
