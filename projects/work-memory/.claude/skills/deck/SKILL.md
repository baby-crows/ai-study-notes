---
description: wiki/를 근거로 PPT를 만든다. 장표 내용은 JSON으로 쓰고 스크립트가 pptx로 바꾼다.
argument-hint: "[주제] [장수]"
disable-model-invocation: true
allowed-tools: Read Glob Grep Write Bash(python3 scripts/make_deck.py *)
---
요청: $ARGUMENTS

1. `wiki/`를 읽고 `out/deck.json`을 쓴다. 최상위는 `{"title", "subtitle", "slides": [...]}`. 장마다 `kind`를 내용에 맞게 고른다:
   - `bullets`: `{"headline", "bullets": [...]}` — 판단·결론 나열
   - `two_col`: `{"headline", "left": {"title", "bullets"}, "right": {"title", "bullets"}}` — 대비(정해진 것/안 정해진 것, A안/B안)
   - `table`: `{"headline", "columns": [...], "rows": [[...]]}` — 일정, 담당, 항목별 상태 (7행 5열 이내)
   - `chart`: `{"headline", "chart": {"type": "bar|line", "categories": [...], "series": [{"name", "values": [...]}]}}` — 숫자 비교·추이
   모든 장에 `source`(근거 위키 파일)가 필수, `takeaway`는 선택.
2. 규칙: headline은 주제어가 아니라 **결론 문장**(10~60자). bullets는 묶음당 4개 이내, 각 40자 이내. bullets만 연달아 쓰지 말고 숫자가 있으면 chart, 날짜·상태가 있으면 table을 쓴다. 위키에 없는 숫자 금지. 정해지지 않은 것은 "미정".
3. `python3 scripts/make_deck.py out/deck.json out/deck.pptx`를 실행한다. 실패하면 JSON을 고쳐 다시 실행한다.
4. 장별 headline 목록만 보고한다.
