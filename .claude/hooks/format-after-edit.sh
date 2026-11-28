#!/usr/bin/env bash
# Format the file Claude just edited. Missing tools and formatter
# failures exit 0 so an edit is never rolled back by the hook.
file=$(jq -r '.tool_input.file_path // empty' 2>/dev/null || true)
if [[ -z "$file" || ! -f "$file" ]]; then
  exit 0
fi

root=${CLAUDE_PROJECT_DIR:-}
if [[ -z "$root" ]]; then
  root=$(cd "$(dirname "$0")/../.." && pwd)
fi

case "$file" in
  "$root"/*) ;;
  *) exit 0 ;;
esac

case "$file" in
  */node_modules/* | */.venv/* | */dist/* | */.pytest_cache/* | */.ruff_cache/*) exit 0 ;;
esac

case "$file" in
  *.py)
    ruff_bin="$root/backend/.venv/bin/ruff"
    if [[ -x "$ruff_bin" ]]; then
      "$ruff_bin" format "$file" >/dev/null 2>&1 || true
    fi
    ;;
  *.ts | *.tsx | *.js | *.jsx | *.css | *.json)
    case "$file" in
      "$root"/frontend/*) ;;
      *) exit 0 ;;
    esac
    prettier_bin="$root/frontend/node_modules/.bin/prettier"
    if [[ -x "$prettier_bin" ]]; then
      (cd "$root/frontend" && "$prettier_bin" --write --ignore-unknown "$file" >/dev/null 2>&1) || true
    fi
    ;;
esac

exit 0
