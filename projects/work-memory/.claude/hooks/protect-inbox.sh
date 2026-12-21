#!/bin/bash
# inbox/ 원본은 고치지 못하게 막는다. 입력을 못 읽으면 막는 쪽으로 끝낸다.
f=$(jq -r '.tool_input.file_path // empty') || exit 2
case "$f" in
  */inbox/*|inbox/*) echo "inbox/는 원본이라 수정할 수 없습니다. 고칠 내용은 wiki/에 쓰세요: $f" >&2; exit 2 ;;
esac
exit 0
