"""Verify private release bundles and publish the offline index atomically."""

import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from zipfile import ZipFile
from app.recordings import canonical, digest, media, root, unique, validate

REPO = "sethmkaras-hue/bedtime-stories-audio"


def read(p):
    return json.loads(p.read_bytes(), object_pairs_hook=unique)


def atomic(path, data):
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    os.replace(f.name, path)


def download(tag, report, directory):
    name = tag + ".zip"
    archive = directory / name
    if not archive.exists():
        with tempfile.TemporaryDirectory(dir=directory) as tmp:
            subprocess.run(
                ["gh", "release", "download", tag, "-R", REPO, "-p", name, "-D", tmp],
                check=True,
                timeout=180,
            )
            candidate = Path(tmp) / name
            if digest(candidate) != report["sha256"]:
                raise ValueError("Incorrect download " + tag)
            candidate.replace(archive)
    if digest(archive) != report["sha256"] or archive.stat().st_size != report["bytes"]:
        raise ValueError("Preserve and inspect archive " + tag)
    return archive


def sync(base, sources, commit, fetch=download):
    manifest = read(base / "production_audio_manifest.json")
    entries = validate(manifest, sources)
    releases = read(base / "audio_manifest.json")
    directory = base / ".bbs"
    zips = directory / "zips"
    zips.mkdir(parents=True, exist_ok=True)
    if (base / "media").is_symlink():
        raise ValueError("Refusing symlinked media directory")
    todo = {}
    for k, r in entries.items():
        original = releases["stories"][k]
        tag = original["batch"]
        batch = releases["batches"][tag]
        if (
            not re.fullmatch("batch_[0-9]+", tag)
            or not batch["verified"]
            or batch["asset"] != tag + ".zip"
            or original["status"] != "complete"
            or original["validation"] != "passed"
            or original["story_id"] != k
            or original["source_sha256"] != sources[k][1]
            or original["audio_sha256"] != r["sha256"]
            or batch["records"][k]["audio_sha256"] != r["sha256"]
        ):
            raise ValueError("Incompatible release " + k)
        if not media(base, r):
            todo.setdefault(tag, []).append(k)
    for tag, keys in todo.items():
        with ZipFile(fetch(tag, releases["batches"][tag], zips)) as archive:
            for k in keys:
                entry = entries[k]
                name = k + ".mp3"
                if (
                    archive.namelist().count(name) != 1
                    or archive.getinfo(name).file_size != entry["size"]
                ):
                    raise ValueError(name)
                path = base / "media" / entry["path"]
                if path.resolve() != path or path.exists():
                    raise ValueError("Preserve and inspect conflicting media " + name)
                path.parent.mkdir(parents=True, exist_ok=True)
                data = archive.read(name)

                if hashlib.sha256(data).hexdigest() != entry["sha256"]:
                    raise ValueError(name)
                atomic(path, data)
    manifest["deployment_commit"] = commit
    sync_names(base)
    activate(directory, manifest)
    print(
        "Verified",
        len(entries),
        "files, installed",
        sum(map(len, todo.values())),
        "at",
        commit,
    )


def sync_names(base, fetch=download):
    from app import name_library

    source = base / "pronunciations/manifest.json"
    if not source.exists():
        return
    data = read(source)
    entries = name_library.validate(data)
    state = base / ".bbs"
    cache = state / "zips"
    cache.mkdir(parents=True, exist_ok=True)
    missing = [
        r for r in entries.values() if not media(base, name_library.media_row(r))
    ]
    if missing:
        with ZipFile(fetch(data["version"], data, cache)) as z:
            if sorted(z.namelist()) != sorted(e["path"] for e in entries.values()):
                raise ValueError("Pronunciation ZIP inventory mismatch")
            for r in missing:
                path = base / "media" / name_library.media_row(r)["path"]
                if (
                    path.resolve() != path
                    or path.exists()
                    or z.getinfo(r["path"]).file_size != r["size"]
                ):
                    raise ValueError("Conflicting pronunciation " + r["path"])
                content = z.read(r["path"])
                if hashlib.sha256(content).hexdigest() != r["sha256"]:
                    raise ValueError("Incorrect pronunciation " + r["path"])
                path.parent.mkdir(parents=True, exist_ok=True)
                atomic(path, content)
    print("Verified", len(entries), "George pronunciations")
    activate(state, dict(data, deployment_commit=data["sha256"]), "names")


def activate(directory, manifest, kind="active"):
    active = directory / (kind + ".json")
    if (
        active.exists()
        and read(active).get("deployment_commit") != manifest["deployment_commit"]
    ):
        atomic(
            directory
            / ("previous.json" if kind == "active" else "previous-names.json"),
            active.read_bytes(),
        )
    atomic(active, json.dumps(manifest).encode())


def git(base, *args):
    return subprocess.check_output(
        ["git", "-C", base, *args], text=True, timeout=120
    ).strip()


def main(mode):
    base = root()
    state = base / ".bbs"
    state.mkdir(exist_ok=True)
    active = state / "active.json"
    hold = state / "hold"
    if mode == "--rollback-names":
        from app import name_library
        previous = read(state / "previous-names.json")
        for entry in name_library.validate(previous).values():
            if not media(base, name_library.media_row(entry)):
                raise ValueError("Previous pronunciation library incomplete")
        atomic(hold, b"paused")
        activate(state, previous, "names")
        print("Restored names. Use --force to resume updates.")
        return
    if mode == "--rollback":
        old = read(state / "previous.json")
        for entry in validate(old, canonical()).values():
            if not media(base, entry):
                raise ValueError("Previous audio incomplete")
        atomic(hold, b"paused")
        activate(state, old)
        print("Rolled back. Use --force to resume updates.")
        return
    if mode == "--auto" and hold.exists():
        print("Audio updates paused after rollback")
        return
    if git(base, "branch", "--show-current") != "main" or git(
        base, "status", "--porcelain", "-uno"
    ):
        raise ValueError("Audio checkout must be clean and on main")
    if mode != "--local":
        remote = git(base, "ls-remote", "origin", "refs/heads/main").split()[0]
        if (
            mode == "--auto"
            and active.exists()
            and (
                not (base / "pronunciations/manifest.json").exists()
                or (state / "names.json").exists()
            )
            and read(active)["deployment_commit"]
            == remote
            == git(base, "rev-parse", "HEAD")
        ):
            print("Audio unchanged", remote)
            return
        if remote != git(base, "rev-parse", "HEAD"):
            git(base, "fetch", "origin", "main")
            git(base, "merge-base", "--is-ancestor", "HEAD", "FETCH_HEAD")
            git(base, "merge", "--no-overwrite-ignore", "--ff-only", "FETCH_HEAD")
    sync(base, canonical(), git(base, "rev-parse", "HEAD"))
    if mode == "--force":
        hold.unlink(missing_ok=True)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "--force")
