#!/bin/bash
# Edit/Write가 쓸 수 있는 곳을 "허용 목록"으로 제한한다: staging/ wiki/ out/ templates/patterns/ 만.
# 입력을 못 읽거나 경로가 이상하면 막는다(fail closed).
root="${CLAUDE_PROJECT_DIR:-$PWD}"
f=$(jq -r '.tool_input.file_path // empty' 2>/dev/null) || { echo "hook 입력을 읽지 못함" >&2; exit 2; }
[ -n "$f" ] || { echo "file_path 없음" >&2; exit 2; }
abs=$(realpath -m -- "$( [ "${f#/}" = "$f" ] && echo "$root/$f" || echo "$f" )")
case "$abs" in
  "$root"/staging/*|"$root"/wiki/*|"$root"/out/*|"$root"/templates/patterns/*) exit 0 ;;
esac
echo "쓰기 금지 경로: $f (쓸 수 있는 곳: staging/ wiki/ out/ templates/patterns/)" >&2
exit 2
