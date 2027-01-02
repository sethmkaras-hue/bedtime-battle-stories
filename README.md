# Bedtime Battle Stories

Pick eight creatures, follow seven friendly battles and discover tonight’s champion. The Ubuntu service runs FastAPI and SQLite on the home network. Browsers stream prerecorded MP3s from the same server. Gameplay works offline.

**[Install and manage the server](PRODUCTION_DEPLOYMENT.md)** · [Integration evidence](AUDIO_INTEGRATION_REPORT.md) · [Story writing guide](docs/STORY_WRITING_GUIDE.md)

Keep this checkout and [bedtime-stories-audio](https://github.com/sethmkaras-hue/bedtime-stories-audio) together under ~/apps. After installing the prerequisites and configuring GitHub CLI as the server owner, run these commands from this checkout.

```bash
./install.sh
./status.sh
```

Open http://localhost:8502 on the server or replace localhost with its LAN address. Unlock grown-up controls in Settings and review scripts at [/static/battles.html](http://localhost:8502/static/battles.html) on the same host. Fresh scripts are pending. Adults can preview the matching recording before approval. Individual approval is the default. See [parental controls](PRODUCTION_DEPLOYMENT.md#audio-troubleshooting-and-parental-controls) for explicit edition-wide consent and audio diagnostics.

## Tonight’s adventure

Select a world and eight compatible creatures. Watch a battle and optionally predict its winner. The simulation chooses the outcome before script selection. The player loads the current chapter only. Tap Play if autoplay is blocked. Use pause, seek or replay as needed. Finish listening or choose the read-along reveal to advance. Start another adventure from the champion screen.

The creature book plays prepared names independently of story narration. Sync verifies the complete 167-name George MP3 bundle before switching playback. Existing clips stay on disk. No narration engine, model, API key or GPU is needed by the service.

## Development

Run the offline suite in a development virtual environment with production variables unset.

```bash
python -m pip install -r requirements.txt -r requirements-media.txt
python -m pytest -q
```

Use START_APP.sh for production mode. Direct Uvicorn startup without BBS_PRODUCTION or BBS_AUDIO_DIR retains the development generation workflow. See [historical runtime and importer notes](docs/LEGACY_RUNTIME.md) for optional research, image tools, media experiments and upgrade history. Keep local databases, approvals, credentials, generated media and user preferences out of Git.
