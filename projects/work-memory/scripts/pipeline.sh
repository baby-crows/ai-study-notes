#!/bin/bash
# 새 기록을 위키까지 반영하는 한 줄 명령. 각 단계가 실패하면 거기서 멈춘다.
set -euo pipefail
python3 scripts/scan_inbox.py          # 1. 키·비밀번호가 섞였는지, 지시문 의심 문장
bash scripts/manifest.sh add            # 2. 새 원본 지문 기록
bash scripts/extract-all.sh             # 3. 새 원본만 동시 추출 + 인용 검사
bash scripts/run.sh "/ingest" 40 1.00   # 4. 위키 반영 + 사후 검사
