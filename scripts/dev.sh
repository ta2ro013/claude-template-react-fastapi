#!/usr/bin/env bash
# Start the API and the Vite dev server. Ctrl-C stops both.
set -euo pipefail

root=$(cd "$(dirname "$0")/.." && pwd)
backend_pid=

cleanup() {
  if [[ -n "$backend_pid" ]]; then
    kill "$backend_pid" 2>/dev/null || true
    wait "$backend_pid" 2>/dev/null || true
  fi
}
trap cleanup EXIT INT TERM

cd "$root/backend"
uv run uvicorn app.main:app --reload --host 127.0.0.1 --port 8000 &
backend_pid=$!

cd "$root/frontend"
npm run dev
