set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."
export XDG_RUNTIME_DIR="${XDG_RUNTIME_DIR:-/run/user/$(id -u)}"
export PATH="$HOME/.local/bin:/usr/local/bin:$PATH"
export GIT_TERMINAL_PROMPT=0 GH_PROMPT_DISABLED=1
if [[ -f .env ]]; then set -a; source ./.env; set +a; fi
export BBS_STATE="${BBS_STATE:-$HOME/.local/state/bedtime-battle-stories}"
export BBS_AUDIO_DIR="${BBS_AUDIO_DIR:-$(dirname "$PWD")/bedtime-stories-audio}"
export BBS_PRODUCTION=1
if [[ -s "$BBS_STATE/venv" ]]; then BBS_VENV=$(cat "$BBS_STATE/venv"); fi
export BBS_VENV="${BBS_VENV:-.venv}"
