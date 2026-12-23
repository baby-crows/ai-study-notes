# work-memory

일한 기록(녹음 전사, 메신저, 메일)을 위키로 쌓고, 그 위키에서 답변·메일 초안·HTML 브리프·PPT를 뽑는 연습 프로젝트.
데이터는 전부 가상의 "바다커피 앱 리뉴얼"이다. **실제 업무 자료는 이 공개 저장소에 넣지 않는다.**

따라 하기: https://baby-crows.github.io/ai-study-notes/sites/claude-code-guide/#project

- `inbox/` 원본 · `later/` 7단계에서 넣을 새 기록 · `staging/` 추출 결과 · `wiki/` 지식 · `out/` 산출물
- `expected/` 2026-12-21에 실제로 돌려서 나온 결과(비교용)
- `scripts/reset.sh` 처음 상태로 되돌리기

## 덱 만들기 (연습용 샘플)

이 프로젝트의 `/deck`, `/deck-add`는 "기록 → 위키 → 산출물" 흐름을 연습하기 위한 **샘플**이다. 실제로 쓰는 장표 라이브러리는 이 저장소에 없고, 여기와 연결되어 있지도 않다.

- 받은 그대로 실행하면 `/deck`은 `scripts/make_deck.py`의 기본 디자인으로 만든다.
- 라이브러리 방식(실제 장표를 복제해 글자만 바꾸기)을 해 보려면 내 덱으로 `/deck-add <덱.pptx> <쪽번호>`를 실행한다. 패턴 정의는 `patterns/<id>.json` 한 곳에 생기고, 라이브러리는 `templates/library.pptx`에 생긴다.
- `patterns/`와 `templates/`는 둘 다 `.gitignore`에 있다. 회사 장표에서 뽑은 것은 공개 저장소에 올리지 않는다.
