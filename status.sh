#!/usr/bin/env bash
cd "$(dirname "$0")"
source scripts/owner-env.sh
git log -1 --oneline
systemctl --user status bedtime-battle-stories --no-pager || true
host=${BBS_HOST:-127.0.0.1}
[[ $host != 0.0.0.0 ]] || host=127.0.0.1
curl --noproxy '*' -fsS "http://$host:${BBS_PORT:-8502}/healthz"
echo
curl --noproxy '*' -fsS "http://$host:${BBS_PORT:-8502}/healthz/audio" | "$BBS_VENV/bin/python" -m json.tool
