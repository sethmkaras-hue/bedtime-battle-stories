source scripts/owner-env.sh
mkdir -p "$BBS_STATE"
mode="${1:---force}"
if [[ "$mode" == --rollback-names && "$job" != audio ]]; then exit 2; fi
case "$mode" in --auto|--force|--rollback|--rollback-names|--local) ;; *) exit 2;; esac
exec 9>"$BBS_STATE/maintenance.lock"
flock -n 9 || { echo "Another update is running"; exit 0; }
log="$BBS_STATE/$job.log"
exec > >(tee -a "$log") 2>&1
echo "$(date -Is) $job $mode"
trap 'echo "$(date -Is) result=$?"' EXIT
if [[ "$job" == audio ]]; then
  if [[ "$mode" == --auto ]]; then
    interval="${BBS_AUDIO_INTERVAL_MINUTES:-15}"
    (( interval > 0 )) || exit 0
    now=$(date +%s)
    last=$(cat "$BBS_STATE/last-audio" 2>/dev/null || echo 0)
    (( now - last >= interval * 60 )) || exit 0
    echo "$now" > "$BBS_STATE/last-audio"
  fi
  "$BBS_VENV/bin/python" -m scripts.sync_audio "$mode"
else
  "$BBS_VENV/bin/python" -m scripts.deployment "$mode"
fi
