"""Track the current ten-story production run without touching narration files."""

import fcntl
import json
import subprocess
import sys
import time
from pathlib import Path

from scripts.production_audio import REPO, digest


def git(repo, *args):
    return subprocess.check_output(["git", *args], cwd=repo, text=True).strip()


def update(work):
    repo = work / "metadata"
    stage = work / "stage"
    manifest = json.loads((repo / "audio_manifest.json").read_text())
    rows = manifest["stories"]
    reports = manifest["batches"]
    completed = [k for k, v in rows.items() if v["status"] == "complete"]
    pending = {k for k in rows if rows[k]["status"] != "complete"}
    batch = f"batch_{len(reports)+1:03}" if pending else "Finished"
    partial = []
    failures = {k for k in pending if rows[k]["status"] == "failed"}
    for path in stage.glob("*.json"):
        key = path.stem
        if key.endswith(".failure"):
            if key.split(".")[0] in pending:
                failures.add(key.split(".")[0])
        elif key in pending:
            row = json.loads(path.read_text())
            audio = path.with_suffix(".mp3")
            if (
                row["validation"] == "passed"
                and row["story_id"] == key
                and row["source_sha256"] == rows[key]["source_sha256"]
                and row["profile_sha256"] == rows[key]["profile_sha256"]
                and audio.exists()
                and digest(audio) == row["audio_sha256"]
            ):
                partial.append(key)
    failures.difference_update(partial)
    progress = json.loads((repo / "generation_progress.json").read_text())
    if progress["uploaded"] != len(completed):
        return
    # Use the completed release window, excluding downtime before production.
    times = git(repo, "log", "--format=%ct", "--grep=^Verify batch_").splitlines()
    if len(times) != len(reports) or len(times) < 2:
        return
    elapsed = int(times[0]) - int(times[-1])
    speed = (len(completed) - len(reports["batch_001"]["records"])) * 60 / elapsed
    hours = sum(rows[k]["seconds"] for k in completed) / 3600
    links = [
        f"- [{t}.zip](https://github.com/{REPO}/releases/download/{t}/{t}.zip) · [validation]({t}.json)"
        for t, b in reports.items()
        if b["verified"]
    ]
    content = f"""# George v1 production

- Published and verified — {len(completed):,} of {len(rows):,} ({len(completed)/len(rows):.2%})
- Remaining — {len(pending):,}
- Completed batches — {len(links)}
- Current batch — {batch} · {len(partial)} of 10 validated locally, excluded from published count
- Staged IDs — {', '.join(sorted(partial)) or 'none'}
- Failed or flagged — {', '.join(sorted(failures)) or 'none'}
- Published audio — {progress['duration_seconds'] / 3600:.3f} hours
- MP3 bytes — {progress['mp3_bytes']:,}
- Release archive bytes — {progress['archive_bytes']:,}
- Total processing — {hours:.2f} worker hours
- Wall time between first and latest verified release — {elapsed/3600:.2f} hours
- Throughput across that window — {speed:.3f} stories per minute
- Estimated remaining wall time at this rate — {len(pending)/speed/60:.1f} hours

## Resume

From bedtime-battle-stories on audio/production, check for an existing producer first.
If stopped, restore the approved model, dependencies and any offline checkpoint, then run

```sh
export PYTHONPATH=.:/tmp/tts98
.venv/bin/python -u -m scripts.audio_release --work /workspace/shared/production --models /tmp/narration --workers 2 --batch-size 10
```

In a second terminal run `.venv/bin/python -m scripts.audio_status /workspace/shared/production` while production is active.
Keep the work directory, including stage, offline and ZIPs. Each validated MP3 has a local receipt used on resume.
Reconcile published digests before inference. Review flagged recordings individually.
Technical validation cannot establish pronunciation or performance quality.

## Verified release assets

""" + "\n".join(links) + "\n"
    status = repo / "GENERATION_STATUS.md"
    if status.read_text() == content:
        return
    (work / "GENERATION_STATUS.md").write_text(content)
    # Avoid the publisher's package and commit window.
    if git(repo, "rev-parse", "HEAD") != git(repo, "rev-parse", "origin/main"):
        return
    if len(partial) >= 10 or git(repo, "status", "--porcelain"):
        return
    tmp = work / "status.tmp"
    tmp.write_text(content)
    tmp.replace(status)
    git(
        repo,
        "commit",
        "--only",
        "-m",
        f"Track {batch} receipts ({len(partial)})",
        "--",
        status.name,
    )
    git(repo, "push", "origin", "HEAD")


if __name__ == "__main__":
    work = Path(sys.argv[1]).resolve()
    with (work / "status.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        while True:
            try:
                update(work)
            except (OSError, ValueError, subprocess.CalledProcessError) as error:
                print(error, flush=True)
            with (work / "production.lock").open("a") as producer:
                try:
                    fcntl.flock(producer, fcntl.LOCK_EX | fcntl.LOCK_NB)
                    break
                except BlockingIOError:
                    pass
            time.sleep(25)
