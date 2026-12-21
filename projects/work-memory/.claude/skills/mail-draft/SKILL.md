---
description: wiki/를 근거로 메일 초안을 out/에 쓴다. 보내지는 않는다.
argument-hint: "[받는 사람] [용건]"
disable-model-invocation: true
allowed-tools: Read Glob Grep Write
---
요청: $ARGUMENTS

1. `wiki/people/`에서 받는 사람을, `wiki/`에서 용건과 관련된 사실을 찾는다.
2. `out/mail-<받는사람>-<YYYY-MM-DD>.md`에 쓴다. 형식: 제목 / 본문(결론 먼저, 6문장 이내, 존댓말) / 구분선 / "근거" 목록(`[src: ...]` 그대로) / "보내기 전 확인할 것" 목록.
3. 위키에서 아직 정해지지 않은 것은 정해진 것처럼 쓰지 않는다. 본문에서 `[확인 필요: ...]`로 표시하고 "보내기 전 확인할 것"에도 넣는다.
4. 메일을 실제로 보내는 도구는 쓰지 않는다.
