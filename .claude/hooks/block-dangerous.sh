#!/usr/bin/env bash
# Deny destructive bash even when it is wrapped in a compound command.
# Recursive rm is denied except when every target is .playwright_mcp
# (Playwright MCP snapshots). Exit 0 with no output to leave the normal
# permission flow unchanged.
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
      deny "再帰削除 (rm -r / rm -rf) は禁止です。例外は .playwright_mcp 配下だけです。"
    fi
    for target in "${targets[@]}"; do
      if ! is_playwright_output "$target"; then
        deny "再帰削除 (rm -r / rm -rf) は禁止です。例外は .playwright_mcp 配下だけです。"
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
