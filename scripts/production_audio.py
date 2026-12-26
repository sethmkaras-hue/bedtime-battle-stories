"""CPU narration and crash-safe local receipts. No writes to the application DB."""

import hashlib
import json
import re
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path

from app.battles import Batch, PROFILES, ROOT, SLOTS, audit

VERSION = "george-storytelling-v1"
VOICE = "bm_george"
REPO = "sethmkaras-hue/bedtime-stories-audio"
MODEL = {
    "model.onnx": "b40f62b166ac8164b0627ef48a0b358eda0985e272fb03ef5252e7206305da11",
    "tokens.txt": "6ebb6bb288f20f3ae8d004d3c2ca27697da27c037d75e81a60e2a6a663f95425",
    "voices.bin": "1c5a5b983d3d50d8586d437a51f3faa2da7919ce76a013c081e65671a3447c29",
}
PROFILE_SHA = "a3cfa520528a2a87b6bbdb65bcd191f7b12a29cdb746d5c135d0d7dd25f1cec3"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def digest(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def write(path, obj):
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(obj, sort_keys=True, indent=2) + "\n")
    tmp.replace(path)


def library():
    rows = []
    for path in sorted((ROOT / "batches").glob("*.json")):
        rows.extend(Batch.validate_json(path.read_bytes()))
    if (
        audit(rows)
        or len(rows) != len(SLOTS)
        or {s.story_id for s in rows} != set(SLOTS)
    ):
        raise ValueError("Incomplete or invalid library")
    return {s.story_id: s for s in rows}


def identity(s):
    return dict(
        story_id=s.story_id,
        matchup_id=s.matchup_id,
        winner=PROFILES[s.winner_id]["name"],
        source_sha256=sha(s.text.encode()),
        profile=VERSION,
        profile_sha256=PROFILE_SHA,
        filename=s.story_id + ".mp3",
        voice=VOICE,
    )


def inspect(path):
    if not path.stat().st_size:
        raise ValueError("Empty file")
    probe = json.loads(
        subprocess.check_output(
            ["ffprobe", "-v", "error", "-show_streams", "-of", "json", path]
        )
    )["streams"]
    (stream,) = probe
    duration = float(stream["duration"])
    if (
        stream["codec_name"],
        stream["bit_rate"],
        stream["sample_rate"],
        stream["channels"],
    ) != ("mp3", "128000", "24000", 1):
        raise ValueError("Invalid MP3 format")
    result = subprocess.run(
        [
            "ffmpeg",
            "-nostdin",
            "-hide_banner",
            "-xerror",
            "-i",
            path,
            "-af",
            "silencedetect=n=-45dB:d=1.3,ebur128=peak=true",
            "-f",
            "null",
            "-",
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    summary = result.stderr.split("Summary:")[-1]
    lufs = float(re.search(r"I:\s+(\S+) LUFS", summary)[1])
    peak = float(re.search(r"Peak:\s+(\S+) dBFS", summary)[1])
    if (
        not (12 <= duration <= 45 and -21 <= lufs <= -15 and -15 <= peak < -0.1)
        or "silence_start:" in result.stderr
    ):
        raise ValueError(
            f"Review silence, duration or levels: {duration}s {lufs} LUFS {peak} dBTP"
        )
    return dict(
        audio_sha256=digest(path),
        duration=duration,
        size=path.stat().st_size,
        lufs=lufs,
        peak=peak,
    )


def matches(row, story):
    return all(row.get(k) == v for k, v in identity(story).items())


def receipt(folder, story):
    path = folder / (story.story_id + ".json")
    audio = path.with_suffix(".mp3")
    if path.exists() and audio.is_file():
        row = json.loads(path.read_text())
        if (
            matches(row, story)
            and digest(audio) == row.get("audio_sha256")
            and row["validation"] == "passed"
        ):
            return row


def record(folder, story, elapsed):
    audio = folder / (story.story_id + ".mp3")
    row = dict(
        **identity(story),
        **inspect(audio),
        seconds=round(elapsed, 3),
        generated_at=datetime.fromtimestamp(
            audio.stat().st_mtime, timezone.utc
        ).isoformat(),
        status="staged",
        validation="passed",
    )
    write(audio.with_suffix(".json"), row)
    return row


def verify_model(model_dir):
    for name, expected in MODEL.items():
        if digest(model_dir / "kokoro-sherpa" / name) != expected:
            raise ValueError("Unexpected Kokoro v1.0 weights")
    if (
        digest(ROOT.parent / (VERSION + ".json")) != PROFILE_SHA
        or digest(Path(__file__).with_name("storytelling.py"))
        != "851a6ea54dcf280ecbe6330a9beb892ed90569bec1eb292be6551a090f3eacab"
    ):
        raise ValueError("Profile or renderer changed")


_provider = None


def generate(task):
    global _provider
    from app.audio.providers import KokoroProvider
    from scripts.storytelling import render

    folder, model_dir, story = task
    folder.mkdir(exist_ok=True, parents=True)
    existing = receipt(folder, story)
    if existing:
        return existing
    path = folder / (story.story_id + ".mp3")
    if _provider is None:
        _provider = KokoroProvider(model_dir)
    # If a crash left a rendered MP3 without a receipt, recover only when
    # the input intent matches this exact story and locked profile.
    intent = folder / (story.story_id + ".intent.json")
    if (
        path.is_file()
        and intent.exists()
        and matches(json.loads(intent.read_text()), story)
        and not path.with_suffix(".json").exists()
    ):
        try:
            elapsed = max(0, path.stat().st_mtime - intent.stat().st_mtime)
            return record(folder, story, elapsed)
        except (ValueError, subprocess.CalledProcessError):
            pass
    for attempt in range(3):
        try:
            if path.exists():
                path.rename(path.with_suffix(f".review-{time.time_ns()}.mp3"))
            write(intent, identity(story))
            start = time.monotonic()
            render(_provider, story.text, path)
            return record(folder, story, time.monotonic() - start)
        except Exception as error:
            failure = dict(
                **identity(story),
                validation="review",
                status="failed",
                error=str(error),
            )
            write(folder / f"{story.story_id}.{attempt}.failure.json", failure)
            if isinstance(error, ValueError):
                break
            _provider = KokoroProvider(model_dir)
    return failure
