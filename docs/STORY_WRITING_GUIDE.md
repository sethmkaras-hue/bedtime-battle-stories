# Battle Library

## Deployment

Use the existing Ubuntu checkout, Python 3.12+ and port 8502. Stop the app and back up the SQLite database and local media first. Keep the same BBS_DB_PATH as the server. Leave sample mode off. With the repository as the working directory, run

```bash
python3 -m venv .venv  # only if absent
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m scripts.battles validate
.venv/bin/python -m scripts.battles import
.venv/bin/python -m scripts.battles status
bash START_APP.sh
```

For an existing installation with reviewed edits, import only new files by passing their paths after `import`. An identical import is a no-op. A stale or conflicting import aborts the transaction. Use the existing parent passphrase or run `.venv/bin/python scripts/configure_parent.py` interactively for first setup. Open Settings, unlock grown-up controls, follow Battle Library. Filter by matchup and winner to see variations. Choose missing to see unwritten slots. Each save applies to a single card and refreshes the list. Save before switching filters. Export downloads the current page of up to 50 saved scripts. Browser imports require an unlocked parent session and do not change the roster.

## Data and compatibility

Startup creates four additive SQLite tables. The CLI import activates the roster in the same transaction as the scripts. Membership in battle_roster maps reference IDs to local IDs. Only members can enter new tournaments after activation. Other records remain available in the encyclopedia. The original 164 records, media and saved chapters are retained. To revert the pool only, stop the app, back up SQLite, and clear battle_roster membership in a transaction. An empty roster restores legacy selection. For a full rollback restore the pre-import backup with the matching code.

The mapping below uses the reference catalog. Local IDs may differ. The importer checks case-insensitive names, category and habitat and fails on missing or conflicting catalog rows. Three absent entries are added only if missing. Troodon is a disputed identification, Megalodon an extinct shark and Sawshark a group name. All three are unverified game labels. Tyrannosaurus Rex uses the existing genus entry. Thresher Shark uses Common thresher, not Bigeye or Pelagic. Great Hammerhead and Shortfin Mako omit the trailing “Shark” locally. No reference, pronunciation, rating or artwork has received scientific approval.

**Active roster** (reference ID in parentheses)

**Dinosaurs** — Tyrannosaurus Rex (1), Triceratops (2), Velociraptor (11), Spinosaurus (13), Stegosaurus (3), Ankylosaurus (7), Brachiosaurus (6), Allosaurus (4), Giganotosaurus (98), Carnotaurus (16), Dilophosaurus (18), Parasaurolophus (8), Pachycephalosaurus (15), Diplodocus (5), Brontosaurus (10), Apatosaurus (9), Iguanodon (14), Utahraptor (107), Deinonychus (12), Ceratosaurus (17), Styracosaurus (29), Therizinosaurus (24), Oviraptor (25), Gallimimus (21), Protoceratops (27), Maiasaura (44), Edmontosaurus (39), Corythosaurus (40), Kentrosaurus (58), Albertosaurus (103), Baryonyx (96), Suchomimus (97), Carcharodontosaurus (99), Acrocanthosaurus (100), Argentinosaurus (72), Dreadnoughtus (74), Compsognathus (20), Troodon (165), Megalosaurus (95), Tarbosaurus (102).

**Sharks** — Great White Shark (111), Megalodon (166), Tiger Shark (113), Bull Shark (115), Great Hammerhead Shark (114), Shortfin Mako Shark (117), Whale Shark (112), Thresher Shark (143), Goblin Shark (142), Greenland Shark (121), Blue Shark (116), Lemon Shark (135), Blacktip Reef Shark (131), Nurse Shark (118), Sawshark (167).

**Marine reptiles** — Mosasaurus (153), Liopleurodon (159), Plesiosaurus (155), Kronosaurus (158), Tylosaurus (154).

The battle_scripts table holds validated JSON and a manual-edit flag. The parent editor increments the version on every save, protects the row from batch overwrites and marks old battle_audio rows outdated. Audio metadata includes story ID, version, engine (open text for Piper, Kokoro, Chatterbox or another provider), voice, duration in seconds, path relative to data/battle_audio, status and generation timestamp. Only ready files can be previewed. Keep audio outside Git.

The existing chapter flow still records WANT and THINK separately, uses WANT or simulation for the actual result, and replays stored chapters. The future selector `app.battles.reserve(conn, left, right, winner)` takes local IDs after that decision. Call within a write transaction only for a new chapter. It rotates least recently used approved versions with ready audio via battle_usage. When integrating playback, verify the audio file, save the selected script and recording with the chapter, and reuse that snapshot for replay. Keep current generation as fallback. No playback cutover or new TTS engine is enabled here.

## Continuing after approval

Give a future Codex session this instruction only after review.

> I approve continuing with one batch of 50. Read AGENTS.md, the writing guide, progress tracker, combat profiles, manifest and existing batches. Reconcile any parent exports first. Write only missing slots in the order specified by the tracker. Validate, test, update progress and stop for review. Do not generate audio or approve stories.

1. Run the following from the repository root. Export to a new directory outside the tracked batches. Check local edits against the repository. Exclude all occupied slots, including rejected and replacement requests, unless the user authorizes replacement.
   ```bash
   .venv/bin/python -m scripts.battles status
   .venv/bin/python -m scripts.battles export /tmp/battle-review-002
   .venv/bin/python -m scripts.battles validate
   .venv/bin/python -m scripts.battles missing
   ```
2. Read data/battle_library/manifest.json in order. Each ID encodes environment, ascending reference IDs, winner and variation. Example `terrestrial-1-13-w1-v2` means first 1, second 13, winner 1, loser 13, variation 2. The matchup ID is `terrestrial-1-13`. There are 780 terrestrial and 190 aquatic pairs with five variations for each possible winner. The command `manifest` rebuilds the slot index and schema from profiles and the Pydantic model. Do not rebuild for ordinary batches.
3. Write a new JSON array in data/battle_library/batches following schema.json and 001.json. Start at version 1 and pending. Count whitespace-separated words. Use intensity moderate or strong. Write each story directly, drawing on both profiles. Aim for 50–65 words, 5–7 sentences and 25–30 seconds read aloud. Vary the first attacker, terrain, tactics, injury, rhythm and ending. Give each creature meaningful physical action and include a counterattack. Let a smaller winner exploit cover or footing. Track injuries consistently, show why the loser cannot continue and end with the actual winner’s name and “wins!” Avoid gore, supernatural features, invented anatomy and references to earlier rounds.
4. Run the checks below. Validation rejects invalid fields, inconsistent IDs, counts and duplicates. Review shared word triples, pacing and announcement warnings manually. Listen for repetition and review biological plausibility separately. On the intended development database, import only the new file.
   ```bash
   .venv/bin/python -m scripts.battles validate
   .venv/bin/python -m pytest -q
   .venv/bin/python -m scripts.battles import data/battle_library/batches/002.json
   .venv/bin/python -m scripts.battles status
   ```
5. Update the progress tracker, including approval and audio counts, the next filename and priority gaps. Stop for review.
