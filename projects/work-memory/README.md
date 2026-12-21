# work-memory

일한 기록(녹음 전사, 메신저, 메일)을 위키로 쌓고, 그 위키에서 답변·메일 초안·HTML 브리프·PPT를 뽑는 연습 프로젝트.
데이터는 전부 가상의 "바다커피 앱 리뉴얼"이다. **실제 업무 자료는 이 공개 저장소에 넣지 않는다.**

따라 하기: https://baby-crows.github.io/ai-study-notes/sites/claude-code-guide/#project

- `inbox/` 원본 · `later/` 7단계에서 넣을 새 기록 · `staging/` 추출 결과 · `wiki/` 지식 · `out/` 산출물
- `expected/` 2026-12-21에 실제로 돌려서 나온 결과(비교용)
- `scripts/reset.sh` 처음 상태로 되돌리기

## 장표 라이브러리 (실제 장표를 복제해 글자만 바꾸기)

- `patterns/*.json`: 패턴 정의 18개. 어떤 모양의 말에 쓰는 틀인지, 칸마다 무엇을 몇 자까지 쓰는지가 적혀 있다. 원본 덱의 내용은 들어 있지 않다.
- `templates/library.pptx`: 패턴의 실제 장표. **저장소에 없다.** 회사 템플릿은 회사 자산이라 공개 저장소에 올리지 않는다.
- 다시 만들기: 원본 덱 파일을 가지고 `python3 scripts/decklib.py rebuild a=<덱A.pptx> b=<덱B.pptx>`. 어떤 덱이 a, b인지는 `patterns/_index.json`에 있다.
- 패턴 추가: `/deck-add <덱.pptx> <쪽번호>` → 정의가 `templates/patterns/`에 생기면 확인한 뒤 `patterns/`로 옮기고 `_index.json`의 order에 추가한다.
