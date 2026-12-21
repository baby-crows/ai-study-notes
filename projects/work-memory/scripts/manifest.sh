#!/bin/bash
# inbox 원본의 지문(sha256)을 기록하고, 나중에 바뀐 게 없는지 검사한다.
#   manifest.sh add    새로 들어온 파일만 지문 추가
#   manifest.sh check  기록된 파일이 한 글자라도 바뀌었으면 실패
set -euo pipefail
m=inbox.sha256; touch "$m"
case "${1:-check}" in
  add)   find inbox -type f | sort | while read -r f; do grep -qF "  $f" "$m" || sha256sum "$f" >> "$m"; done
         echo "지문 $(wc -l < "$m")개" ;;
  check) sha256sum --quiet -c "$m" && echo "원본 $(wc -l < "$m")개 그대로" ;;
esac
