---
tags: [claude, claude-academy, tutorial]
source: https://academy.claude.com/products/claude/tutorials
date: 2026-12-20
---

# Claude Academy 튜토리얼 요약 02: 관리자 도입 + 직무별 가이드

## 그룹 핵심 정리

- **도입은 기술 작업보다 조직 설계 문제임**: SSO/SCIM 같은 기술 설정은 시작점일 뿐이고, 성패는 champion 네트워크, 경영진 sponsorship, 큐레이션된 첫 경험, 처음부터 정해둔 governance에서 갈림. "Launch ≠ enablement"라는 점을 여러 문서가 반복함.
- **단계적 rollout이 기본 패턴임**: pilot(50–100명, 또는 1개 role) → 2–4주 동안 사용량·피드백 모니터링 → 파동(wave)식 확장. SCIM 그룹과 custom role로 범위를 조절함.
- **Unified Claude**: Chat과 Cowork가 하나의 대화로 통합됨. 작업에 코드나 파일이 필요하면 Claude가 Anthropic이 관리하는 cloud sandbox로 넘어가서 처리함. Enterprise에서는 2026-11-16부터 기본 on이며, 관리자는 Capabilities와 Roles 설정으로 범위를 제어함.
- **비용 관리는 두 축으로 함**: spend limits(조직, 그룹, 개인, pooled budget)와 model settings(default model, model access, effort level, Efficient mode). Agentic 작업은 chat보다 토큰을 더 쓸 수 있으므로 기존 통제 설정을 다시 점검해야 함.
- **직무별 가이드(Finance, HR, Legal, Marketing, Sales)는 같은 4단계 틀을 따름**: ① Connector, Plugin, Project로 한 번 셋업 → ② 이미 답을 아는 실제 업무로 테스트(출처 인용, 가정 명시, "To confirm" 표시 요청) → ③ Claude Docs/Slides/Design으로 공유하고 댓글에서 "Send to Claude"로 수정 → ④ Skill로 저장한 뒤 Scheduled task로 반복 실행.
- **Skill flywheel**: 개인이 만든 skill을 검증(Vet)하고 팀 plugin으로 승격(Promote)해 조직 전체로 확산(Spread)함. Governance posture(Admin curated / Guided creation / Fully open)에 따라 이 흐름이 얼마나 자유로운지가 정해짐.
- **Human-in-the-loop**: 모든 가이드가 최종 판단(사람에 대한 결정, 법률 판단, 가격, 회계 변경)은 사람에게 남긴다고 강조함. AI Fluency의 "discernment", 즉 결과를 출처와 대조해 검증하는 습관을 핵심으로 둠.
- **권한과 승인 구조**: Claude는 사용자 계정이 가진 권한까지만 접근함. 발송, 게시, 결제처럼 외부로 나가는 작업은 Manual mode나 승인 설정으로 통제함. Scheduled task는 별도의 approval mode를 가지므로 만든 뒤 반드시 확인해야 함.

---

## Claude Enterprise Administrator Guide

원문: https://academy.claude.com/tutorials/claude-enterprise-administrator-guide
소요시간: 20 min

**한 줄 요약**
Claude Enterprise 배포를 4단계(Technical Setup → Change Management & Launch → Enablement & Training → Scaling Adoption)로 안내하는 playbook임. Claude Code seat 설정과 전체 리소스 디렉터리도 포함함.

**핵심 내용**
- **Phase 1. Technical Setup**
  - 인증: SAML 2.0과 OIDC SSO를 지원함. 순서는 도메인 검증 → 소규모 pilot 그룹으로 SSO 테스트 → SSO 강제.
  - Provisioning 방식: SCIM(권장, IdP 자동 동기화), JIT(첫 SSO 로그인 때 계정 생성), Manual(소규모 pilot용).
  - Domain claiming: 검증과 별개인 선택 사항이며 되돌릴 수 없음. 켜면 도메인의 개인 계정이 조직으로 이관됨. 조건은 restricted organization creation, SSO 강제, SCIM 또는 JIT.
- **보안·컴플라이언스**
  - Compliance API와 Audit Logs로 활동을 기록하고 데이터를 내보낼 수 있음.
  - 조직 데이터는 기본적으로 모델 학습에 쓰이지 않음.
  - 역할은 Primary Owner / Owner / Admin / User 4단계이고, Enterprise에서는 custom role을 그룹에 부여할 수 있음.
- **Claude Code seat**
  - 레거시 seat-based 플랜에서는 Premium seat만 Claude Code가 가능함(Standard는 불가).
  - Usage-based 플랜에서는 Chat + Code seat와 Claude Enterprise seat가 가능함(Chat seat는 불가).
  - Usage-based 플랜에서는 spend limit을 설정하지 않으면 지출 상한이 없음.
- **개발자 PC 사전 설치**
  - Claude desktop app을 MDM으로 배포함. Code 탭이 있어서 Node.js나 CLI 없이 바로 시작할 수 있음.
  - Windows에서 Intune 사용자별 MSIX 설치는 admin 권한이 없는 사용자에게 실패하므로 machine-wide 설치를 해야 함.
  - CLI 설치 명령은 macOS/Linux가 `curl -fsSL https://claude.ai/install.sh | bash`, Windows가 `irm https://claude.ai/install.ps1 | iex`.
  - HIPAA 조직에서는 desktop의 Claude Code 설정이 기본 off이므로 따로 확인해야 함.
- **사용자 인증 트러블슈팅**
  - 다른 계정으로 로그인되어 있으면 `/logout` 후 `/login`.
  - Enterprise 인증 옵션이 안 보이면 `claude update`.
  - Console API key 사용자는 "Claude account with subscription"으로 다시 로그인해야 함.
- **Phase 2. Change Management & Launch**
  - KPI 목표: WAU는 라이선스의 70%, 사용자당 주 25개 이상 메시지, Projects/Artifacts 사용률 40%, 주 3시간 이상 절감, 만족도 4.0/5 이상.
  - Champion은 부서당 2–3명.
  - 커뮤니케이션 일정: 출시 2주 전 → 출시일(경영진 공지) → 1주차(팁, 성공사례) → 이후 상시.
- **Phase 3. Enablement & Training**
  - All-Staff 101 세션(30–60분), 부서별 enablement(2–4주 뒤 follow-up), 첫 30–60일 동안 주간 office hours, LMS 연동.
- **Phase 4. Scaling Adoption**
  - 기능은 Core(Projects, Artifacts, Connectors) → Intelligence(Enterprise Search, Research) → Integration(Claude Code, Skills) → Automation(scheduled tasks, custom connectors) 순서로 점진 도입함.
  - 승인된 connector allowlist를 유지하고, 경량 CoE를 두며, 단계마다 회고함.

**실전 팁**
- SCIM 기반 단계적 rollout 예시: 50–100명 pilot → 2–4주 모니터링 → SCIM 그룹 확장 → 조직 전체 개방.
- Console이나 API로 Claude Code를 쓰던 조직은 사용자가 Enterprise SSO로 다시 인증해야 subscription이 연결됨.

---

## Plan your spend for unified Claude (Claude Enterprise spend controls)

원문: https://academy.claude.com/tutorials/claude-enterprise-spend-controls
소요시간: 15 min

**한 줄 요약**
Unified Claude 전환 뒤 달라질 수 있는 지출을 사용량·지출 데이터로 파악하고, spend controls를 다시 설계하고, 이해관계자에게 지출의 근거를 설명하는 방법을 다룸.

**핵심 내용**
- **전제 조건**
  - Usage-based Enterprise 조직이어야 하고, Owner 또는 Primary Owner 권한이 필요함.
  - Analytics API를 켜고 key를 만드는 것은 Primary Owner만 할 수 있음.
  - Claude Code ZDR 조직에서는 아직 unified Claude를 쓸 수 없음.
- **데이터 소스**
  - Analytics 안에서 볼 수 있는 것: dashboard, spend report(CSV, 최대 90일, 행 하나가 member×model), Smart reports(기본 off, 개인 평가용으로 쓰면 안 됨), Surveys, Analytics chat.
  - Usage page: 멤버별 지출과 한도를 나란히 보여줌.
  - 자체 도구로 가져오기: Analytics API, OpenTelemetry(Cowork 이벤트의 model, token, 추정 비용, duration).
- **질문별로 볼 곳**
  - 얼마나 쓰는가: dashboard와 spend report.
  - 지출이 소수에게 집중되는가: spend concentration과 Usage page.
  - 작업이 얼마나 agentic한가: "How agentic is their work? (beta)" 차트와 API의 chat/sessions 구분.
  - 지출이 어디에 쓰이는가: Smart reports와 Surveys.
  - 한도에 걸리는 사람이 있는가: Usage page의 "Blocked by a spend limit"과 time at limit.
- **전환 후 리포팅**: 사용량이 "Chat and Cowork unified"라는 별도 line으로 집계됨. 집계와 과금 방식은 바뀌지 않음. 다만 connectors/skills 카드에는 이 line이 포함되지 않으므로 전후를 비교할 때 주의해야 함.
- **Spend limits**
  - Organization limit: 75%와 90%에서 알림이 가고, 도달하면 전원 사용이 중단됨.
  - Group limit: 그룹 합계가 아니라 멤버 각각에게 적용됨.
  - Individual limit: group limit보다 우선함.
  - Pooled group budget: 그룹이 공유하는 월 예산임. 사용량은 개인 한도와 공유 예산 양쪽에 함께 차감됨.
  - Increase requests: 한도에 도달한 멤버가 추가 한도를 요청할 수 있음.
- **Model settings**
  - Default model과 Model access를 조직 또는 custom role 단위로 정함.
  - Effort level: 시작 레벨과 상한을 정할 수 있음.
  - Efficient mode: Sonnet/Haiku만 쓰고 low effort로 시작함.
- **Pilot과 설득**
  - Pilot은 조직 구성을 닮은 그룹(여러 직무, Cowork 경험자와 미경험자 혼합)으로 2주 정도 운영함.
  - 이해관계자에게는 세 질문 순서로 설명함: "얼마 쓰나 → 무엇에 쓰나 → 우리에게 타당한가".

**실전 팁**
- 데이터 소스를 이어서 보면 좋음. 예: Usage page에서 한도에 자주 걸리는 그룹 찾기 → 그 그룹으로 Smart report → 같은 그룹에 Survey를 보내 업무 가치 확인.
- 지출 숫자만 보여주면 "줄일 수 있나?"라는 질문만 나옴. 해당 작업과 함께 제시해야 "이 일에 Claude를 쓰길 원하나?"라는 더 유용한 논의로 이어짐.
- 정기적으로 수치를 검토할 담당자나 팀을 지정해 두는 것이 좋음.

---

## Scaling workflows with Claude at your organization

원문: https://academy.claude.com/tutorials/scaling-workflows-with-claude-cowork-at-your-organization
소요시간: 15 min

**한 줄 요약**
Connectors, Skills, Plugins, Scheduled tasks를 조합해 조직 차원의 운영 모델을 만들고, governance와 champion 모델로 확산시키는 playbook임.

**핵심 내용**
- **구성 요소**
  - Connectors: 데이터 접근.
  - Skills: 작업 지침.
  - Plugins: skill과 connector를 묶은 패키지로, 특정 팀이나 조직 전체에 배포함.
  - Scheduled tasks: 매시간, 매일, 매주, 평일, on-demand로 실행함.
- **조합 예시(Finance)**: 12월 현금 계정 대사 요청 → Finance plugin의 reconciliation skill이 절차를 지시하고, data-warehouse connector가 trial balance를 가져옴 → Claude가 불일치를 표시한 workpaper를 작성함.
- **Skill flywheel**: Build(FP&A 매니저가 skill 작성) → Vet(분석가 몇 명이 테스트) → Promote(Finance plugin에 포함) → Spread(부서 skill 라이브러리로 확장). 조직 전체 branding skill처럼 부서를 가로지르는 활용도 가능함.
- **Governance posture**(Organization settings > Plugins & skills > Policy 탭)
  - Admin curated: User-created skills Off, Skill sharing Off, Publishing Off.
  - Guided creation: User-created On, Sharing On, Publishing Off. 대부분의 조직에 권장되는 균형점임.
  - Fully open: 세 항목 모두 On/Open.
  - Plugin group access로 특정 그룹에만 노출하거나 자동 설치할 수 있음.
  - Connector는 posture와 별개로 관리됨. 조직 단위 on/off이고, Enterprise에서는 custom role로 그룹별 범위를 정함.
- **Champion 모델**
  - 비율은 사용자 25–50명당 1명.
  - 기술직과 비기술직, 열성파와 회의론자를 섞어야 함. 열성파만 모이면 false positive가 나옴.
  - Champion의 역할: starter skill 2–3개 작성, 부서 workshop 진행, 부서 plugin 소유, 분기별 curation.
- **Rollout 3단계**
  - Pilot: 4주차까지 WAU 70% 초과, 반복 가능한 use case 검증이 졸업 조건.
  - Expansion: 대부분 조직이 여기서 governance를 완화함. 지원 경로는 champion → program team → Anthropic.
  - Scale & Monitor: AI Enablement CoE를 만들고, 측정 기준을 활동량에서 성과(ROI)로 옮김.
- **Enablement 3단계**
  - Activation: 역할별 첫 3개 작업 안내, 출시일에 10분짜리 connector 인증 시간 확보, 짧은 프롬프트와 위임 작업을 나란히 보여주는 데모.
  - Enablement: Skills workshop, Skill of the week, 월간 champion demo day.
  - Habit: 모든 사용자에게 scheduled task 1개 이상, 신규 입사자 Day-1 체크리스트에 포함.
- **흔한 함정**: launch를 enablement로 착각하는 것, 가이드 없는 첫 경험, 짧은 prompt만 쓰는 "chat trap", 설정을 영구적인 것으로 보는 것, 시간 절감만 측정하는 것.

**실전 팁**
- 예시 프롬프트: "Set up a scheduled task for every weekday at 8am: pull our open pipeline from the connected CRM, summarize the deals that changed stage yesterday, and post the digest to our team channel." 첫 실행 결과는 신입의 첫 보고서처럼 꼼꼼히 확인해야 함.
- Skill에는 credential을 절대 넣지 않음. 인증이 필요하면 connector를 씀. 배포 전 점검용 skill-audit skill을 두는 것을 권장함.
- Plugin은 private GitHub repo를 marketplace로 연결해서 PR 기반으로 관리하면 사용자에게 자동 동기화됨.

---

## The unified Claude experience: what admins need to know

원문: https://academy.claude.com/tutorials/unified-claude-experience-for-admins
소요시간: 5 min

**한 줄 요약**
Chat과 Cowork를 하나로 합친 unified Claude의 동작 방식, 비용·보안 통제, 켜는 방법과 rollout, 사용량 리포팅, 데이터 보존을 관리자 관점에서 정리한 문서임.

**핵심 내용**
- **동작 방식**
  - 대화는 chat으로 시작함. 코드 실행, 파일 생성·편집, 데이터 분석, 여러 도구를 거치는 작업이 필요하면 같은 대화를 isolated cloud sandbox(대화마다 별도 VM)에서 이어감. 몇 분간 idle이면 sandbox가 멈추고 디스크는 암호화 snapshot으로 저장됨.
  - 작업은 기기를 넘나들 수 있음: desktop에서 시작하고 web이나 mobile에서 이어감.
  - 로컬 폴더, local MCP, 애플리케이션은 desktop app을 통해서만 연결함.
- **활성화**
  - 필요 조건: Chat과 Cloud code execution and file creation. Cowork 자체는 켜져 있지 않아도 됨.
  - Organization settings > Capabilities에서 "Chat and Cowork unified"를 켬.
  - 역할을 제한하려면 먼저 다른 멤버를 기능이 꺼진 custom role로 옮김. 활성화할 때 열리는 목록에는 모든 eligible role이 선택되어 있으므로 불필요한 role은 해제해야 함.
- **Enterprise 일정**: 2026-11-16 기본 on. 2026-12-08에는 여전히 default 상태인 조직에서 Chat과 code execution을 가진 custom role에도 자동으로 켜짐.
- **비용**
  - Spend limit, pooled budget, model access, Efficient mode(Claude Sonnet 5.5, low effort로 시작)를 쓸 수 있음.
  - Team 플랜은 seat에 포함된 사용량을 넘으면 usage credits로 API 요금이 과금됨.
- **보안**
  - SSO, SCIM, tenant restrictions가 그대로 적용됨.
  - Connector 정책(Blocked, Needs approval)은 sandbox 바깥에서 enforce됨.
  - Network egress는 Enterprise에서 기본 off.
  - Sandbox 안의 shell·파일 작업은 승인을 묻지 않음.
  - 대화 공유는 Share chats와 Share cloud sessions가 둘 다 켜져 있어야 가능함.
- **권장 rollout**: Review(chat과 Cowork in the cloud 보안 검토) → Pilot(sandbox 조직 또는 role 1개) → 2–4주 모니터링 후 wave로 확장.
- **리포팅과 보존**
  - 사용량은 "Chat and Cowork unified"라는 별도 line으로 집계됨. 새 활동이 반영되기까지 최대 2일 걸림.
  - Custom retention은 최소 30일. 단독 Cowork cloud 세션, scheduled task 실행, 로컬 Cowork 기록은 적용 대상이 아님.

**실전 팁**
- Role에서 Cowork를 끄면 이전 로컬 Cowork 작업이 read-only로 바뀌고, 그 컴퓨터의 scheduled task도 멈춤. 끄기 전에 멤버들에게 `/export`를 실행하게 해야 함.

---

## Unified Claude: end-user rollout kit

원문: https://academy.claude.com/tutorials/claude-enterprise-end-user-rollout-kit
소요시간: 8 min

**한 줄 요약**
Team/Enterprise 관리자가 직원들에게 unified Claude 전환을 알릴 때 그대로 복사해서 쓸 수 있는 템플릿 모음임. Enterprise용 단계별 rollout 계획도 포함함.

**핵심 내용**
- **구성**: 공지 템플릿(이메일과 사내 메신저 버전), What's changing for you, Quick-start, End-user FAQ, Rollout plan template(Enterprise), IT helpdesk cheat sheet.
- **직원에게 전할 메시지**
  - 바뀌는 점: 시작할 때 고를 필요 없이 한 곳에서 요청하면 됨. 큰 작업은 완성된 문서·분석·deck으로 돌아옴. 작업은 cloud에서 실행되어 기기를 넘나들 수 있음.
  - 그대로인 점: chats, projects, connectors, skills가 모두 유지됨.
  - 따로 설치할 것은 없음.
- **Quick-start(첫 주에 해볼 5가지)**: 빠른 질문 → 완성된 결과물 하나 맡기기 → 자리를 비웠다가 다른 기기에서 확인 → 수정 요청 → 일정 반복 설정.
- **팀별 starter prompt**
  - Sales: 통화 노트로 follow-up 이메일과 1페이지 account summary 작성.
  - Finance: 지난 분기 대비 가장 큰 variance 3개를 메모로 정리.
  - HR: 정책 문서를 신규 입사자용 1페이지 FAQ로 변환.
  - Marketing: 주간 리포트와 5장짜리 슬라이드.
  - Engineering: incident timeline으로 postmortem 초안 작성.
- **Rollout 4단계(Enterprise)**
  1. Security review: 가장 오래 걸리므로 먼저 시작함.
  2. Settings check: egress, connectors, sharing, computer access, approvals, Efficient mode.
  3. Pilot during review: pilot 외 멤버를 기능이 꺼진 custom role로 옮기고, pilot role에만 부여함.
  4. 조직 전체 적용.
- **Helpdesk cheat sheet(자주 받을 질문 10개와 확인할 설정)**
  - "Claude가 웹사이트에 접근 못 해요" → Capabilities > Code execution의 network egress.
  - "공유가 안 돼요" → Share chats와 Share cloud sessions.
  - "예전에 쓰던 모델을 못 골라요" → Efficient mode와 model allowlist.
  - "로컬 폴더나 MCP를 추가 못 해요" → desktop app device policy.

**실전 팁**
- Starter prompt는 우리 회사의 connector와 파일을 쓰는 예시로 바꿔야 채택이 빨라짐.
- Rollout 전에 팀마다 피드백을 모을 담당자를 1명씩 지정함.

---

## Getting started with Claude for finance

원문: https://academy.claude.com/tutorials/getting-started-with-claude-for-finance
소요시간: 15 min

**한 줄 요약**
재무팀이 ledger와 템플릿을 연결하고, variance commentary를 실제로 만들어 검토·공유한 뒤 skill과 schedule로 반복하게 하는 입문 가이드임.

**핵심 내용**
- **Connectors**: ledger를 먼저 연결하고 그다음 파일 저장소를 연결함. 예시는 NetSuite(GL, budget), Ramp(지출), Microsoft 365(workbook, template), Snowflake(actuals, budget). QuickBooks와 Xero도 있음.
- **Finance plugin**: variance analysis, reconciliation, journal entries 등 close 작업용 skill 5개. `/variance-analysis`, `/reconciliation`처럼 호출함.
- **"Variance review" project**
  - Project coordinator 스위치를 끈 상태로 만들어야 공유할 수 있음.
  - 파일: commentary template, account mapping, 지난달 승인된 commentary, budget-vs-actuals export.
  - Instruction 예시: materiality는 10% 또는 $10,000 초과, 비용 라인의 양(+) variance는 unfavorable, ledger에 게시 금지, 세무·감사 자문 금지.
- **첫 과제**: 이미 마감해서 원인을 아는 달로 테스트함. 프롬프트 구조는 대상과 형태(doc) → 사용할 출처와 인용(export row) → 가정과 빈칸("To confirm"으로 표시).
- **출력 형식 선택**: 리뷰어가 꼼꼼히 편집할 때는 Doc, 발표할 때는 Slides, 마감 기간 내내 볼 때는 Dashboard.
- **검증 순서**: 합계가 export와 맞는지 먼저 확인 → 각 수치를 인용된 row와 대조 → 설명을 이미 알고 있는 원인과 비교.
- **공유**: Claude Docs에서 controller에게 편집 권한을 주고, 댓글에서 "Send to Claude"로 수정을 요청함. Dashboard의 live sharing(beta)을 켜면 보는 사람 모두가 내 connection으로 쿼리하게 되므로 주의해야 함.
- **반복**: `variance-commentary` skill로 저장 → 평일 8:00 AM에 SharePoint Close 폴더에 새 export가 있으면 실행하는 scheduled task.

**실전 팁**
- Scheduled task는 지켜보는 사람 없이 실행됨. 민감한 파일에 접근하는 작업은 스케줄로 돌리지 말라는 것이 공식 안전 가이드임.
- Project 공유 권한은 파일 소유자에게만 Can edit, 나머지는 Can view로 줌. 편집자는 접근 권한도 바꿀 수 있기 때문임.

---

## Getting started with Claude for HR

원문: https://academy.claude.com/tutorials/getting-started-with-claude-for-hr
소요시간: 10 min

**한 줄 요약**
HR팀이 handbook과 템플릿을 Project에 넣고, 신규 입사자 첫 주 계획 문서를 만들어 hiring manager와 함께 완성한 뒤 skill로 재사용하는 가이드임. 사람에 대한 결정은 항상 HR이 내림.

**핵심 내용**
- **Connectors**: Google Drive 또는 Microsoft 365(handbook, 템플릿), Gusto(headcount), BambooHR(직원 기록, 휴가).
- **"People team handbook" project**
  - 파일: handbook, UK/California 휴가 addendum, onboarding 템플릿, hiring manager 메모.
  - Instruction 예시: 프로젝트 문서로만 답하고 해당 섹션 heading을 인용함. 적용 대상 직원 그룹과 지역을 명시함. 정책의 원래 표현("may", "up to")을 유지함. 사람에 대한 결정을 권고하지 않음.
- **Human Resources plugin**: skill 9개. `/policy-lookup`, `/onboarding` 등.
- **첫 과제**: 런던에서 근무를 시작하는 Senior Data Engineer의 첫 주 계획을 doc으로 작성. 파일에 있는 시스템과 사람만 언급하고, 확인되지 않은 항목은 "to confirm"으로 표시함.
- **검증**: 인용된 파일과 날짜·이름·시스템 대조 → 지역별 addendum이 적용됐는지 확인 → 이전 입사자 계획과 비교 → "to confirm" 항목을 hiring manager에게 확인.
- **공유와 협업**: 입사일이 바뀌었다는 댓글에 "Send to Claude"로 일정을 일주일 미루도록 요청하면, Claude가 날짜를 옮기고 충돌하는 항목을 표시함.
- **반복**: `first-week-plan` skill(입사자 이름, 역할, 지역, 시작일을 물음. 초대나 메시지는 보내지 않음).

**실전 팁**
- 공유된 Project의 파일은 모두가 열 수 있으므로 개인의 급여, 건강, 성과 정보는 넣지 않음.

---

## Getting started with Claude for legal

원문: https://academy.claude.com/tutorials/getting-started-with-claude-for-legal
소요시간: 15 min

**한 줄 요약**
법무팀이 NDA playbook을 Project에 넣고, Claude에게 1차 검토(조항 인용, 리스크 등급, fallback 문구)를 맡긴 뒤 팀과 검토하고 skill로 저장하는 가이드임. 최종 판단은 변호사가 내림.

**핵심 내용**
- **Connectors**: Microsoft 365, iManage, Ironclad(서명된 계약), Docusign. NetDocuments 등 추가 connector는 Claude for legal 컬렉션에 있음.
- **"NDA playbook" project**
  - 파일: playbook, 표준 NDA 양식, fallback clauses.
  - Instruction 예시: 우리는 receiving party로 서명함. playbook에 있는 입장으로만 검토하고, schedule까지 전부 읽은 뒤 보고함. 열 수 없는 참조 문서는 이름을 밝힘.
- **Legal plugin**: skill 9개.
  - `/triage-nda`: GREEN(표준) / YELLOW(counsel 검토) / RED(전체 법률 검토)로 분류.
  - `/review-contract`: playbook 대비 이탈 조항 표시, redline, business impact.
- **Claude for Word**: 모든 유료 플랜에서 쓸 수 있음. Tracked changes로 상대방에게 보낼 redline을 작성함.
- **첫 과제 프롬프트 구조**
  - 맨 앞에 권고를 둠: sign as is / sign with changes / escalate.
  - Playbook 입장마다 조항을 섹션 번호와 함께 인용하고, 충족 여부와 High/Medium/Low 리스크를 표시함. 이탈한 경우 fallback 문구와 deal team용 한 줄 설명을 붙임.
  - 해당 조항이 없으면 "no clause found"와 함께 읽은 섹션을 적음. 변호사가 결정할 사항 목록을 포함함.
- **검증**: 인용된 조항 문구와 섹션 번호를 원문에서 확인 → "no clause found"는 직접 검색해서 확인 → 실제로 했던 redline과 비교.
- **협업**: deal owner가 "Send to Claude"를 끄고 사람에게 질문 → 답변 → 그 답변을 Claude에게 문서에 반영하도록 요청.
- **반복**: `nda-first-review` skill(절대 send, sign, forward하지 않음). 공유된 skill은 view-only임.

**실전 팁**
- 상대방 초안은 project 파일에 넣지 말고 chat마다 첨부함. 공유된 project 파일은 모든 멤버가 볼 수 있기 때문임.

---

## Getting started with Claude for marketing

원문: https://academy.claude.com/tutorials/getting-started-with-claude-for-marketing
소요시간: 15 min

**한 줄 요약**
마케팅팀이 브랜드 가이드와 승인된 문구를 Project에 넣고, Claude Design으로 런칭 그래픽을 만든 뒤 skill로 저장하고 주간 채널 리포트를 스케줄링하는 가이드임.

**핵심 내용**
- **Connectors**: HubSpot(이메일·캠페인 데이터), Amplitude(가입·제품 지표)를 먼저 연결하고, 그다음 Google Drive(과거 deck, metric 정의). Canva도 지원함.
- **"Brand voice" project**
  - 파일: approved-lines.md, brand guidelines, 고객 사례(승인된 인용문과 수치 표시).
  - Instruction 예시: 브랜드 가이드는 규칙으로 취급하고 승인된 문구는 그대로 사용함. DRAFT나 EMBARGOED 표시가 있는 내용은 쓰지 않음. 게시나 발송은 하지 않음.
- **Marketing plugin**: skill 7개. `/brand-review`, `/performance-report` 등.
- **첫 과제(Claude Design)**: 한 디자인에 artboard 3개(LinkedIn square, LinkedIn wide, US Letter 세일즈 one-pager). 승인된 인용문과 수치를 그대로 쓰고 출처 줄을 인용함. Claude가 직접 만든 문구는 목록으로 따로 밝힘.
- **Design systems (beta)**: 브랜드 색상, 서체, 로고를 Claude에게 제공함.
- **검증**: 인용문과 수치를 원본 파일과 한 글자씩 대조하고, Claude가 쓴 문구는 승인을 받거나 교체함. 예시에서는 승인되지 않은 headline을 브랜드 리드가 잡아냄.
- **반복**: `launch-design-process` skill + "Monday channel readout" scheduled task(매주 월요일 8:00 AM, HubSpot과 Amplitude의 주간 비교 슬라이드, 각 수치에 출처 리포트 표기).

**실전 팁**
- 이미 게시된 그래픽은 고치기 어려우므로 export 전에 검증함. 회사가 공개적으로 무엇을 주장할지는 팀이 결정함.

---

## Getting started with Claude for sales

원문: https://academy.claude.com/tutorials/getting-started-with-claude-for-sales
소요시간: 15 min

**한 줄 요약**
영업팀이 calendar, email, CRM을 연결해 territory review deck을 만들고, 팀과 함께 완성한 뒤 skill로 저장하고 매일 아침 통화 brief를 스케줄링하는 가이드임.

**핵심 내용**
- **Connectors**: calendar와 email을 먼저, 그다음 CRM. 예시는 Google Calendar, Gmail, Salesforce(beta), HubSpot. Outlook을 쓰면 Microsoft 365.
- **Sales plugin**: skill 9개.
  - `/call-prep`: 참석자, 계정 이력, 지난 통화 맥락, 열린 opportunity, discovery 질문.
  - `/call-summary`: follow-up 이메일, 내부 요약, CRM 업데이트 제안.
- **"Enterprise West FY27" project**
  - 파일: stage definitions, 지난 분기 deck, pilot report.
  - Instruction 예시: 계정에 관한 사실은 출처와 날짜를 함께 적고, 출처가 없으면 unconfirmed로 표시함. 내부 수치(coverage, deal size, discount 한도)는 고객이 볼 수 있는 자료에 넣지 않음.
- **첫 과제**: Q3 territory review를 9장짜리 deck으로 작성. 슬라이드당 차트는 1개 이하, 제목에 핵심 주장을 담음. 모든 footer에 Salesforce 리포트명과 pull date를 표기하고, 마지막 슬라이드에 가정을 정리함. 같은 사실로 고객용 one-pager(내부 수치 제외)도 만들 수 있음.
- **검증**: footer의 pull date부터 확인 → CRM과 합계·stage·risk 대조 → 고객용 자료에 내부 수치가 남아 있으면 제거.
- **협업**: 매니저가 "weighted 수치도 넣어달라"고 댓글을 남기면 Claude가 stage 확률로 계산해 반영함. 단순한 날짜 수정은 SE가 직접 고침.
- **반복**: `territory-review` skill + "Weekday call briefs" scheduled task(평일 7:30 AM, 외부 참석자가 있는 미팅마다 brief, 발송이나 일정 등록은 하지 않음).

**실전 팁**
- 고객에게는 one-pager를 PDF로 export해서 보냄. 외부 공유 가능 여부는 조직 설정에 따름.

---

## Using Claude for legal: answer fast questions on past decisions

원문: https://academy.claude.com/tutorials/using-claude-cowork-for-legal-question-briefing
소요시간: 15 min

**한 줄 요약**
Legal plugin의 `/brief` skill로 과거 리뷰와 결정 이력에서 모든 주장에 출처를 단 답변을 몇 분 안에 받고, 직접 검증한 뒤 회신하고 티켓까지 닫는 워크플로임.

**핵심 내용**
- **5단계**: ① brief skill 설정 → ② morning brief 스케줄링 → ③ 질문별 brief 실행 → ④ 서명 전 검증 → ⑤ 회신하고 마무리.
- **Step 1**: Legal plugin을 추가하고 inbox, calendar, task tracker, chat, 리뷰 저장소를 연결함. 작업 폴더나 project를 지정한 뒤 "Customize the /brief skill from the Legal plugin for my team…" 프롬프트로 팀에 맞게 고침. 결과 file card에서 Save plugin을 누름.
- **Step 2**: "Set up a scheduled task for every [weekday at 8am]: read my [Gmail, issue tracker, and Slack] and run /brief in daily mode…" 프롬프트로 오늘 마감, 새 소식, 긴급 건을 정리한 메모를 받음.
- **Step 3**: `/brief does [the new request] change our conclusion on [the prior review]?` 결과로 이전 결정, 달라진 점, 불일치하는 부분과 각각의 출처 링크가 나옴.
- **Step 4**: 영향받는 부분 확인 → 근거로 삼을 주장의 citation 클릭 → 원문 줄을 직접 읽음 → 판단(AI Fluency의 discernment).
- **Step 5**: Gmail이나 Slack connector로 회신 초안을 쓰고, Jira, Linear, Asana connector로 결정을 게시하고 티켓을 완료 처리함. Manual mode에서는 발송이나 변경 전에 Claude가 확인을 요청함.
- **다른 직무에 응용**: Support/escalation, Compliance/risk, Finance(이전 forecast의 가정), Engineering on-call.

**실전 팁**
- 스케줄 작업에서 로컬 폴더를 쓰려면 컴퓨터가 켜진 채 깨어 있고 Claude desktop app이 열려 있어야 함.
- Skill을 만든 뒤 이미 답을 아는 질문으로 먼저 실행해서 citation을 점검함.

---

## Using Claude for marketing ops: run a weekly review that preps itself

원문: https://academy.claude.com/tutorials/using-claude-cowork-for-marketing-ops-review
소요시간: 15 min

**한 줄 요약**
주간 지표 리뷰의 자료 수집과 초안 작성을 prep skill과 scheduled task로 자동화하고, 사람은 리뷰의 방향(narrative)을 정하는 데 집중하는 워크플로임.

**핵심 내용**
- **4단계**: ① prep skill 작성 → ② prep 실행 스케줄링 → ③ 매주 리뷰 진행 → ④ 배운 점을 skill에 반영.
- **Step 1**: 새 task에서 리포트의 데이터 소스, 형식, 독자가 던질 질문을 설명하고 skill로 작성하게 함. 프롬프트: "Help me build a skill that prepares my [weekly metrics review]. Walk me through what to pull, where to find it, what the draft should look like, and when to pause and ask — then write it as a skill." Skill은 plain-text 파일이라 언제든 열어서 고칠 수 있음.
- **Step 2**: "Set up a scheduled task for every [Sunday around 5pm]: run the prep step… pull the data from [your warehouse], and write a starting draft to [where you keep the review]."
- **Step 3**: "How did the prep go?"로 시작 → Claude가 제안한 focus 후보 중 선택 → Claude가 짚은 질문에 답변(예: segment 구조 변경) → 지표 표와 요점으로 된 outline을 승인한 뒤 확장. 결과물은 팀용 doc, 리더십용 1장 요약, 채널 게시, tracker 작업으로 만들 수 있음.
- **Step 4**: 대화를 끝내기 전에 "What did we learn this week that should go into the skill for next week?"라고 물어 수정 사항을 skill에 반영함.
- **다른 리포트에 응용**: Sales pipeline review, Financial close, Product metrics rollup, Board prep.

**실전 팁**
- 스케줄로 돌리는 prep은 데이터 수집과 초안 작성까지만 하게 제한하고, 그 밖의 작업은 사람이 검토한 뒤 내보냄.
- 좋은 prep skill은 추측하지 않고 질문함. Skill 안에 "언제 멈추고 물을지"를 정의해 둠.

---

## Using Claude for sales: research any account before the first call

원문: https://academy.claude.com/tutorials/using-claude-cowork-for-sales-account-research
소요시간: 15 min

**한 줄 요약**
첫 통화 전에 account-research skill로 계정 brief를 만들고, 통화 후에는 call-summary skill로 transcript를 후속 작업으로 바꾸는 영업 워크플로임.

**핵심 내용**
- **3단계**: ① account-research skill 설정 → ② 통화 전 brief → ③ 통화 후 debrief.
- **Step 1**: Sales plugin을 추가하고 CRM(HubSpot, Salesforce), data enrichment 도구, web을 연결함. Debrief용으로 call recorder, email, chat도 연결함. Working folder나 project를 지정한 뒤 "Customize the account-research skill from the Sales plugin for my company…" 프롬프트로 고치고 Save plugin을 누름. 이미 잘 아는 계정으로 먼저 테스트함.
- **Step 2**: `/account-research [the account name]`로 지출 추이, stakeholder map, 도입 현황, 열린 deal, risk signal을 담은 brief를 지정 폴더에 저장함.
- **Step 3**: 같은 대화에서 `/call-summary [the account name]`를 실행하면 action items(체크리스트), 팀 메시지(takeaways, next steps, owners), 고객 follow-up(내 말투로) 3가지가 나옴.
- Brief와 debrief가 같은 폴더에 쌓이면서 그 계정의 이력이 됨.
- **다른 직무에 응용**: Customer success(갱신·escalation 전), Partnerships, Recruiting(패널 면접 전), Corporate development(diligence call 전).

**실전 팁**
- 자료 수집은 Claude가 하고, 그걸로 무엇을 할지는 사람이 판단함.

---

## How to install and use the Claude for Small Business plugin

원문: https://academy.claude.com/tutorials/how-to-install-the-claude-for-small-business-plugin
소요시간: 15 min

**한 줄 요약**
Small Business plugin을 설치하고 구성(회계, 결제, CRM, 디자인, 계약, 이메일 등의 skill)을 파악한 뒤, 내 비즈니스에 맞게 customize하고 첫 작업을 실행하는 가이드임.

**핵심 내용**
- **요건**: Pro, Max, Ultra, Team, Enterprise 플랜. Web이나 desktop의 plugins 페이지에서 Small Business를 추가하고 Connectors를 연결함. Team/Enterprise에서는 Owner가 connector를 먼저 추가해야 할 수 있음.
- **실행 방법**: `/`로 skill을 고르거나, 평이한 영어로 작업을 설명하면 Claude가 맞는 skill을 고름.
- **Setup과 확장용 skill**: `smb-onboard`(비즈니스 맥락 저장), `build-connector`(공식 connector가 없는 도구 연결, Zapier 등), `build-agent`(반복하는 수작업을 skill로 만듦).
- **Run the business**
  - `/pay-the-bills`, `/restock`, `/report-pack`, `/monday-brief`, `/close-month`, `/tax-prep`, `/plan-payroll`.
  - 개별 skill: inbox-manager, ap-processor, payroll-prep, cash-flow-snapshot(30/60/90일 예측), invoice-chase, contract-review, hiring-screener 등.
- **Grow the business**
  - `/call-list`, `/grow-pipeline`, `/speed-to-lead`, `/marketing-monday`, `/reactivate`.
  - 개별 skill: lead-finder, outreach-composer, proposal-builder, ad-manager, seo-ai-visibility, canva-creator, review-reputation, crm-autopilot, grant-rfp-writer 등.
- **Composite skill**: 일부 skill은 다른 skill 여러 개를 순서대로 실행하면서 단계 사이에 결정을 물음. 예를 들어 `/plan-payroll`은 cash-flow-snapshot → invoice-chase → payroll-prep 순으로 실행함.
- **Connector 주의**: Microsoft 365, NetSuite, Salesforce는 plugin에 기본 포함되지 않으므로 따로 추가해야 함.
- **Customize**: `Customize the "small-business" plugin for me based on my company.` 프롬프트를 쓰면 Claude가 업종, 팀 규모, 우선순위를 묻고 기본값을 다시 씀 → file card에서 Save plugin. 이후에도 계속 수정하고 다시 저장할 수 있음.

**실전 팁**
- 첫 연습은 이미 답을 대략 아는 작업으로 함. 예: "Which invoices are overdue, and which ones should I follow up on first?" 결과 중 한 줄을 장부와 대조하고, 이미 정산된 invoice가 섞여 있지 않은지 확인함.
- 돈이나 고객이 걸린 작업은 permission 설정과 도구별 허용 범위를 둘 다 확인하고, Claude가 먼저 묻도록 설정함.

---

## Using Claude for your small business

원문: https://academy.claude.com/tutorials/using-claude-for-your-small-business
소요시간: 15 min

**한 줄 요약**
Small Business plugin의 대표 워크플로 3가지(Monday brief, 월 마감, 급여 계획)에서 Claude가 단계별로 하는 일과 최종 결과물을 보여주는 가이드임.

**핵심 내용**
- **Get a pulse on your business(`/monday-brief`)**
  - 프롬프트 예시: "Help me build a Monday morning brief every week in Slack. Pull my cash position from QuickBooks, incoming settlements from PayPal, pipeline movement from HubSpot, and what's on my calendar this week. Tell me the three things that need my attention today."
  - 진행: 연결된 도구 전부 읽기 → 도구마다 섹션 작성(출처 표기) → 우선순위 목록과 선정 이유.
- **Close the month with fewer errors(`/close-month`)**
  - QuickBooks와 PayPal 정산을 금액·날짜로 대사함 → 누락된 정산, 수수료 불일치, 미분류 거래, 중복 의심, 영수증 없는 지출을 표시함.
  - 사용자가 표시된 항목을 분류해 줌(예: "the Coastline charge is packaging, cost of goods").
  - 결과: 대사 스프레드시트 + 회계사에게 보낼 1페이지 요약.
- **Plan payroll with confidence(`/plan-payroll`)**
  - 잔액, 미수금, 지급 예정, 들어올 정산을 읽어 30일 현금 차트를 만들고 최저점과 급여일을 표시함.
  - 연체 고객을 결제 이력으로 점수화해 독촉 메일 톤을 조절함(제때 내는 고객에게는 친근하게, 상습 연체자에게는 단호하게).
  - 발송 전에 사용자가 모든 초안을 검토하고 승인함.
- **Skill 업데이트**: "/invoice-chase는 15일 기준으로 독촉함"처럼 수정 사항을 말하고 plugin을 다시 저장하면 다음 실행부터 반영됨.
- **권한**: Claude는 각 도구에서 내 계정이 읽을 수 있는 범위까지만 접근함.

**실전 팁**
- 가격, 계약, 회계사에게 보낼 내용처럼 중요한 결정은 사용자와 전문가가 내림. Claude는 준비와 발견 사항 제시까지만 함.
