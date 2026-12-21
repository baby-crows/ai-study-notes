#!/bin/bash
# 처음 상태로 되돌린다: 만들어진 결과를 지우고, 12-22 기록을 inbox에서 뺀다. (정답은 expected/에 남아 있다)
find staging wiki out -type f -delete 2>/dev/null
find wiki -mindepth 1 -type d -empty -delete 2>/dev/null
rm -f inbox/voice/2026-12-22-weekly.txt inbox/mail/2026-12-22-vendor-mail.txt inbox.sha256 quarantine.txt
mkdir -p staging wiki out
echo "초기화 완료. inbox 파일 $(find inbox -type f | wc -l)개"
