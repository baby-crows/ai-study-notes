---
title: Claude Academy 튜토리얼 요약 - 01. Core Features (일반 Claude 기능)
tags: [claude, claude-academy, tutorial]
source: https://academy.claude.com/products/claude/tutorials
date: 2026-12-20
---

# Claude Academy 튜토리얼 요약: Core Features

## 그룹 핵심 정리

- **Claude를 내 일에 맞추는 구조는 3단계**: Connectors(도구·데이터 접근)와 Instructions(상시 규칙)로 시작 → 반복 작업을 Skills로 정리 → Connectors와 Skills를 묶은 Plugins로 팀에 공유함.
- **도구 구분 기준**: 계속 쌓이는 맥락은 Projects, 어디서나 반복할 절차는 Skills, 모든 대화에 적용할 일반 선호는 Instructions(custom instructions), 한 번만 할 일은 그냥 prompt로 처리함.
- **결과물 형태는 여러 가지**: 일반 text, inline visuals, artifacts(Claude Docs/Slides/Design/Sheets/Whiteboards/Data/Motion/custom), 다운로드용 files, cards. 공유하고 같이 편집하려면 artifact, 외부 포맷이 필요하면 file로 받음.
- **model과 effort는 따로 조절**: 기본은 Opus로 시작하고, 결과가 부족하면 effort부터 올림. 그래도 부족할 때만 더 큰 model(Fable)로 바꿈. 사용량을 줄일 때도 model을 낮추기보다 effort를 먼저 낮추는 편이 낫다고 함. 기준은 token당 비용보다 task당 비용임.
- **좋은 prompt와 skill의 공통 요소**: context, task, format, material(첨부). Skills는 format, tone, 좋은 예시 1개를 주면 가장 잘 만들어짐.
- **Desktop app에서만 되는 것**: folder 접근, extensions, built-in browser, computer use, Record a skill, quick entry. 로컬 앱 connector(예: Blender)도 Desktop이 필요함.
- **플랜 차이가 큼**: 저장되는 artifact 입력값, artifact의 connector 연동, Claude Data, Research, Plugins, 폴더 접근 등은 유료 플랜 기능임. Claude Motion과 조직 전체 공유는 Team/Enterprise 전용임. 조직 플랜에서는 admin이 기능 on/off를 정함.
- **검증은 필수**: Claude가 그린 시각화, connector로 가져온 데이터, 웹 페이지의 hidden text 위험 등에 대해 원문은 "직접 확인하라"고 반복해서 강조함.

---

## Getting started with Claude

원문: https://academy.claude.com/tutorials/getting-started-with-claude
소요시간: 5 min

**한 줄 요약**
첫 prompt 작성법, Claude가 내놓는 결과물 형태, 첫 task 설정, 맥락을 기억시키는 기능을 한 번에 소개하는 입문 가이드.

**핵심 내용**
- 좋은 첫 prompt의 4요소는 **Context**(무슨 일인지), **Task**(원하는 결과), **Format**(길이·형태), **Material**(첨부 파일). 예시: 놓친 회의 transcript를 첨부하고 "결정 사항, 내 할 일, 내일 standup 전 follow-up을 짧은 bullet로" 요청함.
- 응답 형태 5가지
  - Plain text: 기본값
  - Inline visuals: 다이어그램·차트·인터랙티브 설명
  - Artifacts: Claude Design / Slides / Docs / Sheets / Whiteboards / Data / Motion / interactive artifacts
  - Files: Excel, PDF, PowerPoint 등
  - Cards: 날씨, 레시피(cooking mode), 지도, 이메일 초안 등
- `+` 메뉴 옵션
  - Connectors
  - Web search: Free/Pro/Max/Ultra는 기본 on, Team/Enterprise는 기본 off이고 admin이 켬
  - Research: 유료 플랜, 수 분 소요
  - Skills: 대부분의 유료 플랜에서 desktop app으로 작업을 녹화해 skill로 저장 가능
  - Add folder: desktop app, 유료 플랜
- 기억 기능 3가지
  - **Projects**: 한 작업의 파일과 지침을 계속 유지함
  - **Instructions for Claude**: Settings에서 설정, 모든 대화에 적용됨
  - **Memory**: 대화를 넘어 나에 대한 정보를 기억하고, 읽거나 수정할 수 있음
- Chat 외에 Claude가 있는 곳: Desktop app(quick entry), Claude Code(터미널·에디터), Claude Design, Claude Tag(Slack 채널이나 thread에서 Claude를 태그해 작업), Excel/Word/PowerPoint/Outlook/Chrome/mobile.
- Claude에게 Claude 사용법을 물어볼 수 있음. 예: "What does Research do, and when would I use it instead of web search?", "Ask me questions about what I'm trying to do, then write me a better prompt." 낯선 화면은 screenshot을 올려서 물어봄.

**실전 팁**
- 첫 prompt가 완벽할 필요는 없음. 결과가 다르면 그렇게 말하면 Claude가 조정함.
- 문서만 근거로 답해야 하면 web search를 끄거나 prompt에 "검색하지 말라"고 적음.
- 같은 파일을 계속 올리거나 같은 규칙을 반복 설명하고 있다면 Project를 만들 때임.

---

## Choosing a Claude model for work

원문: https://academy.claude.com/tutorials/choosing-a-claude-model-for-work
소요시간: 7 min

**한 줄 요약**
4개 model(Fable, Opus, Sonnet, Haiku)의 용도를 설명하고, Opus로 시작해 effort와 model을 하나씩 조정하는 방법을 안내함.

**핵심 내용**
- 4개 model
  - **Fable**: 사용량이 가장 큼. 가장 어렵고 오래 걸리는 대형 작업용이며, 플랜에 따라 usage credits로 동작함
  - **Opus**: "Start here". 복잡한 코딩과 지식 작업의 daily driver
  - **Sonnet**: 일반 문서·슬라이드·스프레드시트 작업에 효율적
  - **Haiku**: 대량·저비용 작업(요약, 분류 등)용. 주로 제품 개발자 대상이며 기본 model로는 비추천
- 플랜별 사용 가능 model: Free는 Haiku와 Sonnet, 유료 플랜은 Opus 추가. Pro/Max/Ultra/Team의 기본 model은 Opus이고, 조직 admin이 메뉴에 보이는 model을 제한할 수 있음.
- 조정 원칙: 먼저 prompt와 파일이 충분했는지 확인함. 그다음 **한 번에 한 설정만**, **effort부터** 바꿈.
  - 지시를 빠뜨리거나 작업이 중간에 끝나면 effort를 올림. 그래도 부족하면 더 큰 model로 바꿈.
  - 답이 장황하거나 요청 범위를 넘으면 effort를 낮춤. 품질이 유지되고 속도가 더 필요하면 더 작은 model을 시도함.
- 비용: model은 token당 단가를 정하고, effort는 사용하는 token 수에 영향을 줌. 중요한 건 **task당 비용**임. 길거나 모호한 작업은 더 강한 model이 적은 turn으로 끝내서 오히려 저렴할 수 있음(예시: 6 turn vs 2 turn).
- 판단 축: AI 없이 걸리는 시간, 정답이 얼마나 명확한지. 길고 판단이 많이 필요한 작업일수록 강한 model이 유리함.
- 직접 테스트하는 방법: 짧은 작업 1개와 긴 작업 1개를 골라 Opus와 Sonnet에 같은 prompt, 새 chat, 기본 effort로 실행하고, 쓸 만한 결과가 나올 때까지 필요한 turn 수를 비교함.

**실전 팁**
- 테스트용 prompt 예시: "Summarize the attached report in five bullet points, then flag the one claim in it you'd most want a second source for."
- 새 model이 나오면 기존 작업을 더 낮은 effort로 돌려 보고, 예전에 한계에 부딪힌 더 어려운 작업도 다시 시도해 봄.

---

## How to select the right effort setting in Claude

원문: https://academy.claude.com/tutorials/how-to-select-the-right-effort-setting-for-claude-cowork-and-chat
소요시간: 6 min

**한 줄 요약**
effort는 Claude가 답하기 전에 얼마나 꼼꼼히 작업할지 정하는 설정이고, frontier model의 effort를 낮추는 편이 더 싼 model로 바꾸는 것보다 대체로 낫다는 내용.

**핵심 내용**
- effort를 올리면 더 오래 생각하고, tool call을 더 많이 하고, 자기 결과를 더 검증함. 낮추면 빠르고 직접적으로 답함. Claude는 여전히 문제 크기에 맞춰 작업하고, effort는 그 기준선만 위아래로 옮김.
- 단계: **Low / Medium / High / Extra / Max**. composer의 model menu에서 Effort를 선택하며, 다음 응답부터 적용됨. 사용 가능한 단계는 model마다 다름.
- 두 가지 레버: model을 바꾸면 성능과 비용이 함께 바뀜. effort를 바꾸면 model의 판단력·추론력은 유지되고 비용만 바뀜. frontier model의 medium/low가 구형 model의 high/max보다 나은 경우가 많음.
- cost per task 예시: 고객 이탈 분석에서 작은 model은 분기 중간의 가격 변경을 놓쳐 추가 질문이 필요했고, frontier model은 medium effort로 한 번에 반영함.
- 작업 형태별 권장 effort
  - 명확하고 구체적인 작업(transcript를 bullet 3개로 정리): Lower
  - 범위가 정해진 패턴 찾기(리뷰 6개의 테마 추출): Default
  - 열린 탐색형 작업(고객 유형별 이탈 원인, 5개 팀 런칭 계획): Higher
  - 고위험·검증이 어려운 작업(출시 전 코드 리뷰, 공개용 분석, 법률 판단): Higher
- 신호 읽기
  - 너무 낮음: 지시 누락, 조기 종료
  - 너무 높음: 장황함, 범위 확장, 맞는 답을 내놓고도 과하게 검증하다 스스로 번복함
  - 적정: 한두 turn에 끝나고 응답 시간이 작업 크기에 비례함

**실전 팁**
- 자주 하는 작업을 기본 effort로 한 번, 한 단계 낮춰서 한 번 실행하고, 걸린 시간·완성도·수정량을 세 가지 작업 유형에 걸쳐 비교함.
- 한도에 걸릴 것 같으면 model을 내리기 전에 effort부터 낮춤.

---

## Build and share tools in Claude with custom artifacts

원문: https://academy.claude.com/tutorials/build-custom-artifacts-with-claude
소요시간: 9 min

**한 줄 요약**
tracker, quiz, planner처럼 정해진 종류에 맞지 않는 인터랙티브 페이지(custom artifact)를 만들고, 입력값 저장·connector 연동·Claude 내장·공유까지 하는 방법.

**핵심 내용**
- artifact 종류
  - Claude Docs
  - Claude Slides
  - Claude Design
  - Claude Sheets
  - Claude Whiteboards
  - Claude Data(유료 플랜)
  - Claude Motion(Team/Enterprise)
  - **Custom artifact**: 요청에 맞춰 처음부터 만드는 인터랙티브 페이지
- 만드는 순서
  1. 목적과 문제를 설명함. 예: "launch tasks가 스프레드시트 3개에 흩어져 있어서 한곳에서 보고 싶다"
  2. Claude가 질문하게 둠. 묻지 않으면 질문해 달라고 요청함
  3. "Build this as an artifact."라고 요청함
- 만든 artifact는 sidebar의 Artifacts 페이지에 저장되고 web, desktop, mobile에서 다시 열 수 있음.
- 수정 방법: 전체 변경은 대화에서 요청함. 부분 변경은 Comment로 위치를 찍고 Send to Claude를 체크함. 큰 변경 전에는 title menu에서 Duplicate로 복사본을 만듦.
- **입력값 저장**(유료): "Save the checkmarks..."처럼 무엇을 저장할지 말하면, 다음에 열거나 Claude가 artifact를 수정해도 입력값이 유지됨. artifact마다 storage limit이 있음.
- **Connector 연동**(유료): Google Calendar, Asana, Slack 등을 읽고 쓸 수 있음. 공유된 artifact에서도 각자 자기 connection을 씀. 단, Claude가 artifact에 복사해 넣은 데이터는 열람자 모두가 볼 수 있으니 공유 전에 확인해야 함.
- **Claude 내장**: 예를 들어 "Write Friday update" 버튼처럼 artifact 안에서 Claude를 쓰게 할 수 있음. 사용량은 각 사용자의 플랜에서 차감됨. 파일 다운로드와 업로드(조직 내 편집자: 이미지, PDF, CSV)도 가능함.
- 공유: Share에서 이메일로 추가하거나 조직 전체에 공유함(Team/Enterprise). 조직 전체 공유 시 Explore(beta)에 노출될 수 있으므로 원하지 않으면 Show on Explore를 끔. 추가된 사람은 처음에 comment 권한만 가짐. 공유받은 사람은 대화 내용은 볼 수 없음.
- 외부로 가져가기: Export에서 HTML로 내보내면 저장·Claude·connector 기능은 동작하지 않음. 완전한 소프트웨어가 필요하면 코드를 받아 Claude Code로 만듦.

**실전 팁**
- 입력값이 저장된 뒤에는 대화에서 "Summarize what the team added this week.", "Load these forty rows into the tracker.", "Clear last month's entries."처럼 데이터 자체를 다룰 수 있음.
- 같은 종류의 artifact를 매번 만든다면 skill로 정리함.
- 2026-09-16 이전에 chat에서 만든 artifact와 게시된 링크도 계속 동작함.

---

## Collaborate on artifacts in Claude

원문: https://academy.claude.com/tutorials/collaborate-on-artifacts-in-claude
소요시간: 3 min (영상)

**한 줄 요약**
chat에서 문서와 tracker를 만들고 팀원과 권한별로 공유해 실시간으로 함께 편집하는 흐름을 보여 주는 짧은 영상.

**핵심 내용**
- 예시 prompt: "Here are my notes for next week. Add them to a doc my team can edit. Include what's due, who owns what, and flag anything that carried over from last week." Slack, Google Drive connector를 붙이면 빠진 정보를 채움.
- 같은 대화에서 다른 artifact도 만들 수 있음. 예: "Build a tracker from this doc with checkboxes for each priority", "Make sure the check marks update and save..."
- 권한: viewer, commenter(기본값), **contributor**(tracker 구조는 못 바꾸고 정보 입력과 체크만 가능), editor. 다른 사람이 접속 중인지와 댓글·변경 사항이 실시간으로 보임.
- 댓글을 남기면 Claude에게 반영을 요청할 수 있음. 내용과 스타일 모두 수정 가능함.
- Artifacts 탭에서 template로 시작하거나 공유받은 artifact를 모아 볼 수 있음. "What did the team get done this week?"라고 물으면 요약해 줌.
- 만들 수 있는 것과 공유 범위는 플랜에 따라 다름.

---

## Collaborate with your team in Claude artifacts

원문: https://academy.claude.com/tutorials/collaborate-with-your-team-in-claude-artifacts
소요시간: 8 min

**한 줄 요약**
doc, deck, design, sheet, whiteboard, dashboard, animation artifact를 만들고, 편집하고, 공유하고, export하는 방법과 플랜별 차이를 정리한 종합 가이드.

**핵심 내용**
- artifact는 대화 옆 패널에 열리고 자체 페이지와 링크가 있음. 단순 다운로드 파일이나 PowerPoint, Google Docs export와는 다름. 종류가 틀리면 "make this a Claude Slides deck" 또는 "give me this as a file for PowerPoint"처럼 바로잡음.
- 재료 출처: 대화 내용, 첨부 파일(회의록, 리포트, 화이트보드 사진), 연결된 도구. 계속 바뀌는 숫자는 doc이 아니라 dashboard나 custom artifact로 만들어야 최신 상태가 유지됨.
- 첫 버전을 잘 받는 법: 독자와 목적을 밝힘. 예시를 첨부함("Match the structure of this deck, not its colors"). 조직 design system을 씀. 하우스 스타일은 skill로 저장함.
- 편집 3단계
  - 작은 수정: 직접 타이핑. animation은 Tweaks 사용
  - 부분 수정: Comment + Send to Claude. doc에서는 @Claude 멘션
  - 전체 수정: 대화에서 요청. 예: "Cut this to five slides"
- 손으로 고친 부분이 있으면 rework를 요청할 때 무엇을 유지할지 말해야 함.
- 공유: Share 클릭 후 사람별 권한을 지정함. 초대받는 사람도 Claude 계정이 필요함. doc, deck, design, sheet, whiteboard는 동시 편집이 가능함. Team/Enterprise는 조직 전체 공유와 Explore(beta) 노출이 있음.
- Export 포맷: deck은 PowerPoint/Google Slides, doc은 Word/Google Docs, sheet는 Excel/CSV, whiteboard는 PNG, animation은 MP4.
- 플랜별 기능
  - 모든 플랜(Free 포함): Docs, Slides, Design, Sheets, Whiteboards 생성
  - 유료: whiteboard 공유, Claude Data, 입력값 저장, artifact의 도구 연동
  - Team/Enterprise: Claude Motion. 조직 owner가 사용 가능한 종류와 외부 공유 여부를 정함
- Artifacts 페이지에서 web, desktop, mobile, Claude Code에서 만든 것을 모두 볼 수 있음. mobile에서도 doc, deck, design 편집이 가능함.

**실전 팁**
- 하나를 만든 뒤 "Turn this Claude Doc into a six-slide deck."처럼 그 결과를 바탕으로 다음 artifact를 만듦.
- 반복되는 산출물은 skill로 만듦. 예: "Make a skill for my Monday status deck. Pull last week's updates from [the tool], make a five-slide Claude Slides deck for the team leads, and check each number against its source before you finish."

---

## Connect your tools to unlock a smarter, more capable AI companion

원문: https://academy.claude.com/tutorials/connect-your-tools-to-unlock-a-smarter-more-capable-ai-companion
소요시간: 6 min

**한 줄 요약**
Connectors(MCP 기반)로 Claude가 실제 업무 데이터에 접근하고 도구 안에서 직접 작업하게 만드는 방법과 활용 사례.

**핵심 내용**
- Connectors directory에는 first-party와 MCP(Model Context Protocol) 연동이 있음. custom MCP server도 연결할 수 있음(remote MCP).
- 두 가지 분류
  - **Web**: Google Drive, Gmail, Asana, Notion, Canva 등 원격 서비스
  - **Desktop extensions**(app 전용): 로컬 노트, 메시지, 코드 파일
- 설정 3단계: source 선택 후 connect(MCP 설정은 자동 처리됨) → 인증(web만 해당) → 테스트("○○ 도구에 접근 가능해?"라고 물어봄).
- 사례
  - Linear + Notion: 스프린트 티켓으로 release notes 작성
  - Apple Notes + Asana: 회의 메모를 담당자와 마감일이 있는 Asana task로 변환
  - Docs + Canva: 블로그 글로 Canva 디자인 제작
- 할 수 있는 일: 실제 프로젝트 데이터 조회, 흩어진 정보 연결, 도구 안에서 작업 실행(예: Asana task 생성).

**실전 팁**
- 도구를 구체적으로 지정함. 예: "Using Google Drive, search for the Q3 budget spreadsheet in the Finance folder."
- 한 번에 다 시키지 말고 단계별로 진행함: 캘린더 확인 → 관련 이메일 검색 → 답장 초안.
- 여러 도구와 맥락을 겹쳐 씀. 예: Drive의 브랜드 가이드를 먼저 공유하고 마케팅 카피를 요청함. 디렉터리는 claude.ai/directory.

---

## Getting started with connectors

원문: https://academy.claude.com/tutorials/getting-started-with-connectors
소요시간: 4 min (영상)

**한 줄 요약**
chat 화면에서 connector를 추가, 확인, 관리하는 기본 절차를 보여 주는 영상.

**핵심 내용**
- 위치: chat 창 왼쪽 아래 **Search and tools** 버튼 → 기존 connector 목록, Add connectors, Manage connectors.
- Add connectors 디렉터리 카테고리: productivity, communication, development, business, automation, desktop extensions. 설정은 MCP로 자동 처리됨.
- connection을 클릭하면 권한 목록이 보이고 하나씩 켜고 끌 수 있음.
- connector와 web search가 모두 켜져 있으면 Claude가 어느 쪽을 쓸지 판단함. prompt에 어느 쪽을 쓰라고 명시할 수도 있음.
- 예시 prompt: "Pull the completed tickets from this week's production sprint and create product release notes using our standard communications template." Claude가 Linear에서 티켓을 가져오고 파일에서 template을 찾아 작성함.

**실전 팁**
- 연결이 됐는지는 "이 도구에 접근 가능해?"라고 물어보는 게 가장 간단함.

---

## Create and edit files with Claude to eliminate hours of busy work

원문: https://academy.claude.com/tutorials/create-and-edit-files-with-claude-to-eliminate-hours-of-busy-work
소요시간: 10 min

**한 줄 요약**
Claude가 Excel, Word, PowerPoint, PDF 파일을 직접 만들고 수정해서 반복적인 문서 작업을 줄여 주는 기능.

**핵심 내용**
- 할 수 있는 일: 수식이 동작하는 Excel 모델, 리포트·메모, 데이터 분석과 시각화, PowerPoint 변환, PDF form 채우기. Download로 받거나 Drive가 연결되어 있으면 Drive에서 열 수 있음.
- **파일 포맷을 지정하지 않으면** 파일 대신 artifact로 만들 수 있음.
- 절약되는 시간: 여러 출처 데이터 통합, 포맷 변환(문서를 슬라이드로, PDF를 스프레드시트로), 반복 계산·수식, 같은 내용을 담은 여러 문서 동시 생성, 불일치 데이터 정리.
- 데모 사례
  1. 설문 CSV 하나로 PPT, PDF 리포트, Excel 워크북 3종 생성
  2. 여러 파일 형식에 걸친 맥락 인식 일괄 편집(법률 섹션의 "Acme Inc."는 유지, 직함은 예외, EUR을 USD로 환산하면서 과거 데이터는 보존)
  3. 웹에서 시장 데이터를 조사해 단기/장기 임대 비교 재무 모델 작성
  4. 회의 메모(txt)와 tracker(CSV)를 수식이 살아 있는 Excel로 통합
- 그 밖의 활용: 문서 redline과 comment, LaTeX 생성, gif 시각화, 여러 파일에 일괄 watermark, matplotlib 그래프.
- Team/Enterprise는 code execution과 file creation 보안을 위해 network access 설정 문서를 참고해야 함.

**실전 팁**
- 예시 prompt: "Plot monthly revenue for Q3 2024 using matplotlib. add a trend line and highlight the highest month."

---

## Customize Claude

원문: https://academy.claude.com/tutorials/customize-claude-cowork
소요시간: 7 min

**한 줄 요약**
Connectors, Instructions, Skills, Plugins를 3단계로 설정해서 모든 task가 내 시스템과 팀 프로세스 위에서 시작되게 하는 방법.

**핵심 내용**
- **Level 1: Context와 도구**
  - Connectors: Slack, Salesforce, Microsoft 365, Jira, 사내 도구 등. 한 번 인증하면 모든 대화에서 읽고 쓸 수 있음. enterprise에서는 admin이 사용 가능한 connector(Claude in Chrome 포함)와 read/write 권한을 정함. 대화별 on/off는 chat bar에서 함.
  - Instructions 3계층
    1. Instructions for Claude: Settings에서 설정. "Global instructions" 필드가 따로 있으면 Cowork task에는 그걸 씀
    2. Project instructions: 해당 Project에만 적용
    3. Organization instructions: Team/Enterprise의 owner가 설정
- 구분: 일반 규칙은 Instructions에, 반복되는 프로세스는 Skill에 둠. Skill은 관련 있을 때만 로드되고 공유할 수 있음.
- **Level 2: Skills**: `/skill-name`으로 호출하거나 자연어로 설명함. 작업을 한 번 해 본 뒤 "Package what we just did into a skill."이라고 요청하면 내장 skill-creator가 정리함.
- **Level 3: Plugins**는 Connectors와 Skills를 하나로 묶은 것. Anthropic 제공 예시
  - Sales: HubSpot, Close, Clay, ZoomInfo, Fireflies, Slack
  - Product: Jira/Confluence, Linear, Notion, Slack
  - Legal: Box, Egnyte, DocuSign 등
  - Operations: Jira, Asana, Notion
- 그 밖의 기능: **Scheduled tasks**(예: 평일 오전 9시에 skill 자동 실행), sidebar에 남는 artifacts(connector 데이터로 갱신).

**실전 팁**
- 일반적인 순서: connectors와 Instructions로 시작 → 같은 task를 몇 번 하면 skill로 작성 → 팀원이 물어보면 공유. 조직 전체 표준은 admin이 plugins로 배포함.

---

## How to build a plugin from scratch in Claude

원문: https://academy.claude.com/tutorials/how-to-build-a-plugin-from-scratch-in-cowork
소요시간: 15 min

**한 줄 요약**
기존 plugin으로 해결되지 않는 팀 고유의 workflow, 노하우, 도구 조합을 처음부터 plugin으로 만드는 방법.

**핵심 내용**
- 처음부터 만들어야 할 때: workflow가 기존 plugin과 맞지 않을 때, 팀 노하우를 표준화하고 싶을 때, 특정 도구 조합을 여러 개 엮어야 할 때.
- 구성 요소
  - **Skills**: 참고 문서 포함 가능. 입력을 받을 수 있음(예: `/close-package North America`). scheduled task로 실행하거나 서로 연결(chain)할 수 있음
  - **Connectors**: 없어도 동작하지만 있으면 중간에 데이터를 가져오고 결과를 기록할 수 있음
  - **Sub-agents**: 병렬 또는 순차로 실행되며 각자 별도 context window를 가짐
- 만드는 법: plugins 페이지에서 **Add > Create with Claude**를 선택하고 원하는 plugin을 설명함. 예: "Build a plugin for our procurement team... Ask me about our process so you can build it right." "I need a plugin for our customer success team." 한 문장만으로도 시작할 수 있고, 완료되면 file card에서 **Save plugin**을 누름.
- plugin 전후 비교 예: 긴 지시문 대신 `/monthly-close North America`, `/renewal-score Meridian Health`, `/due-diligence` 한 줄로 실행함. 신입이 돌려도 같은 품질이 나옴.
- 개선 방법: 결과물 예시를 보여 줌. skill은 좁게 쪼갬(description이 모호하면 로드되지 않으므로 "무엇을 하는지 / 언제 쓰는지 / 무엇을 다루는지" 구조로 씀). 여러 출처를 쓰거나 오래 걸리는 작업에는 sub-agents를 씀.
- 알아둘 점: plugin skill은 대화, task, Claude Code 어디서나 쓸 수 있음. 계정에 저장되므로 Claude Code에서도 따라옴. 공유는 `.plugin` 파일, GitHub hosting, admin 배포, (Team/Enterprise) Share로 함. **모든 유료 플랜**(Pro/Max/Ultra/Team/Enterprise)에서 사용 가능.

**실전 팁**
- 만족스러웠던 과거 산출물과 문서를 함께 주면 Claude가 plugin의 적절한 구성 요소에 매핑함.
- 만든 뒤에는 생성된 파일을 직접 훑어보며 빠진 부분을 일찍 찾음.

---

## How to customize plugins in Claude

원문: https://academy.claude.com/tutorials/how-to-customize-plugins-in-cowork
소요시간: 6 min

**한 줄 요약**
Anthropic이 제공하는 범용 plugin(Sales, Finance, Legal, Marketing 등)을 우리 팀의 도구, 기준, 참고 자료로 다시 써서 맞춤화하는 방법.

**핵심 내용**
- 시작: 플러그인 메뉴에서 **Edit with Claude**를 선택함. Claude가 Slack, email, Drive를 보고 팀이 쓰는 시스템을 추정한 뒤 질문으로 확인하고, skill을 재작성하고 connector를 추가해서 패키징함. 처음 쓰는 사람은 `/setup-claude`로 첫 plugin과 connector를 설정할 수 있음.
- Claude에게 줄 것 3가지
  - **Tools**: 예를 들어 `/variance-analysis`는 Snowflake, `/call-prep`은 Salesforce로 연결됨
  - **How your team works**: 용어, 완료 기준, escalation 기준
  - **Reference documents**: 지난 close package, 브랜드 가이드, redline, memo template
- 검토: plugin은 파일 폴더이고 skill은 plain text임. connector, script 등 코드가 실행되는 부분도 확인한 뒤 **Save plugin**을 누름.
- 계속 개선하기: "add this to the plugin so it's right next time"이라고 하면 skill이 갱신되고 다시 저장함. 남은 범용 부분은 "what placeholders are left in this plugin?"으로 확인함.
- 역할별 결과
  - Sales: `/call-prep`, `/forecast`
  - Finance: `/variance-analysis`, `/reconciliation`
  - Legal: `/review-contract`, `/triage-nda`
  - Marketing: `/campaign-plan`, `/draft-content`
- 공유 방법: `.plugin` 파일 전달(Add › Upload plugin), marketplace로 설정한 GitHub repo에 push(팀원이 update 확인 가능), admin을 통한 조직 배포(Enterprise는 그룹 단위 가능).
- 제한: 조직이 관리하는 plugin이나 팀원이 공유한 plugin은 편집할 수 없음. customize가 desktop app에서만 된다는 안내가 나오면 desktop app에서 진행함.

**실전 팁**
- 처음부터 완벽하게 만들 필요 없음. 실제 일에 돌려 보면서 고칠 점을 바로 plugin에 반영함.

---

## How to create a skill with Claude through conversation

원문: https://academy.claude.com/tutorials/how-to-create-a-skill-with-claude-through-conversation
소요시간: 6 min

**한 줄 요약**
코드를 몰라도 대화로 프로세스를 설명하면 Claude가 구조화된 Skill로 만들어 주는 방법.

**핵심 내용**
- 만드는 방법은 두 가지: 파일을 직접 작성하는 방법과 대화로 만드는 방법(이 튜토리얼).
- 4단계
  1. 새 chat에서 "I want to create a skill for quarterly business reviews"처럼 시작하고 template, 좋은 예시, 브랜드 가이드, 데이터 파일을 업로드함
  2. Claude의 질문에 답함. 유능하지만 사정을 모르는 사람이 따라 할 수 있을 정도로 자세히 답함
  3. Claude가 **skill-creator** skill을 로드해 `SKILL.md`, 자료, 필요한 코드를 패키징함
  4. 저장 후 테스트. Claude의 작업 단계에서 skill이 로드됐는지 확인하고, 이상하면 수정을 요청하고 다시 테스트함
- Skill 구성
  - **Instructions**(`SKILL.md`, 필수): 맨 위의 name과 description을 Claude가 먼저 읽고 로드할지 판단함
  - **Reference materials/assets**: 폰트, 로고, 정책 문서, 수식이 들어간 template, CSV/JSON, 미디어 파일
  - **Scripts**: 데이터 처리, 문서 일괄 처리, 외부 연동, 미디어 변환. Claude가 자동으로 작성함
- 예시 skill: CRM automation, 계약 검토, sprint planning, SEO content, 작곡, report automation, 다른 skill을 평가하는 skill reviewer.

**실전 팁**
- 무엇을 넣어야 할지 모르겠으면 Claude에게 어떤 걸 더 주면 좋을지 물어봄.

---

## Teach Claude your way of working using skills

원문: https://academy.claude.com/tutorials/teach-claude-your-way-of-working-using-skills
소요시간: 10 min

**한 줄 요약**
검증된 작업 방식을 Skill로 한 번 패키징해 두면, 관련 상황이 올 때마다 Claude가 자동으로 적용한다는 개념 설명과 실습.

**핵심 내용**
- Skill의 가치: 기준, 구조, 예시를 매번 다시 설명하지 않아도 됨. 상황이 맞으면 Claude가 알아서 로드함(작업 단계에서 확인 가능).
- 비교
  - **Projects**: 시간이 지나며 쌓이는 맥락용. 해당 Project 안에서만 유효함
  - **Skills**: 어디서나 동작하는 반복 절차용
  - **Custom instructions**: 모든 대화에 적용되는 일반 선호. 예: "ask clarifying questions before starting"
  - **Prompting**: 일회성 작업용
- Skill은 custom instructions보다 훨씬 자세한 내용을 담을 수 있고 관련 있을 때만 활성화됨. 여러 skill이 자동으로 조합되기도 함.
- Skill을 만들 때: 경험으로 다듬은 방식이 있을 때(주간 업데이트, 피드백 분석), 특정 자료가 품질을 좌우할 때(브랜드, 기술 문서, 계약), 매번 여러 조각을 조립해야 할 때(런칭, 시장 분석, 이사회 보고).
- 사용 조건: Free, Pro, Max, Ultra, Team, Enterprise 모두 사용 가능하지만 **Create and edit files(Code execution and file creation)** 설정이 켜져 있어야 함(sandbox에서 실행되기 때문). Team/Enterprise는 Owner가 Organization settings에서 "Plugins and skills"와 "Code execution and file creation"을 켜야 함.
- 실습의 3요소: **format 지정**, **tone 지정**, **좋은 예시 1개 붙여넣기**. 예: "Create a skill for my weekly team update. The format: three sections, wins, blockers, and priorities, each with at most three bullets. The tone: direct and factual... Here's an example...: [paste]"
- 검증: 새 대화에서 평소처럼 요청하고 작업 단계에 skill 로드가 있는지 확인함. 결과를 원래 예시와 비교해서 아직 손으로 고치는 부분은 skill에 반영함.

**실전 팁**
- 같은 작업에서 format, tone, 예시를 두 번째 설명하고 있다면 skill로 만들 때임.
- skill이 로드되지 않으면 name이나 description을 고치거나 skill 이름을 직접 언급함.

---

## Intro to Projects

원문: https://academy.claude.com/tutorials/intro-to-projects
소요시간: 7 min (영상)

**한 줄 요약**
Projects는 자체 chat history, knowledge base, instructions를 가진 독립 작업 공간이고, 팀과 공유해서 협업할 수 있음.

**핵심 내용**
- **Project knowledge**: 업로드한 문서가 project 안 모든 chat에서 자동으로 참조됨. 형식은 PDF, 문서, CSV, 텍스트이고 Google Drive도 연결 가능함. 용량이 context window 한도에 가까워지면 자동으로 **RAG mode**로 확장됨.
- **Project instructions**: tone, 전문성 수준, 응답 스타일, 원하는 결과를 적음. user preferences, style과 함께 적용됨. Save Instructions를 누르면 모든 chat에 반영됨.
- 만들기: New Project → 이름과 설명 입력(예: 꽃집 case study 블로그용 브랜드 가이드라인) → Create Project. 별표, 편집, 보관, 삭제가 가능하고 visibility를 private 또는 public으로 정함.
- 주의: **chat끼리는 맥락이 공유되지 않음**. 공유하려면 knowledge base에 추가해야 함. 반대로 대화 중에 올린 파일은 knowledge base와 분리되어 knowledge base를 어지럽히지 않음.
- 권한(Claude for Work): **Can view**(보기와 chat), **Can edit**(instructions, knowledge, 멤버 관리), **Creator**(전체 권한과 공개 범위 결정). Shared with Me 탭과 이메일 알림이 있음.
- 활용 예: 제품 출시(친환경 물병), 교육 과정 설계, 개인 재무, 집 리모델링.

**실전 팁**
- 브랜드 팀이 voice와 tone 가이드를 담은 project를 공유하면 회사 누구나 마케터처럼 글을 쓸 수 있음.

---

## Navigating the Claude desktop app

원문: https://academy.claude.com/tutorials/navigating-the-claude-desktop-app
소요시간: 6 min

**한 줄 요약**
desktop app에서만 되는 기능(quick entry, folder 접근, extensions, built-in browser, computer use, Record a skill, 자리를 비운 동안 작업 계속)을 정리한 가이드.

**핵심 내용**
- **Quick entry**: Mac은 Option 두 번, Windows/Linux(beta)는 Settings에서 정한 shortcut. Mac에서는 Caps Lock으로 음성 입력도 가능하고, menu bar나 system tray 아이콘으로도 열 수 있음. Mac에서는 창 screenshot이나 영역 캡처를 보낼 수 있음.
- **Folders**: message box에서 폴더를 추가하고 편집 권한을 주면 Claude가 직접 읽고 저장함. 예: PDF 청구서들을 하나의 spreadsheet로 정리, Downloads 폴더 정리. schedule로 반복 실행할 수 있음.
- **Apps/Extensions**: Mac의 Apple Notes, Messages 등. 예: "Text Sam that I'm running ten minutes late."
- **Built-in browser**: 앱 안의 별도 browser로 탭과 history가 분리되어 있음. 사이트별로 allow once / always / deny를 고름. Auto mode에서는 대부분 묻지 않음. 내 Chrome에서 작업하려면 Claude in Chrome extension을 씀. hidden text를 이용한 prompt injection 위험이 있으므로 은행, 의료 같은 민감한 작업은 직접 함.
- **Computer use**: connector가 없는 설치형 소프트웨어(회계, 디자인, 사내 앱)용. Claude는 connector → built-in browser → computer use 순으로 시도함. 앱을 쓰기 전에 승인을 구하고, 승인한 앱을 통해 연결 폴더 밖의 파일을 묻지 않고 삭제할 수도 있음. 작업 전에 민감한 화면은 닫아야 함.
- **Record a skill**: `+` 메뉴 → 설명하면서 작업을 한 번 수행 → Done → 제안된 skill을 검토하고 저장. 녹화 중에는 비밀번호나 민감한 정보를 보이지 않게 함.
- 플랜과 OS 조건
  - Folders: 모든 유료 플랜
  - Built-in browser: Pro/Max/Ultra/Team/Enterprise(Team/Enterprise는 admin이 결정)
  - Computer use: Mac/Windows. Team/Enterprise에서는 beta
  - Record a skill: Pro/Max/Ultra/Team, Mac 전용
- **자리 비운 동안 작업**: 창을 닫아도 작업이 계속되고 web이나 mobile에서 확인할 수 있음. 로컬 자원을 쓰는 task라면 컴퓨터를 켜 두고 Settings의 Keep computer awake를 켬(노트북 lid를 닫으면 잠자기 모드로 들어감).

**실전 팁**
- 조합 예시: "Compare the invoices in my Vendors folder against the bills in Gmail, then check each vendor's website for current pricing."

---

## How to choose between Claude's Voice Mode and Dictation

원문: https://academy.claude.com/tutorials/how-to-choose-between-voice-mode-and-dictation
소요시간: 6 min

**한 줄 요약**
Dictation은 목소리로 타이핑하는 기능이고, Voice mode는 생각을 정리하기 위한 음성 대화임. 원하는 결과물이 text인지 대화인지로 고름.

**핵심 내용**
- **Dictation**: message box의 mic를 눌러 말하면 text로 입력되고 응답도 text로 옴. conversations, tasks, Code 등 모든 환경에서 쓸 수 있음. 전송 전에 편집할 수 있고 hold-to-talk도 지원함.
- **Voice mode**: 별도 버튼이 있는 양방향 음성 대화. 중간에 끼어들 수 있음. Code에서는 쓸 수 없고, Chat과 Cowork가 분리된 화면이면 Cowork에서도 쓸 수 없음.
- Voice mode가 맞는 상황: 결정 고민(이직, 사업 계획), 회의 직후 기억 정리, 면접·협상 role-play, 언어 연습, 긴 문서를 질문하며 읽기, 캘린더와 CRM 기반 고객 미팅 브리핑.
- Voice mode 신기능: 더 강한 model로 동작함(플랜과 조직 설정에 따름). 대화 중 model을 바꿀 수 있음. 대화 중 connected apps(email, calendar, docs, Slack)를 조회함. 다국어 지원(beta). Memory와 과거 대화 활용.
- 설정: listening mode(hands-free 또는 iOS/Android의 push-to-talk), 언어(**자동 감지되지 않으므로 직접 선택**), 목소리, model.
- 이용 범위: Voice mode는 모든 플랜, mobile 우선이고 web과 desktop에서도 됨. mic mute 가능. Dictation은 web, mobile, desktop에서 되고 다국어를 지원함.

**실전 팁**
- 함께 쓰기: 산책하며 voice mode로 생각을 정리하고 → 계획 요약을 요청하고 → 책상에서 같은 chat을 열어 dictation으로 follow-up함.
- 고르는 기준: 다시 읽고 재사용할 text가 필요하면 dictation, 대화가 필요하면 voice mode.

---

## Using Research

원문: https://academy.claude.com/tutorials/using-research
소요시간: 3 min (영상)

**한 줄 요약**
Research는 여러 검색을 스스로 이어 가며 출처가 달린 종합 리포트를 만드는 기능이고, 유료 플랜(Pro/Max/Ultra/Team/Enterprise) 전용임.

**핵심 내용**
- 예시: 팀 offsite 장소 비교. 리포트 섹션 구성, 선호하는 출처 유형, 회의·식사·활동 요건을 prompt에 명시함.
- 소요 시간은 **5~45분**이고 대부분 5~15분임. 그래서 prompt를 자세히 쓰는 게 좋음. 부족하면 Claude가 시작 전에 follow-up 질문을 함.
- 켜는 법: chat 창 왼쪽 아래 버튼. background에서 실행되므로 그동안 다른 일을 할 수 있음.
- 동작 방식: 서로 이어지는 여러 검색을 자율적으로 수행하고 여러 각도를 동시에 조사함. 확인하기 쉬운 **citations**를 붙임.
- 적합한 용도: 시장 분석, 기술 문서 종합, 제품 로드맵처럼 몇 시간씩 자료를 모으고 연결해야 하는 작업.
- Research를 쓰면 **extended thinking이 자동으로 켜짐**. 타이머가 있는 thinking indicator와 펼쳐 볼 수 있는 thinking section에서 사고 과정을 확인할 수 있음.

---

## Visuals that appear as you study with Claude

원문: https://academy.claude.com/tutorials/imagine-with-claude-student-guide
소요시간: 10 min

**한 줄 요약**
학생용 가이드. 시각화가 더 나은 설명일 때 Claude가 답변 안에 인터랙티브 다이어그램, 차트, 퀴즈를 직접 그려 줌.

**핵심 내용**
- 특징: 별도 패널이 아니라 **답변 흐름 안에** 나타남(artifacts의 가벼운 버전). slider, 드래그, 버튼, 소리 등 인터랙티브 요소가 들어감. 대화 맥락, 업로드 파일, 사용자 정보를 바탕으로 만들어짐. 이미지 생성이 아니라 diagram, chart, tool임.
- 이용 범위: **web과 desktop, 모든 플랜(beta 기간)**. mobile은 아직 지원하지 않음.
- 트리거: Claude가 알아서 판단함. "draw this", "show me", "can I see that", "visualize this"로 직접 요청할 수도 있음.
- 예시
  - 터키어 교착어 형태소를 단계별로 쌓는 다이어그램
  - 빛과 물감의 색 혼합 RGB slider 시뮬레이션
  - 감가상각 add-back을 보여 주는 손익계산서↔현금흐름표 연결
  - 양화사 scope 모호성
  - 거리-시간 그래프 타이머 퀴즈
- 활용 4가지: 메커니즘을 단계별로 보기, 그려지지 않는 텍스트를 그림으로 보기, 개념을 인터랙티브하게 적용해 보기(퀴즈, 시뮬레이션), 내 데이터·노트·초안 분석.
- 시각화 다루기: "make it interactive"로 정적인 그림을 인터랙티브하게 바꿈. 하단 버튼으로 follow-up 시각화를 추가함(이전 것은 유지됨). 수정 요청. 저장은 Copy as image, Download as SVG/HTML. 나중에 다시 열거나 공유하려면 artifact로 변환을 요청함.

**실전 팁**
- Claude가 그린 시각화는 검증된 출처가 아니므로 비판적으로 보고 실제 자료와 대조함. 오류를 찾아내는 것 자체가 이해했다는 증거라고 원문은 설명함.
- 레이아웃이 깨지면(요소 겹침, 라벨 잘림) 포맷 수정을 요청함.

---

## Using the Blender Connector in Claude

원문: https://academy.claude.com/tutorials/using-the-blender-connector-in-claude
소요시간: 10 min

**한 줄 요약**
Blender 개발진이 만든 connector(Claude for Creative Work의 일부)로, Claude가 Python API를 통해 열려 있는 Blender scene을 읽고 수정함.

**핵심 내용**
- 할 수 있는 일: 복잡한 node·modifier 구성 설명, 여러 object에 일괄 변경, 미사용 데이터 정리, Blender UI에 새 도구를 추가하는 Python 작성.
- 필요 조건: **Claude Desktop**(Free 포함 모든 플랜), **Blender 4.2 이상**.
- 설정
  1. Claude Desktop에서 Blender connector 추가
  2. Blender MCP Server 페이지의 설치 링크를 Blender 창으로 드래그(첫 번째는 lab extension repository 추가, 두 번째는 add-on 설치)
  3. Blender에서 Edit > Preferences > Add-ons > BlenderMCP 탭 > 'start MCP server'. 작업할 때마다 연결을 시작해야 함
- open MCP 기반이라 Claude Code 등 다른 MCP client에서도 동작함.
- 예시 prompt: data block 이름 정리(오해를 부르는 이름 flag), Geometry Nodes 흐름을 설명하고 frame label로 파일에 저장, "Glass_Tinted" material 의존성 조회와 삭제 시 영향, polygon 수 대비 카메라 화면 크기로 무거운 mesh 찾기.
- FAQ: 브라우저의 claude.ai에서는 쓸 수 없음(같은 기기에 Blender가 실행 중이어야 함). 변경은 세션에 적용되고 Blender에서 저장할 때 디스크에 기록됨. Python을 몰라도 되고 코드를 미리 보여 달라고 할 수 있음.
