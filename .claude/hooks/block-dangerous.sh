#!/usr/bin/env bash
# Deny destructive bash even when it is wrapped in a compound command.
# Exit 0 with no output to leave the normal permission flow unchanged.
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

if printf '%s' "$lower" | grep -Eq '(^|[;&|`(])[[:space:]]*rm[[:space:]]+(-[a-z]*r[a-z]*|--recursive)'; then
  deny "再帰削除 (rm -r / rm -rf) は禁止です。対象ファイルを指定して削除してください。"
fi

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
