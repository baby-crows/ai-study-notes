---
description: (연습용 샘플) 잘 만든 실제 장표를 장표 라이브러리에 패턴으로 등록한다. 원본 내용은 지우고 틀만 남긴다.
argument-hint: "<덱.pptx> <쪽번호>"
disable-model-invocation: true
allowed-tools: Read Glob Write Bash(python3 scripts/decklib.py *) Bash(bash scripts/render.sh *)
---
대상: $ARGUMENTS

1. `python3 scripts/decklib.py dump <덱> <쪽>`으로 도형 트리(id, 종류, 위치, 글자)를 보고, `bash scripts/render.sh <덱>`으로 그 쪽을 그림으로도 본다.
2. 이 장표가 **어떤 모양의 말**을 담는 틀인지 정한다. 내용이 아니라 구조로 이름을 짓는다(예: "대상 3개: 사실 → 방향"). 원본의 고객·프로젝트 이름은 패턴 정의에 쓰지 않는다.
3. `patterns/<id>.json`을 쓴다 (정의는 이 폴더 한 곳에만 둔다. `patterns/`와 `templates/`는 git에 올라가지 않는다):
   `{"id", "page", "name", "use_when": "근거가 어떤 모양일 때 쓰는가", "not_for": "쓰면 안 되는 경우", "slots": {"칸이름": {"shape": 도형id, "max": 글자수, "desc": "무엇을 쓰는 칸인지"}}, "keep_text": [그대로 둘 글자 도형 id], "drop": [지울 도형 id]}`
   - 여러 줄 칸은 `"type": "list", "lines": 줄수`. 차트는 `"type": "chart", "categories": n, "series": n`.
   - `max`는 원본 글자 수를 기준으로 잡는다. 권고 테두리처럼 **자리에 의미가 있는 칸**은 desc에 적는다.
   - 칸으로 지정하지 않은 글자는 등록할 때 전부 지워지고, 그림은 빠진다. 번호 원이나 범례처럼 남길 것만 keep_text에 넣는다.
4. `python3 scripts/decklib.py add <덱> patterns/<id>.json` — 라이브러리에 넣고 `patterns/_index.json` 순서에도 올린다.
5. `python3 scripts/decklib.py list`로 확인하고, 등록된 패턴에 원본 고유명사가 남지 않았는지 보고한다.
