#!/bin/bash
# 아직 staging에 없는 원본만 골라 동시에 추출한다.
set -uo pipefail
fail=0; pids=()
for f in inbox/*/*; do
  name=$(basename "$f"); [ -f "staging/${name%.*}.json" ] && continue
  bash scripts/extract.sh "$f" & pids+=($!)
done
for p in "${pids[@]:-}"; do [ -n "$p" ] && { wait "$p" || fail=1; }; done
python3 scripts/check_quotes.py || fail=1
exit $fail
