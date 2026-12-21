---
description: wiki/의 프로젝트 문서를 한 장짜리 HTML 현황 브리프로 만든다.
argument-hint: "[프로젝트 파일 이름]"
disable-model-invocation: true
allowed-tools: Read Glob Grep Write
---
대상: wiki/projects/$ARGUMENTS

`out/brief.html` 한 파일로 만든다(외부 파일·폰트·스크립트 없이).
- 구성: 제목과 기준일 / 한 줄 결론 / 숫자 3개(목표, 출시일, 예산) / 일정 표(바뀐 일정은 옛 날짜에 취소선) / 결정 5개 이내 / 위험과 열린 질문 / 이번 주 할 일(담당자, 마감)
- 디자인: 흰 바탕에 검은 글자, 강조색 하나, 둥근 카드와 그림자·그라데이션·이모지 금지. 폭 390px 휴대폰에서 가로 스크롤이 없어야 한다.
- 각 항목 끝에 작은 글씨로 출처 파일 이름을 단다.
- 위키에 없는 숫자는 넣지 않는다.
