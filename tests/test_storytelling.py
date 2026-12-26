import json
import re
from pathlib import Path

from scripts.storytelling import PROFILE, plan


def test_comparison_performance():
    original = json.loads(Path("data/battle_library/batches/001.json").read_text())[0]["text"]
    lines, speeds, pauses = zip(*plan(original))
    assert speeds == (.90, .90, .91, .91, .87, .89)
    assert pauses == (300, 380, 250, 285, 460, 0)
    assert lines[-1] == "Tee Rex wins!"
    assert all(phrase in " ".join(lines) for phrase in ("drinking, and", "free, and", "one step, and"))


def test_spoken_content_and_boundary_guards():
    audio = PROFILE["audio"]
    assert audio["fade_ms"] <= audio["guard_ms"]
    for file in Path("data/battle_library/batches").glob("*.json"):
        for row in json.loads(file.read_text()):
            source = row["text"]
            lines, _, pauses = zip(*plan(source))
            assert pauses[-2:] == (460, 0)
            assert min(pauses[:-1]) >= 2 * audio["guard_ms"]
            spoken = " ".join(lines)
            for name, alias in PROFILE["spoken"].items():
                spoken = spoken.replace(alias, name)
            assert re.findall(r"\w+", spoken.lower()) == re.findall(r"\w+", source.lower())
