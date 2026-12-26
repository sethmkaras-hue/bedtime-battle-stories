"""Single-story Kokoro preview. Call render with a reusable KokoroProvider and a fresh MP3 path."""
import json
import re
import subprocess
from pathlib import Path
from tempfile import NamedTemporaryFile

from app.audio.phonemes import phoneme_sentences

PROFILE = json.loads((Path(__file__).resolve().parents[1] / "data/george-storytelling-v1.json").read_text())


def plan(text):
    text = text.replace("’", "'")
    for name, spoken in PROFILE["spoken"].items():
        text = re.sub(r"\b" + re.escape(name) + r"\b", spoken, text, flags=re.I)
    for phrase in PROFILE["comma_after"]:
        text = re.sub(r"\b" + re.escape(phrase) + r"(?= and )", r"\g<0>,", text)
    sentences = re.split(r"(?<=[.!?])\s+", text.strip())
    for i, sentence in enumerate(sentences):
        left = len(sentences) - i
        role = "winner" if left == 1 else "resolution" if left == 2 else "opening" if i < 2 else "action"
        if left == 1:
            pause = 0
        else:
            if left == 2:
                key = "before_winner"
            elif sentence.endswith(("!", "?")):
                key = "exclamation"
            elif left == 3:
                key = "before_resolution"
            else:
                key = "opening" if i == 0 else "action"
            pause = PROFILE["pause_ms"][key]
        yield sentence, PROFILE["speed"][role], pause


def render(provider, text, destination):
    import numpy as np
    import sherpa_onnx as sh

    settings = PROFILE["audio"]
    rate = settings["sample_rate"]
    model, voices, tokens = provider.model_files()
    if provider.engine is None:
        kokoro = sh.OfflineTtsKokoroModelConfig(model=str(model), voices=str(voices), tokens=str(tokens))
        cpu = sh.OfflineTtsModelConfig(kokoro=kokoro, provider="cpu", num_threads=2)
        provider.engine = sh.OfflineTts(sh.OfflineTtsConfig(model=cpu, max_num_sentences=1))

    def ipa(sentence):
        return " ".join("".join(map(chr, row)) for row in phoneme_sentences(sentence, "en-gb", tokens))

    def samples(ms):
        return round(rate * ms / 1000)

    pad = samples(settings["guard_ms"])
    ramp = np.sin(np.linspace(0, np.pi / 2, samples(settings["fade_ms"]))) ** 2
    parts = [np.zeros(samples(settings["lead_ms"]))]
    for sentence, speed, pause in plan(text):
        phones = ipa(sentence)
        for name, pronunciation in PROFILE["ipa"].items():
            if name in sentence:
                phones = phones.replace(ipa(name), pronunciation)
        if len(phones) > 510:
            raise ValueError("Sentence exceeds Kokoro context")
        cfg = sh.GenerationConfig()
        cfg.sid = provider.speaker_ids[PROFILE["voice"]]
        cfg.speed = speed
        cfg.phoneme_codepoints = [list(map(ord, phones))]
        audio = provider.engine.generate(sentence, cfg)
        x = np.asarray(audio.samples, dtype="f")
        active = np.flatnonzero(abs(x) > settings["threshold"])
        if not active.size or audio.sample_rate != rate:
            raise ValueError("Unexpected Kokoro output")
        x = np.pad(x, pad)[active[0]:active[-1] + 2 * pad + 1]
        x[:len(ramp)] *= ramp
        x[-len(ramp):] *= ramp[::-1]
        parts.append(x)
        if pause:
            parts.append(np.zeros(samples(pause) - 2 * pad))
    parts.append(np.zeros(samples(settings["tail_ms"])))
    norm = "loudnorm=I={lufs}:TP={true_peak}:LRA={range}".format(**settings)
    destination = Path(destination)
    with NamedTemporaryFile(dir=destination.parent, suffix=".mp3") as tmp:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(rate),
                        "-ac", "1", "-i", "-", "-af", norm, "-ar", str(rate), "-c:a",
                        "libmp3lame", "-b:a", f"{settings['kbps']}k", tmp.name],
                       input=np.concatenate(parts).astype("<f4").tobytes(), check=True)
        destination.hardlink_to(tmp.name)
