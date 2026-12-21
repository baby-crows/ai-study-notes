#!/bin/bash
# 무인 실행 래퍼: 상한을 걸고 돌린 뒤, 보고문이 아니라 "실제로 무슨 일이 있었는지"를 검사한다.
#   bash scripts/run.sh "/ingest" [최대턴=40] [예산달러=1.00]
set -uo pipefail
prompt="$1"; turns="${2:-40}"; budget="${3:-1.00}"
mkdir -p .runs; log=".runs/$(date +%Y%m%d-%H%M%S)-$(echo "$prompt" | tr -c 'A-Za-z0-9' '_' | cut -c1-24).json"
bash scripts/manifest.sh check >/dev/null || { echo "[중단] 실행 전에 이미 원본이 바뀌어 있음" >&2; exit 1; }
before=$(git status --porcelain -uall -- . | sort)

claude -p "$prompt" --output-format json --permission-mode acceptEdits \
  --max-turns "$turns" --max-budget-usd "$budget" \
  --strict-mcp-config --mcp-config '{"mcpServers":{}}' \
  --disallowedTools "mcp__*" "WebFetch" "WebSearch" < /dev/null > "$log"

fail=0
jq -e '.is_error == false' "$log" >/dev/null || { echo "[실패] is_error 또는 출력 형식 이상 ($(jq -r '.subtype // "?"' "$log" 2>/dev/null))"; fail=1; }
echo "턴 $(jq -r '.num_turns // "?"' "$log") / 비용 \$$(jq -r '.total_cost_usd // "?"' "$log") / 거부 $(jq -r '.permission_denials | length' "$log")건"
jq -r '.permission_denials[]? | "  거부: \(.tool_name) \((.tool_input.command // .tool_input.file_path // "")[0:90])"' "$log"
bash scripts/manifest.sh check >/dev/null || { echo "[실패] 실행 중 inbox 원본이 바뀜"; fail=1; }
outside=$(comm -13 <(echo "$before") <(git status --porcelain -uall -- . | sort) | awk '{print $NF}' \
  | grep -vE '(^|/)(staging|wiki|out|\.runs)/|quarantine\.txt$|inbox\.sha256$' || true)
[ -z "$outside" ] || { echo "[실패] 허용 폴더 밖이 바뀜:"; echo "$outside" | sed 's/^/  /'; fail=1; }
if ls wiki/*.md >/dev/null 2>&1; then python3 scripts/lint_wiki.py | tail -1; [ "${PIPESTATUS[0]}" -eq 0 ] || fail=1; fi
[ $fail -eq 0 ] && echo "[통과] $log" || echo "[확인 필요] $log"
exit $fail
