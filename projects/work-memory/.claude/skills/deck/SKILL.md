---
description: wiki/를 근거로 PPT를 만든다. 장표 내용은 JSON으로 쓰고 스크립트가 pptx로 바꾼다.
argument-hint: "[주제] [장수]"
disable-model-invocation: true
allowed-tools: Read Glob Grep Write Bash(python3 scripts/make_deck.py *)
---
요청: $ARGUMENTS

1. `wiki/`를 읽고 먼저 **이야기 순서**를 정한다: 첫 장은 전체 결론(summary), 그 뒤는 결론을 받치는 근거 장들, 마지막은 다음 할 일(flow).
2. `out/deck.json`을 쓴다. 최상위는 `{"title", "subtitle", "slides": [...]}`. 장마다 내용의 모양에 맞는 `kind`를 고른다:
   - `summary`: `{"blocks": [{"lead": "굵은 한 문장", "bullets": [...]}]}` — 글로 쓰는 요약. 덱에 한두 장만.
   - `matrix`: `{"columns": [...], "rows": [[...]], "highlight_col": 2}` — 항목×기준 표. 첫 열이 행 이름. 계획 대 현재, 담당·기한·상태.
   - `compare`: `{"left": {"title", "bullets"}, "right": {"title", "bullets"}, "highlight": "right"}` — 요청 대 답, A안 대 B안.
   - `chart`: `{"chart": {"title", "type": "bar|line", "categories", "series": [{"name", "values"}], "highlight": "범주 이름"}, "panel": {"title", "bullets"}}` — 숫자 비교와 오른쪽 해석.
   - `flow`: `{"steps": [{"title", "bullets"}], "panel": {"title", "bullets"}}` — 3~5단계 일정·절차와 오른쪽 해석.
   모든 장에 `headline`과 `source`(근거 위키 파일)가 필수. `tag`(제목 앞 분류어), `notes`(각주)는 선택.
   규칙: headline은 주제어가 아니라 **결론 문장**(12~70자). 같은 kind를 연달아 두 번 쓰지 않는다. 글머리표는 `[라벨] 내용` 꼴로 쓰면 라벨이 굵게 나온다. 위키에 없는 숫자 금지, 추정은 notes에 "추정"이라고 적는다. 정해지지 않은 것은 "미정".
3. `python3 scripts/make_deck.py out/deck.json out/deck.pptx`를 실행한다. 실패하면 JSON을 고쳐 다시 실행한다.
4. 장별 headline 목록만 보고한다.
