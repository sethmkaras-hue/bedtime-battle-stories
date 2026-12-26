"""Run from the app checkout with python -m scripts.audio_release."""

import argparse
import fcntl
import json
import os
import re
import subprocess
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from zipfile import ZipFile

from app.battles import ROOT
from scripts.production_audio import (
    REPO,
    digest,
    generate,
    identity,
    inspect,
    library,
    matches,
    sha,
    verify_model,
    write,
)


def run(*args, cwd=None):
    return subprocess.check_output(args, cwd=cwd, text=True).strip()


def private():
    info = json.loads(run("gh", "api", "repos/" + REPO))
    if (
        not info["private"]
        or info["full_name"].lower() != REPO
        or not info["permissions"]["push"]
    ):
        raise PermissionError("Private audio repository with push access required")


def releases():
    pages = run(
        "gh",
        "api",
        "--paginate",
        "--jq",
        ".[] | @json",
        f"repos/{REPO}/releases?per_page=100",
    )
    return {
        r["tag_name"]: {a["name"]: a for a in r["assets"]}
        for r in map(json.loads, pages.splitlines())
    }


def upload(tag, path, verify_dir):
    assets = releases()
    if tag not in assets:
        run(
            "gh",
            "release",
            "create",
            tag,
            "-R",
            REPO,
            "--title",
            tag,
            "--notes",
            "George v1 narration metadata and checksums are in the repository.",
        )
    if path.name not in assets.get(tag, {}):
        token = os.environ.get("BBS_RELEASE_TOKEN")
        if token:
            # Send this credential only to the fixed GitHub upload origin.
            import httpx

            release_id = int(
                run("gh", "api", f"repos/{REPO}/releases/tags/{tag}", "--jq", ".id")
            )
            with path.open("rb") as stream:
                response = httpx.post(
                    f"https://uploads.github.com/repos/{REPO}/releases/{release_id}/assets",
                    params={"name": path.name},
                    headers={
                        "Authorization": f"Bearer {token}",
                        "Content-Type": "application/octet-stream",
                        "Content-Length": str(path.stat().st_size),
                    },
                    content=stream,
                    follow_redirects=False,
                    timeout=180,
                )
            response.raise_for_status()
        else:
            run("gh", "release", "upload", tag, path, "-R", REPO)
    verify_dir.mkdir(exist_ok=True)
    run(
        "gh",
        "release",
        "download",
        tag,
        "-R",
        REPO,
        "-p",
        path.name,
        "-D",
        verify_dir,
        "--clobber",
    )
    if digest(verify_dir / path.name) != digest(path):
        raise ValueError("Remote archive differs. Never overwrite an existing release.")


def metadata_files(repo):
    docs = {
        "README.md": """# Bedtime Battle Audio

Private George v1 narration assets for bedtime-battle-stories. See GENERATION_STATUS.md for progress and recovery. The manifest maps stable story IDs to verified GitHub Release archives and SHA-256 checksums. Each batch report contains individual file measurements. Sync using the application repository's scripts.sync_recordings command with read-only access.
""",
        "AGENTS.md": """# Audio release rules

Use the approved George v1 renderer in bedtime-battle-stories. Read GENERATION_STATUS.md before resuming. Only commit metadata, reports and documentation. Never commit binaries, tokens, ZIPs or story text. Keep releases private and immutable. Verify a full authenticated download before publishing completion metadata. Do not change parental approval. Stop on mismatches and investigate.
""",
    }
    for name, content in docs.items():
        path = repo / name
        if not path.exists():
            path.write_text(content)
        elif content not in path.read_text():
            with path.open("a") as f:
                f.write("\n" + content)


def checkout(work):
    private()
    repo = work / "metadata"
    if not repo.exists():
        run("gh", "repo", "clone", REPO, repo)
    url = run("git", "remote", "get-url", "origin", cwd=repo)
    if url.removesuffix(".git") not in (
        "https://github.com/" + REPO,
        "git@github.com:" + REPO,
    ):
        raise ValueError("Wrong audio checkout")
    # Recover a process killed after writing metadata but before committing it.
    # Only the dedicated checkout's committed tree is authoritative.
    if run("git", "status", "--porcelain", cwd=repo):
        import time

        repo.rename(work / f"metadata-interrupted-{time.time_ns()}")
        run("gh", "repo", "clone", REPO, repo)
    run("git", "pull", "--ff-only", cwd=repo)
    run("git", "push", "origin", "HEAD", cwd=repo)
    metadata_files(repo)
    probe = work / "profile.sha256"
    if (
        not (work / "verified" / probe.name).exists()
        or not probe.exists()
        or digest(work / "verified" / probe.name) != digest(probe)
    ):
        from scripts.production_audio import PROFILE_SHA

        probe.write_text(PROFILE_SHA + "  george-storytelling-v1.json\n")
        upload("storage-check-v1", probe, work / "verified")
    return repo


def blank(stories):
    return {
        key: dict(
            **identity(s),
            status="pending",
            validation="pending",
            batch=None,
            audio_sha256=None,
            size=None,
            duration=None,
            generated_at=None,
            release=None,
            seconds=None,
        )
        for key, s in stories.items()
    }


def summarize(repo, rows, reports, current):
    complete = [r for r in rows.values() if r["status"] == "complete"]
    good = [r for r in rows.values() if r["validation"] == "passed"]
    failed = [k for k, r in rows.items() if r["status"] == "failed"]
    pending = len(rows) - len(complete)
    avg = sum(r["seconds"] for r in good) / len(good) if good else 0
    progress = dict(
        total=len(rows),
        uploaded=len(complete),
        remaining=pending,
        failed=failed,
        current_batch=current,
        completed_batches=[b for b in reports if reports[b]["verified"]],
        validated=len(good),
        duration_seconds=round(sum(r["duration"] for r in good), 3),
        mp3_bytes=sum(r["size"] for r in good),
        archive_bytes=sum(r["bytes"] for r in reports.values()),
        mean_worker_seconds=round(avg, 3),
        estimated_worker_hours=round((len(rows) - len(good)) * avg / 3600, 2),
    )
    write(repo / "audio_manifest.json", dict(stories=rows, batches=reports))
    write(repo / "generation_progress.json", progress)
    (repo / "GENERATION_STATUS.md").write_text(
        "# George v1 production\n\n"
        + (
            "Staged locally. GitHub publication and retrieval are pending.\n\n"
            if any(not b["verified"] for b in reports.values())
            else ""
        )
        + "\n".join(f"- {k.replace('_',' ')} — {v}" for k, v in progress.items())
        + "\n\nFrom the bedtime-battle-stories audio/production branch with the approved Kokoro bundle installed, run "
        "`PYTHONPATH=.:/tmp/tts98 .venv/bin/python -m scripts.audio_release --work /workspace/shared/production --models /tmp/narration --workers 2 --batch-size 10`. "
        "Use the same work directory to recover unuploaded files. A fresh workspace must restore any offline staging backup first. "
        "The command checks private access, reconciles release hashes, publishes pending archives first, and resumes missing IDs. "
        "Only verified releases with pushed metadata count. Worker hours exclude upload time. Automated checks cannot assess pronunciation.\n"
    )
    for batch, report in reports.items():
        write(repo / (batch + ".json"), report)


def package(work, batch, records, folder, stories, known):
    path = work / (batch + ".zip")

    tmp = path.with_suffix(".part")
    with ZipFile(tmp, "w") as z:
        for key, row in records.items():
            if not matches(row, stories[key]) or row["validation"] != "passed":
                raise ValueError("Incorrect association")
            audio = folder / row["filename"]
            result = inspect(audio)
            h = result["audio_sha256"]
            if any(row[k] != v for k, v in result.items()) or known.get(h, key) != key:
                raise ValueError(f"Duplicate or invalid recording: {key}")
            known[h] = key
            z.write(audio, row["filename"])
        z.writestr(
            "checksums.json",
            json.dumps({r["filename"]: r["audio_sha256"] for r in records.values()}),
        )
    with ZipFile(tmp) as z:
        for row in records.values():
            if sha(z.read(row["filename"])) != row["audio_sha256"]:
                raise ValueError("Archive verification failed")
    if path.exists():
        if digest(path) != digest(tmp):
            raise ValueError("Conflicting local archive")
        tmp.unlink()
    else:
        tmp.replace(path)
    return dict(
        bytes=path.stat().st_size,
        sha256=digest(path),
        verified=False,
        asset=path.name,
        tag=batch,
        records=records,
    )


def publish(repo, work, rows, reports, batch):
    report = reports[batch]
    path = work / report["asset"]
    if (
        not re.fullmatch(r"batch_\d{3,}", batch)
        or report["asset"] != batch + ".zip"
        or report["tag"] != batch
    ):
        raise ValueError("Bad batch identity")
    if digest(path) != report["sha256"]:
        raise ValueError("Staged archive checksum mismatch")
    hashes = {r["audio_sha256"]: k for k, r in rows.items() if r.get("audio_sha256")}
    with ZipFile(path) as z:
        for key, record in report["records"].items():
            h = record["audio_sha256"]
            if (
                record["validation"] != "passed"
                or hashes.get(h, key) != key
                or any(
                    record[k] != rows[key][k]
                    for k in (
                        "story_id",
                        "source_sha256",
                        "profile_sha256",
                        "filename",
                        "voice",
                        "profile",
                        "matchup_id",
                        "winner",
                    )
                )
                or sha(z.read(record["filename"])) != h
            ):
                raise ValueError("Invalid release record " + key)
            hashes[h] = key
    upload(batch, path, work / "verified")
    report["verified"] = True
    for key, r in report["records"].items():
        rows[key] = dict(
            r,
            status="complete",
            batch=batch,
            release=f"https://github.com/{REPO}/releases/download/{batch}/{path.name}",
        )
    summarize(repo, rows, reports, None)
    run(
        "git",
        "add",
        "README.md",
        "AGENTS.md",
        "audio_manifest.json",
        "generation_progress.json",
        "GENERATION_STATUS.md",
        batch + ".json",
        cwd=repo,
    )
    if run("git", "diff", "--cached", "--name-only", cwd=repo):
        run("git", "commit", "-m", "Verify " + batch, cwd=repo)
    run("git", "push", "origin", "HEAD", cwd=repo)


def load(repo, stories):
    path = repo / "audio_manifest.json"
    if not path.exists():
        return blank(stories), {}
    data = json.loads(path.read_text())
    rows = data["stories"]
    if rows.keys() != stories.keys() or any(
        not matches(r, stories[k]) for k, r in rows.items()
    ):
        raise ValueError("Source or profile mismatch, review before resuming")
    return rows, data["batches"]


def main(args):
    work = args.work.resolve()
    work.mkdir(parents=True, exist_ok=True)
    lock = (work / "production.lock").open("a")
    fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    stories = library()
    local = work / "offline"
    local.mkdir(exist_ok=True)
    metadata_files(local)
    remote = None if args.stage_only else checkout(work)
    rows, reports = load(remote or local, stories)
    if remote:
        assets = releases()
        for tag, report in reports.items():
            if not report["verified"]:
                # Metadata may have reached GitHub before release storage was enabled.
                # Require the exact original ZIP. Never count or regenerate these IDs.
                if not (work / (tag + ".zip")).is_file():
                    raise FileNotFoundError(
                        f"Restore {tag}.zip from the checkpoint backup"
                    )
                publish(remote, work, rows, reports, tag)
                continue
            asset = assets.get(tag, {}).get(report["asset"])
            if (
                not asset
                or asset["size"] != report["bytes"]
                or asset.get("digest") not in (None, "sha256:" + report["sha256"])
            ):
                raise ValueError(f"Missing or altered release {tag}")
            if not asset.get("digest"):
                from scripts.sync_recordings import fetch

                verify = work / "verified"
                verify.mkdir(exist_ok=True)
                fetch(verify, tag, report)
        _, staged = load(local, stories)
        unknown = (
            {t for t in assets if t.startswith("batch_")}
            - reports.keys()
            - staged.keys()
        )
        if unknown:
            raise ValueError(
                f"Restore checkpoint before resuming orphan releases {unknown}"
            )
        for tag, report in staged.items():
            if tag in reports:
                if reports[tag]["sha256"] != report["sha256"]:
                    raise ValueError("Conflicting checkpoint")
                continue
            reports[tag] = report
            publish(remote, work, rows, reports, tag)
        summarize(local, rows, reports, None)
        if args.publish_only:
            return
    verify_model(args.models)
    if args.regenerate and args.regenerate not in stories:
        raise ValueError("Unknown story ID")
    targets = (
        [args.regenerate]
        if args.regenerate
        else [k for k in rows if rows[k]["status"] not in ("complete", "staged")]
    )
    folder = work / "stage"
    # Prefer recovered receipts, then untouched IDs, then previous failures.
    targets.sort(
        key=lambda k: (
            not (folder / (k + ".json")).exists(),
            rows[k]["status"] == "failed",
        )
    )
    with ProcessPoolExecutor(args.workers) as pool:
        while targets:
            batch = f"batch_{len(reports)+1:03}"
            if args.regenerate:
                folder = work / ("replace-" + batch)
            keys, targets = targets[: args.batch_size], targets[args.batch_size :]
            summarize(local, rows, reports, batch)
            tasks = [(folder, args.models, stories[k]) for k in keys]
            records = {}
            while tasks:
                for r in pool.map(generate, tasks):
                    key = r["story_id"]
                    print(batch, key, r["status"], flush=True)
                    if r["status"] == "failed":
                        if rows[key]["status"] != "complete":
                            rows[key] = r
                    else:
                        records[key] = dict(r, batch=batch, release=None)
                missing = len(keys) - len(records)
                if not missing or not targets:
                    break
                # Leave exhausted retries flagged and fill from the unprocessed queue.
                tasks = [(folder, args.models, stories[k]) for k in targets[:missing]]
                targets = targets[missing:]
            if not records:
                summarize(local, rows, reports, batch)
                raise ValueError("Review failed recordings")
            known = {
                r["audio_sha256"]: k for k, r in rows.items() if r.get("audio_sha256")
            }
            try:
                reports[batch] = package(work, batch, records, folder, stories, known)
            except ValueError as exc:
                write(
                    local / f"{batch}.review.json",
                    {"review": str(exc), "ids": list(records)},
                )
                raise
            rows.update(records)
            summarize(local, rows, reports, batch)
            if remote:
                publish(remote, work, rows, reports, batch)
                summarize(local, rows, reports, None)
            if len(records) != len(keys):
                raise ValueError(
                    "Partial batch published or staged. Check failed records before continuing."
                )
            if args.once:
                break


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--models", type=Path, default=ROOT.parent / "models")
    parser.add_argument("--workers", type=int, default=1)
    parser.add_argument("--batch-size", type=int, default=250)
    parser.add_argument("--regenerate")
    parser.add_argument("--publish-only", action="store_true")
    parser.add_argument("--once", action="store_true")
    parser.add_argument("--stage-only", action="store_true")
    options = parser.parse_args()
    if options.stage_only and options.publish_only:
        parser.error("choose staging or publication")
    if min(options.workers, options.batch_size) < 1:
        parser.error("positive workers and batch size required")
    main(options)
