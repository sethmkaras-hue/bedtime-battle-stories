# George storytelling v1

The opt-in preview renderer in `scripts/storytelling.py` reads `data/george-storytelling-v1.json`. It leaves app defaults, approvals and cached narration alone. Use a dedicated KokoroProvider in a single CPU worker. Reuse that provider for subsequent stories. Pass the unmodified story text and a fresh destination. The renderer requires the repository's Kokoro v1.0 Sherpa bundle, audio requirements, NumPy and FFmpeg with libmp3lame.

```python
from app.audio.providers import KokoroProvider
from scripts.storytelling import render

provider = KokoroProvider("data/models")
render(provider, story["text"], destination)
```

The first two sentences use the opening speed. The last two always use resolution and winner speeds. Other sentences use action speed. The longest pause precedes the winner. An exclamation or question otherwise takes precedence over the opening, action or pre-resolution gap. Commas cue shorter breaks within the same synthesis pass. Each sentence has a quiet guard with a squared sine fade at each end. Guard time counts toward the pause. Loudness normalization applies once to the assembled story.

Pronunciations are listening candidates. Check them before production. Keep this profile and renderer version together and give changed settings a new version and cache identity. No batch scheduling or approval changes are part of this preview.
