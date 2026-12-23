---
description: (연습용 샘플) wiki/를 근거로 PPT를 만든다. 먼저 맥락을 정리하고, 장표 라이브러리에서 내용의 모양에 맞는 패턴을 골라 채운다.
argument-hint: "[주제] [누가 읽는지] [장수]"
disable-model-invocation: true
allowed-tools: Read Glob Grep Write Bash(python3 scripts/decklib.py *) Bash(python3 scripts/make_deck.py *) Bash(bash scripts/render.sh *)
---
요청: $ARGUMENTS

장표는 틀에 글자를 채우는 일이 아니다. **할 말이 먼저 있고, 그 말의 모양에 맞는 틀을 고른다.** 맞는 틀이 없으면 억지로 넣지 않는다.

## 1. 맥락 정리 → `out/deck-brief.md`
`wiki/`를 읽고 아래를 짧게 쓴다. 위키에 없는 것은 쓰지 않는다.
- **읽는 사람**과 그 사람이 이 자료를 보고 **내려야 할 판단** 하나
- **한 문장 답**: 그 판단에 대한 지금의 답
- **받치는 말 2~4개**: 각각 한 문장. 이것이 본문 장의 제목이 된다
- 받치는 말마다 **근거의 모양**: 대상이 몇 개인가 / 선택지와 권고가 있는가 / 숫자 비교인가(지표 몇 개 × 대상 몇 개) / 시간 순서인가 / 순환인가 / 원칙 나열인가
- **말하지 않을 것**: 위키에 있지만 이 판단과 상관없어 뺀 것

## 2. 패턴 고르기
- `python3 scripts/decklib.py list`로 패턴과 "쓸 때 / 쓰지 말 때"를 본다. (`templates/library.json`이 없으면 맨 아래 "라이브러리가 없을 때"로 간다.)
- 받치는 말마다 근거의 모양이 "쓸 때"와 **정확히** 맞는 패턴만 고른다. 대상이 2개인데 3개짜리 패턴에 하나를 지어 넣거나, 권고가 없는데 권고안 패턴을 쓰지 않는다.
- 맞는 패턴이 없는 말은 brief의 "맞는 패턴 없음"에 적는다: 어떤 모양의 틀이 있으면 되는지 한 줄.
- 같은 패턴을 두 번 쓰지 않는다. 표지(cover)로 시작하고 끝 장(end)으로 닫는다.

## 3. 채우기 → `out/plan.json`
형식: `{"slides": [{"pattern": "패턴 id", "slots": {"칸": "글자" 또는 ["줄", "줄"]}, "source": "근거 위키 파일"}]}`
- title 칸은 주제어가 아니라 **결론 문장**. 앞에 `[분류] `를 붙일 수 있다.
- 칸 설명이 `[라벨] 내용` 꼴을 요구하면 그대로 쓴다. 라벨은 2~6자.
- 칸마다 글자 수 제한이 있다. 넘치면 문장을 줄이지 말고 **무엇을 뺄지** 정한다.
- 위키에 없는 숫자 금지. 추정은 "(추정)", 정해지지 않은 것은 "미정".
- `python3 scripts/decklib.py fill out/plan.json out/deck.pptx`. 오류가 나면 plan.json을 고쳐 다시 실행한다.

## 4. 눈으로 확인
- `bash scripts/render.sh out/deck.pptx`를 실행하고 `out/preview/p-*.png`를 Read로 본다.
- 볼 것: 글자가 상자 밖으로 넘치는가, 줄이 겹치는가, 빈 칸이 남았는가, 제목이 두 줄을 넘는가, 장만 봐도 제목의 주장이 납득되는가.
- 문제가 있으면 plan.json을 고쳐 다시 만든다. 두 번까지.

## 5. 보고
1. 한 문장 답과 장별 제목
2. 장마다 고른 패턴과 이유 한 줄
3. 맞는 패턴이 없어 뺀 말과 필요한 틀
4. PowerPoint에서 직접 볼 것(미리보기는 대체 글꼴이라 줄바꿈이 다를 수 있다)

## 라이브러리가 없을 때
`out/deck.json`을 쓰고 `python3 scripts/make_deck.py out/deck.json out/deck.pptx`를 실행한다. 형식과 장표 종류(summary, matrix, compare, chart, flow)는 `scripts/make_deck.py` 맨 위 설명을 따른다. 1번(맥락 정리)과 4번(눈으로 확인)은 똑같이 한다.
