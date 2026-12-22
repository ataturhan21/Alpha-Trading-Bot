#!/usr/bin/env bash
# 1-command start: installs the locked packages into .venv, then opens the app at http://localhost:8501.
#   ./start.sh           start the app (Ctrl+C stops it)
#   ./start.sh --check   start the app, wait until it answers, run demo.py, then stop it
# Needs uv (https://docs.astral.sh/uv/), which fetches Python and Poetry itself.
set -euo pipefail
cd "$(dirname "$0")"
command -v uv >/dev/null || { echo "Install uv first: https://docs.astral.sh/uv/getting-started/installation/" >&2; exit 1; }

[ -x .venv/bin/python ] || uv venv --quiet --python 3.12 .venv
VIRTUAL_ENV="$PWD/.venv" uvx --python 3.12 "poetry>=2,<3" install --no-root --only main --no-interaction --quiet

# LightGBM and XGBoost need the OpenMP library, which a new Mac does not have. scikit-learn ships a copy.
if [ "$(uname)" = Darwin ]; then
  export DYLD_FALLBACK_LIBRARY_PATH="$PWD/.venv/lib/python3.12/site-packages/sklearn/.dylibs"
fi

port="${PORT:-8501}"
app=(.venv/bin/python -m streamlit run "app/🤖Welcome.py" --server.address localhost --server.port "$port"
  --browser.gatherUsageStats false)
[ "${1:-}" = --check ] || exec "${app[@]}"

"${app[@]}" --server.headless true &
server=$!
trap 'kill "$server" 2>/dev/null || true' EXIT
for _ in $(seq 1 60); do
  if [ "$(curl -s "http://localhost:$port/_stcore/health" || true)" = ok ]; then
    .venv/bin/python demo.py
    kill "$server"
    wait "$server" 2>/dev/null || true
    echo "OK: the app answered on http://localhost:$port"
    exit 0
  fi
  sleep 1
done
echo "FAILED: the app did not answer within 60 seconds" >&2
exit 1
