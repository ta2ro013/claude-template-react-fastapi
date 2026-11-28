#!/usr/bin/env bash
# Deny destructive bash even when it is wrapped in a compound command.
# Recursive rm is denied except when every target is under .playwright_mcp
# or under /tmp (after collapsing . and ..). Exit 0 with no output to leave
# the normal permission flow unchanged.
command=$(jq -r '.tool_input.command // empty' 2>/dev/null || true)
if [[ -z "$command" ]]; then
  exit 0
fi

lower=$(printf '%s' "$command" | tr '[:upper:]' '[:lower:]')

deny() {
  jq -n --arg reason "$1" '{
    hookSpecificOutput: {
      hookEventName: "PreToolUse",
      permissionDecision: "deny",
      permissionDecisionReason: $reason
    }
  }'
  exit 0
}

is_playwright_output() {
  local path="$1"
  path="${path%/}"
  if [[ "$path" == *..* || -z "$path" ]]; then
    return 1
  fi
  case "$path" in
    .playwright_mcp | .playwright_mcp/* | ./.playwright_mcp | ./.playwright_mcp/*)
      return 0
      ;;
  esac
  if [[ "$path" == */.playwright_mcp || "$path" == */.playwright_mcp/* ]]; then
    return 0
  fi
  return 1
}

# Lexical absolute path. Returns 1 if the path is not absolute or climbs above /.
normalize_abs() {
  local path="$1" part out=""
  local -a parts=() raw=()
  [[ "$path" == /* ]] || return 1
  IFS=/ read -ra raw <<< "$path"
  for part in "${raw[@]}"; do
    [[ -z "$part" || "$part" == "." ]] && continue
    if [[ "$part" == ".." ]]; then
      [[ ${#parts[@]} -eq 0 ]] && return 1
      unset 'parts[-1]'
      continue
    fi
    parts+=("$part")
  done
  for part in "${parts[@]}"; do
    out+="/$part"
  done
  [[ -z "$out" ]] && out="/"
  printf '%s' "$out"
}

# /tmp and its children only. /tmpfoo and /tmp/../etc stay denied.
is_under_tmp() {
  local path="$1" normalized
  path="${path%/}"
  [[ -n "$path" ]] || return 1
  normalized=$(normalize_abs "$path") || return 1
  [[ "$normalized" == /tmp || "$normalized" == /tmp/* ]]
}

is_allowed_rm_target() {
  is_playwright_output "$1" || is_under_tmp "$1"
}

# Split on command separators, then inspect each rm.
while IFS= read -r segment; do
  segment="${segment#"${segment%%[![:space:]]*}"}"
  segment="${segment%"${segment##*[![:space:]]}"}"
  [[ -z "$segment" ]] && continue
  [[ "$segment" == rm[[:space:]]* ]] || continue

  read -ra tokens <<< "$segment"
  recursive=0
  targets=()
  for ((i = 1; i < ${#tokens[@]}; i++)); do
    token="${tokens[$i]}"
    token="${token#\'}"
    token="${token%\'}"
    token="${token#\"}"
    token="${token%\"}"
    if [[ "$token" == --recursive ]]; then
      recursive=1
    elif [[ "$token" == -* && "$token" == *r* ]]; then
      recursive=1
    elif [[ "$token" != -* ]]; then
      targets+=("$token")
    fi
  done

  if [[ "$recursive" -eq 1 ]]; then
    if [[ ${#targets[@]} -eq 0 ]]; then
      deny "再帰削除 (rm -r / rm -rf) は禁止です。例外は .playwright_mcp と /tmp 配下だけです。"
    fi
    for target in "${targets[@]}"; do
      if ! is_allowed_rm_target "$target"; then
        deny "再帰削除 (rm -r / rm -rf) は禁止です。例外は .playwright_mcp と /tmp 配下だけです。"
      fi
    done
  fi
done < <(printf '%s\n' "$lower" | sed -E 's/&&|;|\|\|/\n/g' | sed -E 's/\|/\n/g')

if printf '%s' "$lower" | grep -Eq 'git[[:space:]]+reset[[:space:]]+--hard'; then
  deny "git reset --hard は禁止です。"
fi

if printf '%s' "$lower" | grep -Eq 'git[[:space:]]+clean[[:space:]]+.*-f'; then
  deny "git clean -f は禁止です。"
fi

if printf '%s' "$lower" | grep -Eq 'git[[:space:]]+push[[:space:]]+'; then
  if printf '%s' "$lower" | grep -Eq -- '--force-with-lease'; then
    :
  elif printf '%s' "$lower" | grep -Eq -- '(--force([[:space:]]|$)|[[:space:]]-f([[:space:]]|$))'; then
    deny "force push は禁止です。通常の push か、どうしても必要なら --force-with-lease を使ってください。"
  fi
fi

if printf '%s' "$lower" | grep -Eq '(^|[;&|`(])[[:space:]]*sudo[[:space:]]'; then
  deny "sudo は禁止です。"
fi

exit 0
