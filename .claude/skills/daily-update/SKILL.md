---
name: daily-update
description: Claude Code 공식 변경 기록과 문서를 확인해 학습 사이트(sites/claude-code-guide)의 새 소식과 관련 장을 갱신하고 PR로 올린다. "매일 업데이트", "새 소식 업데이트", "daily-update" 요청이나 예약 작업에서 사용.
---

# Claude Code 학습 사이트 매일 업데이트

목표: 공식 출처에서 **학습에 의미 있는 새 내용**만 골라 사이트에 반영하고, main에 바로 합치지 않고 PR로 올린다. 새 내용이 없으면 아무것도 바꾸지 않는다.

## 0. 상태 읽기
- `sites/claude-code-guide/updates.json`을 읽는다: `last_changelog_version`(마지막으로 반영한 버전), `watched_docs`(지켜보는 문서와 마지막 sha256), `last_checked`.
- 오늘 날짜(로컬 시간)를 확인한다. 같은 날 이미 실행했으면(`last_checked`가 오늘이고 열린 `update/오늘` PR이 있으면) 멈춘다.

## 0-1. 자동 수집분 정리
- GitHub Actions(`.github/workflows/daily-update.yml`)가 매일 원문을 그대로 넣어 `update/날짜` PR을 연다. 이때 `updates.json`에 `pending_translation`(번역 전 버전)과 `pending_doc_review`(내용이 바뀐 문서)가 쌓인다.
- `pending_translation`의 버전은 `index.html`에서 `data-pending="1"`인 `.news-item`이다. 아래 1번 기준으로 항목을 고르고 한국어로 다시 쓴 뒤 `data-pending`과 "자동 수집(원문, 번역 전)" 문구를 지운다.
- `pending_doc_review`의 문서는 아래 2번처럼 관련 장과 대조한다. 끝나면 두 목록을 비운다.
- 열린 `update/` PR이 있으면 새 브랜치를 만들지 말고 그 브랜치에 이어서 커밋한다.

## 1. 변경 기록 확인
- `https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md`를 받는다. `## <버전>` 제목 단위로 나뉜다.
- `last_changelog_version`보다 새 버전만 고른다. "Bug fixes and reliability improvements"뿐인 버전은 건너뛴다.
- 버전마다 학습자에게 의미 있는 항목만 3–7개 고른다. 우선순위:
  1. 새 기능·명령·플래그·설정 (Added)
  2. 동작이 바뀐 것 (Changed), 특히 권한·auto mode·클라우드·스킬·훅·MCP·예약 작업
  3. 사이트 내용과 직접 관련된 버그 수정
  - 빼는 것: 특정 터미널·OS 렌더링 수정, Bedrock/Vertex/Foundry·gateway·self-hosted runner 전용 항목, 관리자 전용 managed setting(사이트 주제와 직접 관련 있으면 예외)

## 2. 문서 변경 확인
- `watched_docs`의 URL마다 `.md` 버전(URL 끝에 `.md`)을 `curl -sfL`로 받아 sha256을 계산하고 (프록시 환경에서는 Python urllib이 403을 받을 수 있음) 저장된 값과 비교한다.
- 바뀐 문서는 내용을 읽고, 그 문서를 출처로 쓰는 장(`chapter` 필드)과 대조한다. 사이트와 다른 사실(메뉴 이름, 플래그, 한도, 동작)이 있을 때만 그 장을 고친다. 문체만 바뀐 것은 무시한다.
- 새 해시를 `updates.json`에 저장한다.

## 3. 사이트 반영
- **새 소식**: `index.html`의 `<div id="news-list">` 맨 위에 버전마다 `.news-item` 하나를 추가한다. 형식은 기존 항목을 그대로 따른다:
  `<div class="meta">v버전 · 확인 YYYY-MM-DD · <a href="https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md">CHANGELOG</a></div>` + `<ul><li>…</li></ul>`.
  항목마다 한국어 한 줄, 기능 이름·명령은 영어 그대로 `<code>`로, 관련 장 번호를 괄호로 붙인다. 원문에 없는 해석은 쓰지 않는다.
- **장 확장**: 새 기능이 5–13장이나 LAB 장 주제에 맞고 실제로 써 볼 만하면, 그 장에 짧은 단락이나 표 행을 추가하고 끝에 출처 링크와 확인 날짜를 단다. 써 볼 만한 기능이면 실습 항목을 추가해도 된다. 새 ID는 그 섹션의 다음 번호(`<섹션id>-<n>`)이고, `progress.json`에도 `done: false`로 추가한다. 기존 ID는 바꾸지 않는다.
- 새 소식 항목이 30개를 넘으면 가장 오래된 것부터 지운다.
- 회사·고객 이름, 사내 도구 이름은 쓰지 않는다(루트 `CLAUDE.md` 금지 규칙).

## 4. 검증
- `node sites/claude-code-guide/serve.mjs 8790`으로 띄우고 Playwright 등으로 확인한다: 콘솔 오류 0, 목차 항목 수, 체크박스 수가 `progress.json` 항목 수와 같음.
- 띄울 수 없는 환경이면 최소한 HTML 태그 짝(`<section>`·`<div>` 개수)과 `data-id` 중복이 없는지 확인한다.

## 5. 커밋과 PR
- 바뀐 것이 없으면 커밋하지 않고 "변경 없음 (확인한 최신 버전: vX)"만 보고한다. `updates.json`의 `last_checked`도 바꾸지 않는다.
- 바뀐 것이 있으면 `update/YYYY-MM-DD` 브랜치를 만들고 `updates.json`(`last_changelog_version`, `last_checked`, 해시)과 함께 커밋한다. 메시지 예: `Daily update: v2.1.354–2.1.356 news, ch9 MCP note`.
- push한 뒤 PR을 연다. `gh`가 있으면 `gh pr create --base main --title "Daily update YYYY-MM-DD" --body "<반영한 버전·문서·장 목록>"`, 없으면 `https://github.com/baby-crows/ai-study-notes/compare/main...update/YYYY-MM-DD` 링크를 보고한다.
- **main에 직접 push하거나 PR을 합치지 않는다.** 사용자가 훑어보고 합친다.

## 6. 보고
- 반영한 버전, 고친 장, 새 실습 항목, PR 링크를 3–6줄로 보고한다.
