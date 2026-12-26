# George v1 production

Use the approved profile and renderer from d32af07 unchanged. Run the producer in the Codex workspace, never as part of app startup. The storage account needs Contents read/write for the private sethmkaras-hue/bedtime-stories-audio repository initialized with a README. Authenticate Git and gh with the authorized account. Use a single publisher and a dedicated checkout. Never put the work directory inside the app checkout.

## Resume in Codex

Read the private repository's GENERATION_STATUS.md and the workspace's offline/GENERATION_STATUS.md if present. Restore an unuploaded checkpoint into the same work directory if this is a fresh environment. A checkpoint backup must include offline/ and its batch ZIP files. The producer checks release sizes and GitHub digests, verifies downloads when necessary, refuses conflicting batches, and publishes staged ZIPs before new inference. It never replaces a release asset. A metadata push must succeed before continuing. An interrupted dirty checkout is retained separately.

Install the repository's audio requirements and NumPy in a Python 3.12 environment with FFmpeg, git and GitHub CLI. In the original workspace the approved CPU dependencies are under /tmp/tts98 and the bundle under /tmp/narration. Restore missing dependencies or weights on a new machine with the first two commands.

```sh
.venv/bin/python -m pip install -r requirements-audio.txt numpy
.venv/bin/python scripts/setup_audio.py kokoro --model-dir /tmp/narration
export PYTHONPATH=.:/tmp/tts98
.venv/bin/python -m scripts.audio_release --work /workspace/shared/production --models /tmp/narration --workers 2 --batch-size 10
```

The default is 250 per release and one worker. Use smaller checkpoints when runtime is limited. Each worker holds one two-thread CPU engine. Use --once for one new batch, --publish-only for pending archives without synthesis, or --regenerate STORY_ID for a replacement in a new immutable release. Use --stage-only --once only for offline recovery. Never run concurrent publishers from different workspaces. If a conflict or orphan release is reported, restore its original offline report and ZIP before resuming. Preserve the stage directory for interrupted generation. Failed attempts leave review files. Examine failed or questionable recordings before retrying.

Checks cover source identity, pinned model and renderer, MP3 decoding, 24 kHz mono at 128 kbps, 12–45 seconds, integrated loudness from −21 to −15 LUFS, true peak from −15 to below −0.1 dBTP, no silence of 1.3 seconds or longer below −45 dB, and unique hashes. These are technical review thresholds. They cannot establish correct speech, natural phrasing or pronunciation. Identity comes from the generation records, not speech recognition.

## Linux playback and synchronization

Use the app's service account and production BBS_DB_PATH. Back up the database and media. Follow STORY_WRITING_GUIDE.md to import missing scripts and activate the roster first. Authenticate gh to github.com with a fine-grained read-only Contents token limited to the private audio repository using a credential manager or injected GH_TOKEN. Never log the token. No model or TTS dependency is needed for sync or recorded playback.

```sh
.venv/bin/python -m scripts.sync_recordings
```

The sync checks trusted release hashes, resumes partial downloads where supported, writes verified MP3 files to data/battle_audio by digest and story ID, and records readiness only for matching local text. Existing bytes are checked before reuse. Logs go to stderr. No reviews are changed. Only approved matching scripts are eligible, so an entirely pending library keeps the existing chapter flow. The app reserves a variation after choices and simulation, preloads it when known, then rechecks current approval, version, text and bytes on playback. The browser URL uses the battle ID to avoid revealing the result. No speculative future winner is chosen. Missing recordings retain the existing fallback and show availability in the player.

Optional daily schedule for a checkout in ~/bedtime-battle-stories, using a user service. Adjust paths for other installations. Provide the same BBS_DB_PATH and credentials to the service through its environment or a private mode 0600 ~/.config/bedtime-battle-stories/server.env outside Git.

```sh
mkdir -p ~/.config/systemd/user
cp scripts/systemd/bedtime-audio-sync.* ~/.config/systemd/user/
systemctl --user daemon-reload
systemctl --user enable --now bedtime-audio-sync.timer
journalctl --user -u bedtime-audio-sync.service
```

If GitHub CLI works for metadata but the release upload host rejects its credentials, configure BBS_RELEASE_TOKEN as a Cloud network secret for HTTPS POST to uploads.github.com. Use a fine-grained token restricted to bedtime-stories-audio with Contents read/write. The uploader sends that secret only to the fixed asset endpoint and refuses redirects. Keep gh authenticated separately for repository operations and download verification. Never paste credentials into chat or commit them.
