#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
source scripts/owner-env.sh
if [[ ! -x "$BBS_VENV/bin/python" ]]; then echo "The virtual environment is broken or absent. Run ./install.sh first." >&2; exit 1; fi
runtime="${BBS_PYTHON:-python3}"
probe='import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}{sys.abiflags}")'
if [[ "$("$runtime" -c "$probe")" != "$("$BBS_VENV/bin/python" -c "$probe")" ]]; then
  echo "Python mismatch. Set BBS_PYTHON to match $BBS_VENV or create a new environment." >&2
  exit 1
fi
if [[ "${BBS_SAMPLE_DATA:-0}" == 1 ]]; then export BBS_DB_PATH="${BBS_DB_PATH:-$PWD/data/sample.sqlite3}"; fi
exec "$BBS_VENV/bin/python" -m uvicorn app.main:app --host "${BBS_HOST:-0.0.0.0}" --port "${BBS_PORT:-8502}"
