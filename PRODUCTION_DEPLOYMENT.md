# Ubuntu production deployment

Use Ubuntu 24.04 or 26.04 with systemd, an ordinary owner login, and at least 10 GB free for the two checkouts, virtual environment, 3.42 GB of MP3s, cached release ZIPs and working space. Allow extra space for backups, retained versions and pictures. The server needs GitHub and package access during setup and updates. Playback needs only the LAN.

## Install

Log in directly as the owner, including over SSH. Keep the default paths below. For an existing installation, stop the old launcher, back up data/ and .env privately while stopped, and preserve any custom database, importer and media directories. Resolve any local Git changes before proceeding. Keep an incompatible old virtual environment outside the checkout and let installation create a fresh one.

```bash
sudo apt update
sudo apt install -y git gh python3 python3-venv cron curl util-linux
sudo systemctl enable --now cron
gh auth login --hostname github.com --git-protocol https --web
gh auth setup-git
gh repo view sethmkaras-hue/bedtime-stories-audio --json name
mkdir -p "$HOME/apps"
cd "$HOME/apps"
(
  set -e
  if [ ! -d bedtime-battle-stories ]; then
    git clone -b main https://github.com/sethmkaras-hue/bedtime-battle-stories.git
  fi
  cd bedtime-battle-stories
  test -z "$(git status --porcelain)"
  git switch --no-overwrite-ignore main
  git pull --ff-only
  ./install.sh
  ./status.sh
)
```

Use GitHub credentials with read access to both repositories and releases, available to the same owner in a noninteractive session after reboot. Avoid credentials in remotes, .env or crontab. Protect the owner account and its GitHub CLI configuration. Automatic updates execute trusted main branch code as this owner.

The installer creates a private .env if absent, reuses the configured venv, installs requirements.txt, activates the fixed roster and imports missing stories into SQLite. It preserves existing scripts and decisions. Audio sync installs the verified George name bundle and preserves prior name clips. Existing audio checkouts must be clean on main. The installer enables user lingering, installs the user unit, restarts and health checks it, manages one marked cron block and synchronizes audio. Rerunning enables updates and retries sync. The service can serve text during initial downloads. If interrupted, rerun ./sync-audio.sh --force after fixing the cause.

## Configuration and data

The launcher and maintenance jobs source owner-only Bash assignments from .env. Use chmod 600 .env. Restart after service configuration changes. Defaults follow.

```bash
BBS_HOST=0.0.0.0
BBS_PORT=8502
BBS_AUDIO_DIR="$HOME/apps/bedtime-stories-audio"
BBS_AUDIO_INTERVAL_MINUTES=15
BBS_PYTHON=python3
BBS_VENV=.venv
BBS_DB_PATH="$HOME/apps/bedtime-battle-stories/data/creatures.sqlite3"
BBS_STATE="$HOME/.local/state/bedtime-battle-stories"
```

The actual audio default is the sibling checkout. Keep production sample mode off and catalog mode on. Back up data/ including SQLite, pronunciation assets and parent settings, any custom paths, .env and deployment state. Keep browser site storage for preferences. Rollbacks change code or playback metadata only. Restore a compatible database backup separately if a schema migration requires it.

## Operate as the owner

```bash
cd ~/apps/bedtime-battle-stories
systemctl --user start bedtime-battle-stories
systemctl --user stop bedtime-battle-stories
systemctl --user restart bedtime-battle-stories
./status.sh
journalctl --user -u bedtime-battle-stories -n 100 --no-pager
tail -n 50 ~/.local/state/bedtime-battle-stories/{app,audio}.log
crontab -l
./auto-update.sh --force
./sync-audio.sh --force
./install.sh --disable-updates
./install.sh --enable-updates
```

Choose commands individually. Disable updates before intentionally leaving the service stopped. For foreground diagnosis stop the unit first and run ./START_APP.sh. Check http://localhost:8502/healthz for ok and 9700 catalog entries. This count measures indexed media. Force sync to check disk contents.

Cron checks app main every minute. A shared nonblocking lock skips busy runs. The updater refuses dirty or divergent trees, fast-forwards changed commits, builds a separate environment when requirements change, checks imports and database initialization on temporary data, then restarts and probes local health. Unchanged code stays running. Failed deployments restore the prior checkout and environment and suppress automatic retries of that revision. Network fetch failures leave the running app intact. A managed detached HEAD after rollback is expected. Use the updater for future deployments. Rotate maintenance logs periodically.

Audio cron wakes 20 seconds later and checks the remote only at the configured interval in whole minutes. Set the interval to 0 to disable automatic audio checks. Git stores manifests and receipts. GitHub Releases store batches without LFS. Sync verifies canonical IDs, matchup, source hashes, ZIP receipts and MP3 hashes, reuses .bbs/zips and installs only missing media under media/<sha256>/<story_id>.mp3 in the audio checkout. It atomically replaces .bbs/active.json only after full verification. Old files remain readable during playback. No service restart is required.

## Recovery

```bash
./auto-update.sh --rollback
./sync-audio.sh --rollback
```

Use the relevant command only after a previous successful version exists. Manual rollback pauses that updater until its --force command deploys successfully. Audio rollback switches the index while leaving the checkout in place. Use ./sync-audio.sh --local to recheck the checked-out revision using cached ZIPs offline. Missing archives still require GitHub. Preserve conflicting files for inspection, move only confirmed damaged copies outside the checkout, then force sync. Check free space, gh auth status, owner permissions and logs for failed downloads. For service errors check loginctl show-user "$USER" -p Linger, the Python version, port conflicts and the journal. After correcting repeated start failures run systemctl --user reset-failed bedtime-battle-stories and restart.

## Home acceptance checklist

- [ ] Reboot without an interactive owner login. Confirm the unit, journal, cron logs, health count and unchanged data.
- [ ] Use hostname -I to find the LAN address. Open http://SERVER-IP:8502 in desktop and iPhone/iPad Safari on the same Wi-Fi. Restrict the port to trusted devices. Plain HTTP exposes traffic to the local network. Avoid port forwarding.
- [ ] Unlock Settings → Grown-up controls. Open /static/battles.html on that host. Preview and review scripts individually. A fresh database has zero approved scripts. Preserve existing approvals. Unreviewed matchups or outcomes without an approved script use a read-along chapter. Changed text cannot play an unrelated clip.
- [ ] With reviewed scripts for both outcomes, play land and ocean brackets. Tap Play if Safari requires a gesture. Check name speakers, pause, lock/unlock, resume, seek, replay, manual reveal, end reveal and restart with no overlap.
- [ ] Disconnect WAN while keeping Wi-Fi. Repeat playback. Check missing media fallback in a test copy. Reconnect and check forced sync, no-change polls and rollback on a test deployment.

## Audio troubleshooting and parental controls

Run ./status.sh or curl http://localhost:8502/healthz/audio. The journal prints the same diagnostics at startup. Check directory and production_manifest against BBS_AUDIO_DIR. The service reads the checked deployment snapshot .bbs/active.json. A repository clone alone lacks the release files. Use ./sync-audio.sh --force to download missing bundles and verify hashes. Health counts readable files of expected size. Sync and actual playback also verify SHA-256. Inspect the audio log for permission, authentication, checksum and free-space errors. Do not replace a damaged file until it has been preserved for inspection.

When available_files is 9700 but eligible is zero, check review status in /static/battles.html. By default the server plays individually approved scripts only. A parent who wants the complete unedited edition can opt in by adding this line to the private .env, then restarting the user service.

```bash
BBS_PARENT_LIBRARY=298203cdd7d9964b2edbd7d5bd53931ebe6d4c66e7a6a935a6a4074836b29983
```

This permits pending, unedited canonical scripts for this specific edition. It does not alter any approval status. Rejected, flagged or manually edited pending scripts remain excluded. A change to the story ID, matchup or text inventory invalidates the selection. Remove the line and restart to return to individual approvals only. Start a new battle after changing selection. Existing text-only chapters keep their original story. An unavailable clip never causes another script's audio to play.

The separate pronunciations/manifest.json in the audio repository indexes a private release. Sync validates all 167 names before swapping .bbs/names.json. Existing clips stay on disk. Refresh the browser and start a new battle to pick up new URLs. For a subsequent name release use ./sync-audio.sh --rollback-names to return to the previous validated name index. This pauses automatic audio sync until --force.

Production prediction cards now submit the guess directly. Choose an optional desired winner in the selector before guessing. Skip leaves the prediction empty. With predictions disabled the desired winner remains a separate optional choice.

## Current pronunciation checks

After an update, run ./status.sh and check both name_recordings (index entries) and available_names (verified MP3s). Both should be 167. Production never selects legacy WAVs. If the counts differ or the name index is missing, check BBS_AUDIO_DIR and the audio log, then run ./sync-audio.sh --force. Refresh any open browser tabs. A healthy story count alone does not confirm that name sync succeeded.

The browser requests /api/story/names/{local_id} on each tap. A 503 indicates that the index or file needs attention. A 404 indicates that the creature or its catalog mapping is missing. See the [screen gallery and browser checks](docs/ui/README.md).
