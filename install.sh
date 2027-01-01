#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
umask 077
if [[ ! -e .env ]]; then
  printf '%s\n' 'BBS_HOST=0.0.0.0' 'BBS_PORT=8502' 'BBS_AUDIO_INTERVAL_MINUTES=15' > .env
fi
source scripts/owner-env.sh
cron_jobs(){
  local existing
  existing=$(LC_ALL=C crontab -l 2>&1) || { [[ "$existing" == *"no crontab"* ]] || { echo "$existing" >&2; return 1; }; existing=""; }
  {
    printf '%s\n' "$existing" | sed '/# BEGIN BBS MANAGED/,/# END BBS MANAGED/d'
    if [[ $1 == on ]]; then
      echo '# BEGIN BBS MANAGED'
      printf '* * * * * cd "%s" && ./auto-update.sh --auto >/dev/null 2>&1\n' "$PWD"
      printf '* * * * * sleep 20 && cd "%s" && ./sync-audio.sh --auto >/dev/null 2>&1\n' "$PWD"
      echo '# END BBS MANAGED'
    fi
  } | crontab -
}
case "${1:-}" in
  --disable-updates) cron_jobs off; exit;;
  --enable-updates) cron_jobs on; exit;;
esac
mkdir -p "$BBS_STATE"
exec 8>"$BBS_STATE/maintenance.lock"
flock -n 8 || { echo "Maintenance running. Retry installation when it finishes."; exit 1; }
if [[ ! -x "$BBS_VENV/bin/python" ]]; then "${BBS_PYTHON:-python3}" -m venv "$BBS_VENV"; fi
"$BBS_VENV/bin/python" -m pip install -r requirements.txt
"$BBS_VENV/bin/python" -m scripts.bootstrap_local
if [[ ! -d "$BBS_AUDIO_DIR/.git" ]]; then
  git clone --branch main https://github.com/sethmkaras-hue/bedtime-stories-audio.git "$BBS_AUDIO_DIR"
fi
exclude="$BBS_AUDIO_DIR/.git/info/exclude"
for entry in /.bbs/ /media/; do
  grep -qxF "$entry" "$exclude" || printf '\n%s\n' "$entry" >> "$exclude"
done
units="$HOME/.config/systemd/user"
mkdir -p "$units"
sed "s|^WorkingDirectory=.*|WorkingDirectory=$PWD|" scripts/bedtime-battle-stories.service > "$units/bedtime-battle-stories.service"
if [[ $(loginctl show-user "$USER" -p Linger --value) != yes ]]; then sudo loginctl enable-linger "$USER"; fi
systemctl --user daemon-reload
systemctl --user enable bedtime-battle-stories.service
"$BBS_VENV/bin/python" -c "from scripts.deployment import restart; restart()"
cron_jobs on
"$BBS_VENV/bin/python" -m scripts.sync_audio --force 2>&1 | tee -a "$BBS_STATE/audio.log"
