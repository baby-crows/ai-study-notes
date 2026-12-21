---
description: wiki/를 근거로 PPT를 만든다. 장표 내용은 JSON으로 쓰고 스크립트가 pptx로 바꾼다.
argument-hint: "[주제] [장수]"
disable-model-invocation: true
allowed-tools: Read Glob Grep Write Bash(python3 scripts/make_deck.py *)
---
요청: $ARGUMENTS

1. `wiki/`를 읽고 `out/deck.json`을 쓴다. 형식:
   `{"title": "...", "subtitle": "...", "slides": [{"headline": "결론을 담은 한 문장", "bullets": ["...", "..."], "source": "파일 이름들"}]}`
2. 규칙: 장마다 headline은 주제어가 아니라 **결론 문장**. bullets는 4개 이내, 각 40자 이내. 위키에 없는 숫자 금지. 정해지지 않은 것은 "미정"이라고 쓴다.
3. `python3 scripts/make_deck.py out/deck.json out/deck.pptx`를 실행한다. 실패하면 JSON을 고쳐 다시 실행한다.
4. 장별 headline 목록만 보고한다.
