---
tags: [claude, claude-academy, tutorial, nonprofit]
source: https://academy.claude.com/products/claude/tutorials
date: 2026-12-20
---

# Claude Academy 튜토리얼: Claude for Nonprofits

## 그룹 핵심 정리

- **자료 위치를 한 번만 알려주기 (모든 조직에 해당)**: `where-things-live` skill로 기록 종류별 보관 위치(예: 후원자 → Salesforce, 보조금 → Airtable)를 지도로 만들어 memory에 저장함. 지도에는 도구 이름과 위치만 들어가고 사람, 금액, 기록 내용은 들어가지 않음. 이후 작업은 이 지도부터 확인하므로 매번 설명할 필요가 없고, 응답도 빨라지고 사용량도 덜 듦.
- **voice guide로 조직 문체 고정 (모든 조직에 해당)**: 과거 글 3~5개로 조직의 어투, 호칭, 맺음말을 정리하고, 샘플 글을 사람이 확인한 뒤에만 저장함. 다른 skill들이 data map과 voice guide를 함께 활용함.
- **데이터 처리 기본값 (Team/Enterprise 공통)**: 기본 설정에서는 대화, 파일, 연결된 데이터를 모델 학습에 쓰지 않음. 예외는 thumbs-up/down 피드백이며 Owner가 켜고 끌 수 있음. Connector는 사용자 본인 권한만큼만 접근함.
- **1페이지 AI use policy (모든 조직에 해당)**: 직원 3문항 설문 → 6가지 결정 → Claude로 초안 작성 → 서명 → 설정으로 집행 → 90일마다 재검토. "권장 / 먼저 문의 / 금지" 3단 구조로 쓰고, 금지 목록은 짧게 유지함.
- **사람의 검토는 필수**: 외부로 나가거나 사람에 대한 결정에 쓰이는 결과물은 반드시 사람이 검토함. 검토할 때는 세 가지를 물음. 모든 주장에 출처가 있는가, 빈칸이 [괄호]로 표시돼 있는가, 내가 주지 않은 사실이 들어가 있는가.
- **추측하지 않고 빈칸으로 남기기**: 문서에 없는 숫자나 이름은 대괄호 placeholder로 남기고 질문함. 계산한 수치는 계산 과정을 보여주고, 출처를 찾을 수 없는 수치는 지적함.
- **민감 데이터 원칙**: 동의 없이 개인의 이야기를 쓰지 않음. 부모가 동의해도 아동은 식별되지 않게 함. 건강, 장애, 이민 신분 정보는 HIPAA-ready Enterprise가 아니면 넣지 않음. 기준은 "동료가 공유 project에서 봐도 괜찮은가?"
- **도입 방식**: 개인 AI 계정을 쓰지 말고 조직이 관리하는 계정을 씀. champion 3~5명으로 pilot을 하고, 범용 생산성 업무로 먼저 성과를 낸 뒤 부서별 업무로 넓힘.

---

## Check your AI use policy with Claude

원문: https://academy.claude.com/tutorials/claude-for-nonprofits-in-action-ai-policy

**한 줄 요약**: 후원자 명단을 Claude에 넣어도 되는지 물으면, Claude가 조직의 AI 정책을 찾아 답해주고 그 규칙 안에서 감사 편지를 작성하는 사례.

**핵심 내용**
- 등장인물은 Harbor Road Animal Rescue의 development associate Iris. 봄 모금이 끝나 모든 후원자에게 감사 편지를 보내야 함.
- 도구를 연결하기 전에 먼저 물어보면 Claude가 **AI use policy lookup skill**로 조직 정책(2월 이사회 승인)을 확인함. Google Drive와 Salesforce는 승인된 도구라는 답을 받음.
- Connector를 연결할 때는 별도 창에서 본인 업무 계정으로 로그인함. Claude는 본인이 가진 권한만큼만 접근함.
- 후원자 명단 붙여넣기도 허용됨. 단, 은행/카드 번호는 미리 지우고, 보내기 전에 사람이 편지를 하나씩 확인한다는 조건이 붙음. Claude는 근거가 되는 정책 문서와 해당 섹션을 함께 알려줌.
- **donor and funder relations skill**이 후원마다 편지를 따로 작성함. 첫 후원자는 환영하고, 2022년부터 매년 봄 후원한 사람에게는 특별히 감사를 표함.
- 서명자는 Claude가 알 수 없어 비워둠. Iris가 검토한 뒤 직접 발송함.

**실전 팁**: 규칙은 정책이 정하고 Claude는 그 규칙을 지키도록 도움. 근거 섹션을 보고 직접 확인할 수 있음.

---

## Claude for nonprofits partnership guide for all users

원문: https://academy.claude.com/tutorials/claude-for-nonprofits-partnership-guide-for-all-users
소요시간: 2분

**한 줄 요약**: 비영리 직원이 각자 속도에 맞춰 익숙해지기 → 생산성 높이기 → 심화 활용으로 나아가는 3단계 가이드.

**핵심 내용**
- **Getting acquainted**: Claude.ai에 로그인하고 북마크하기. "내 역할에서 도울 수 있는 5가지"를 물어보기. 진행 중인 업무용으로 첫 project 만들기. Claude 101 강좌 듣기. 반복 업무와 어려운 업무에서 use case 찾기.
- **Getting productive**: Google Drive, Slack 등 connector 연결. Anthropic webinar 참여. use case library에서 비영리 사례 찾아보기.
- **Reaching new levels**: grant narrative, program evaluation, 전략 기획처럼 복잡한 프로젝트에 활용. artifacts로 편집 가능한 문서, 표, 시각 자료 만들기. 파일 생성 기능으로 스프레드시트와 slide deck 만들기.
- 리소스: getting started 가이드, AI fluency 강좌, use case library, MCP connector directory, case studies hub.

**실전 팁**
- 어디서 시작할지 모르겠으면 내 목표, 역할, 고민을 Claude에게 설명하기.
- 잘 된 prompt는 저장해서 재사용하기. 첫 prompt는 출발점으로 보고 계속 다듬기.
- 조직 문서를 project에 올려 맥락을 유지하고, memory를 켜서 대화 사이에도 맥락을 이어가기.
- 큰 작업은 순서대로 prompt를 나눠서 진행하기. 결과물의 정확성은 항상 검토하기. 성공뿐 아니라 실패 경험도 공유하기.

---

## Claude for nonprofits partnership success guide for admins

원문: https://academy.claude.com/tutorials/claude-for-nonprofits-partnership-success-guide-for-admins
소요시간: 4분

**한 줄 요약**: 관리자가 조직에 Claude를 도입하고 확산해 정착시키기까지의 4단계 프레임워크.

**핵심 내용**
- **Phase 1 Foundation**: SSO 설정(Enterprise는 SCIM도), 데이터 보존 및 공유 정책 정하기, usage analytics dashboard와 설문으로 성공 지표 정하기, 변화 관리 전략 세우기.
- **Phase 2 Activation**: 공유 project를 만들고 Claude 문서 올리기. champion 3~5명 모집해 pilot 진행. 범용 생산성 업무로 먼저 성과를 낸 뒤 부서별 사례 추가. 30일 회고와 baseline 설문.
- 예시 prompt: `Help me design a 30-day pilot plan for introducing Claude to our fundraising team. Include milestones, success metrics, and potential challenges.`
- **Phase 3 Acceleration**: 매주 use case를 소개하는 일정 운영. Organization settings에서 필요한 connector와 기능 켜기. 선행 지표 모니터링(주간 활성 사용자 %, 대화 10회 이상 사용자 %, project 도입률 %).
- **Phase 4 Expansion**: 사내 train-the-trainer 프로그램 운영. 도입에 관심 있는 다른 부서 찾기.

**실전 팁**: 도입 담당 리더를 정해 교육받게 하기. Slack/Teams 채널과 office hours를 운영하고 담당자를 명확히 하기. 어려움은 초기에 솔직히 공유하기. 교육받은 champion이 동료 지원 네트워크가 됨.

---

## Claude for Nonprofits: Data handling and your AI use policy

원문: https://academy.claude.com/tutorials/claude-for-nonprofits-data-handling-and-your-ai-use-policy
소요시간: 25분

**한 줄 요약**: Owner 권한을 가진 관리자가 (1) "Claude가 우리 데이터를 어떻게 다루나"에 서면으로 답하고, (2) 리더가 서명할 1페이지 AI use policy를 쓰고, (3) 모든 직원을 조직 계정으로 초대해 배포하는 3단계 가이드. 비영리가 아니어도 그대로 쓸 수 있는 템플릿임.

**핵심 내용**
- **역할**: Primary Owner(조직당 1명, 전체 데이터 export 가능), Owner(조직 설정 변경), Admin(초대와 삭제만 가능), User. Team 기준 소요 시간은 관리자 약 30분, 직원 응답 대기 며칠. Enterprise는 1주에 걸쳐 60~90분과 리더 승인 시간이 필요함.
- **Phase 1 데이터 관련 6가지 질문**
  1. 들어가는 데이터: 직원이 입력하거나 올린 것, 그리고 연결한 connector에서 질문과 관련된 내용만 가져옴. 기존 기밀 유지 규칙이 그대로 적용됨.
  2. 학습 여부: 기본적으로 Team/Enterprise 데이터는 학습에 쓰지 않음. 예외는 thumbs 피드백이며 Owner가 on/off 설정함.
  3. 누가 보나: 대화는 공유하지 않으면 동료도 볼 수 없음(project를 공유해도 지시문과 파일만 공유되고 대화는 공유되지 않음). Owner/Admin도 앱에서 대화를 열람할 수 없지만 Primary Owner는 전체 export가 가능함. Enterprise에는 Compliance API와 audit log가 추가됨. 외부에는 설정이 허용할 때만 artifact가 공유됨.
  4. 보존: 직원이 삭제할 때까지 남아 있고, 삭제하면 30일 안에 백엔드에서도 지워짐. Usage Policy에 걸린 콘텐츠는 최대 2년, 분류 점수는 7년 보관됨. Team에는 자동 삭제가 없고, Enterprise는 최소 30일 이상으로 보존 기간을 설정할 수 있음.
  5. 위치: 저장은 미국. 처리는 미국, 유럽, 아시아, 호주를 거칠 수 있음. sub-processor 목록이 공개돼 있음. SOC 2 Type II, ISO 27001, ISO 42001 인증 보유.
  6. Connector와 skill: 사용자 권한까지만 접근함(공유 로그인을 쓰는 custom connector는 예외). Owner가 connector별로 동작을 always allow / needs approval / blocked 중에서 정함.
- **민감 데이터**: 후원자 이름과 후원 이력은 정책 범위 안에서 허용. 고객을 식별할 수 있는 정보는 먼저 문의(ask-first). 건강, 장애, 이민 신분 정보는 HIPAA-ready Enterprise가 아니면 넣지 않음(BAA 필요, Team에서는 불가). 판단 기준은 "동료가 공유 project에서 봐도 괜찮은가?"
- **Phase 2 정책 작성**: (Step 1) 직원 익명 3문항 설문. 지금 AI를 어디에 쓰는지, 허용된다면 어디에 쓰고 싶은지, 어떤 데이터를 쓰고 싶은지. (Step 2) 6가지 결정: 목적 / 권장, 먼저 문의, 금지 / 데이터 처리 방식 / 사람 검토 / 사용할 도구(connector, skill, memory) / policy owner, 서명자, 재검토일. 예시 조직 Riverbend의 문안을 그대로 가져다 쓸 수 있음.
- **금지 예시**: HIPAA 없이 건강 기록 입력, 고객 자격 판단을 Claude 결과로 최종 결정, 실존 인물 사칭, 업무에 개인 AI 계정 사용. 먼저 문의할 항목 예시: 고객 식별 정보, 대량 후원자 export나 wealth screening, HR 관련 사안, 새 시스템 connector 연결, 규제기관 제출 문서.
- **Step 3**: 설문 응답을 붙여넣고 "권장/먼저 문의/금지" 섹션, connector 섹션, 그리고 "you said, we decided" 3문장을 Claude에게 쓰게 함. 결과는 서명자와 함께 검토함.
- **Phase 3 배포**: Owner는 1~2명으로 최소화. 첫날 쓸 connector만 추가. 공개 project는 필요하면 끔. Plugins & skills에서 Publishing을 "Requires review"로 설정. memory와 피드백 설정을 정책 내용과 맞춤. Desktop extension allowlist 켜기.
- **정책을 Claude에 묻게 하기**: 인증된 비영리는 Claude for Nonprofits plugin(AI use policy lookup skill 포함)이 기본 설치됨. Organization instructions에 "AI use policy 문서는 공유 Policies 폴더에 있음"을 적어두면 직원들이 첫 안내 단계를 건너뛸 수 있음. Skills와 Cowork가 켜져 있어야 함.
- **초대**: 좌석이 있는 직원은 모두 초대함. 좌석 수를 넘기지 않으려면 invite link 말고 email로 초대함. 도메인을 인증하고 Restrict organization creation을 켜면 업무 메일로 개인 계정을 새로 만들 수 없음. 1주 뒤 대기 중인 초대를 다시 보내고 Analytics를 확인함. 90일마다 재검토하고, 데이터 처리 방식이 바뀌거나 새 시스템을 연결할 때도 재검토함.

**실전 팁**: 처음부터 완벽한 정책을 만들려고 하면 진행이 멈춤. 가장 필요한 팀이나 데이터 하나부터 짧게 쓰고 계속 고쳐나감. 금지 목록이 길면 경고문처럼 읽혀 직원들이 ask-first 절차를 쓰지 않게 됨. 50인 미만 조직은 대부분 1페이지면 충분함.

---

## Find funders and report on grants with Claude for Nonprofits

원문: https://academy.claude.com/tutorials/fundraising-with-claude-for-nonprofits
소요시간: 10분

**한 줄 요약**: data map과 voice guide를 먼저 만들어 두고, `/funder-and-grant-research`로 맞는 funder를 찾고 `/grant-reporting`으로 출처가 달린 보조금 보고서를 작성하는 방법.

**핵심 내용**
- 영상 사례: Cedar Row의 Nadia가 보조금 공고 두 개 중 자격 요건 4개를 모두 충족하는 Wrenfield를 선택함. 파일에 없던 숫자(내년 예상 아동 수)는 Claude가 추측하지 않고 질문함. letter of inquiry는 200단어 제한에 맞춰 작성됨. award letter로 마감 계획을 세우고 Google Calendar에 마감 2주 전 알림을 등록함. 마지막으로 아무것도 요청하지 않는 감사 메일을 씀.
- **Set up once 1, `/where-things-live`**: 11가지 기록 종류를 3개씩 질문함. 도구와 장소 이름만 저장하고, 지도를 보여준 뒤 확인을 받아야 memory에 저장함. 예시 prompt: `I want to stop explaining where our records are in every chat. Can you ask me about each kind of record and put my answers in a map? Show me the map before you save it.`
- **Set up once 2, `/org-voice-guide`**: 과거 글 3~5개로 호칭("neighbor"), 문장 길이, 맺음말을 정리함. Claude가 직접 제안한 규칙은 따로 표시함. 샘플 글을 보고 사용자가 "어색한 한 줄"을 지적하면 그 피드백이 새 규칙으로 추가됨.
- **`/funder-and-grant-research`**: 문서를 먼저 읽은 뒤 웹 검색함. 기존 funder는 제외하고 적합도 순으로 표를 만들며 금액과 마감일을 함께 보여줌. funder 웹사이트를 출처로 인용하고, 확인하지 못한 마감이나 금액은 따로 표시함. "fit은 Claude의 판단일 뿐 자격 판정이 아님"이라고 명시함.
- **`/grant-reporting`**: funder 양식 그대로 목표별 성과와 예산 항목별 지출을 비교함. 모든 수치에 출처를 달고, 계산한 값(예: 61/88=69.3%)은 계산 과정을 보여줌. 빠진 정보는 [BLANK n]으로 남기고 질문 목록을 줌.
- **그 밖의 작업**: 자격 요건을 Met / Not met / Can't tell yet으로 평가, LOI나 proposal 작성, funder 통화 브리핑과 후속 조치, 감사 편지, 연말 모금 호소문(당사자가 동의한 이야기만 사용).
- Plugin은 대부분의 비영리 플랜에 자동 설치됨. 보이지 않으면 관리자에게 요청.

**실전 팁**
- 보내기 전에 세 가지를 확인함. 주장마다 출처가 있는가, 빈칸이 표시돼 있는가, 내가 주지 않은 사실이 있는가. 이 확인법은 이사회 보고나 채용 공고 등 어떤 초안에도 쓸 수 있음.
- funder 마감일은 웹사이트에서 직접 다시 확인함. 목표에 미달했거나 예산을 초과했다면 제출 전에 program officer와 먼저 상의함.
- Cowork 작업 중 내 컴퓨터에서만 실행되는 작업은 memory에 저장되지 않을 수 있음.

---

## Getting started with Claude for nonprofits

원문: https://academy.claude.com/tutorials/getting-started-with-claude-for-nonprofits
소요시간: 3분

**한 줄 요약**: 비영리 요금제를 쓰는 방법, 자격 요건, 비영리 전용 connector, FAQ와 문제 해결 정리.

**핵심 내용**
- Team/Enterprise 플랜에서 비영리 할인 가격으로 제공됨. 일반 플랜과 같은 모델을 쓰며, 150명 미만 팀은 최소 2석.
- **Goodstack**으로 비영리 인증. Team은 2~3분이면 끝남. Enterprise는 영업팀에 문의.
- 비영리 connector: **Benevity**(검증된 비영리 DB), **Blackbaud**(Raiser's Edge NXT 후원자/후원 데이터), **Candid**(비영리와 재단 프로필, 재무, 보조금 데이터). 그 밖에 Microsoft 365, Gmail, Google Drive, Asana, Slack, HubSpot.
- 자격 대상: 501(c)(3)과 해외의 동등한 단체, K-12 학교, 요건을 갖춘 의료기관. 제외 대상: 정부기관, 정치 캠페인, 고등교육기관, 의료 시스템(healthcare systems).
- 승인 후 30일 안에 인증에 쓴 이메일로 계정을 만들지 않으면 다시 신청해야 함. 할인은 비영리 지위가 유지되는 동안 계속됨. 이미 정가로 쓰고 있다면 Owner가 인증 이메일로 로그인해 비영리 가격을 직접 적용해야 함.
- 기본적으로 Team/Enterprise 데이터는 학습에 쓰이지 않음. 면세 증명서를 support에 제출하면 환급받을 수 있음. 개인은 Pro($20/월)를 쓸 수 있음.
- use case 예시: 프로그램 설계와 평가, AI 정책 템플릿, 데이터 시각화, 보조금과 후원자 커뮤니케이션, 리서치.

**실전 팁**: 할인 링크가 안 되면 캐시를 지우거나 시크릿 창에서 다시 시도함. Team 옵션이 회색으로 비활성화돼 있으면 로그인한 계정과 admin 권한을 확인함. 팀원 이메일 도메인이 모두 같을 필요는 없음. AI fluency for nonprofits 강좌를 들으면 공유 가능한 badge를 받음.

---

## Hire and onboard a new team member with Claude

원문: https://academy.claude.com/tutorials/claude-for-nonprofits-in-action-people

**한 줄 요약**: HR 부서가 없는 단체에서 채용 공고 작성부터 입사 후 90일 계획, 사내 규정 질문 응답까지 Claude로 처리한 사례.

**핵심 내용**
- Harbor Road의 operations manager Marit은 채용 경험이 없음. "채용을 도와주고, 내가 더 정해야 할 것도 알려줘"라고 요청함.
- **job post builder skill**: Drive에서 2023년 채용 공고를 찾아 "업무가 그대로인지" 확인함. 모르는 부분은 [괄호]로 비워두고, 앞으로 정해야 할 결정(면접관, 일정)을 목록으로 줌.
- 면접 가이드와 screening rubric을 한 문서로 만듦. 모든 지원자를 같은 5개 역량으로 평가하고, 같은 질문을 같은 순서로 물음. 최종 결정권자와 면접 통과 점수는 사람이 정함.
- **new hire onboarding skill**: 적용 규칙을 확인하는 질문 2개를 먼저 하고, Ohio 채용 서류와 입사 전 준비 체크리스트로 시작하는 90일 계획을 만듦. staff list, 직원 handbook, 채용 공고를 바탕으로 하며 환영 메시지 초안도 씀.
- **HR policy lookup skill**: "후원자가 준 기프트카드를 가져도 되나?"라는 질문에 handbook을 근거로 "안 됨"이라고 답함. 해당 섹션을 알려주고 카드를 어떻게 처리해야 하는지도 안내함.

**실전 팁**: 판단과 결정은 사람에게 남기고, 답변은 조직 자체 규정에서 가져오게 하기.

---

## Plan a year-end campaign with Claude

원문: https://academy.claude.com/tutorials/claude-for-nonprofits-in-action-marketing

**한 줄 요약**: 마케팅 인력 없이 주 5시간으로 연말 캠페인을 기획, 작성, 검토하고 이사회 보고까지 마친 사례.

**핵심 내용**
- **campaign planning skill**: 추측이 아니라 단체의 실제 숫자로 계획함. 파일에 없는 정보(가용 시간, 예산)는 질문함. 작년 annual report를 출발점으로 삼을지 확인함. 작년의 일회성 큰 후원을 빼고 실제 목표 차이를 계산함. 매주 5시간에 맞춘 계획을 편집 가능한 문서로 만들고 memory에 저장함.
- **donor and funder relations skill**: 수혜 가정 엄마 Renee의 이야기는 본인 동의를 먼저 확인한 뒤에만 사용함. 부모가 동의했더라도 아들의 이름, 나이, 학교는 빼서 아동이 식별되지 않게 함. 글은 단체의 어투로 씀.
- **content review skill**: "보내도 되나?"라는 질문에 아직 안 된다고 답함. 94%라는 수치는 출처를 찾을 수 없고, "100% tax deductible"은 회계사 확인이 필요하다며 더 안전한 표현을 제안함.
- **deck planning skill**: 캠페인 결과($61,400)로 5장짜리 이사회 deck을 기획함. 파일이 뒷받침하는 내용만 쓰고, 근거가 없는 부분은 [괄호]로 표시함. 편집 가능한 slides로 만들고 발표 전에 채워야 할 항목을 목록으로 줌.

**실전 팁**: 발송 전에 content review를 한 번 거치게 하면 근거 없는 수치나 법적으로 민감한 표현을 미리 걸러낼 수 있음.

---

## Teach Claude where your nonprofit keeps everything

원문: https://academy.claude.com/tutorials/claude-for-nonprofits-in-action-getting-started

**한 줄 요약**: 어디에 무엇이 있는지 한 번만 알려두면 이후 모든 작업이 바로 시작되는 사례. 어느 조직에나 적용됨.

**핵심 내용**
- Cedar Row Youth Club에서 6년째 operations를 맡아온 Nadia는 "모든 걸 아는 사람"임. 첫 단계로 Claude가 자신이 아는 것을 알게 하고 싶어 함.
- **where-things-live skill**: 기록 종류별 위치를 클릭으로 답함(후원자 → Salesforce, 보조금 → Airtable, 그 밖에 재무, 프로그램, 이사회, 일상 업무). 몇 차례 짧게 문답하면 2분 안에 끝남.
- 아직 연결되지 않은 Salesforce는 대화창에서 바로 연결함(본인 로그인, 본인 권한만 사용).
- memory를 켜두면 지도가 저장됨. 어떤 도구에 무엇이 있는지만 기록하고 사람, 금액, 기록 내용은 저장하지 않음.
- 몇 주 뒤 보조금 보고서를 요청하자 **grant reporting skill**이 지도를 보고 Airtable과 Google Drive로 바로 감. 대화창 옆 문서에 초안이 만들어지며, Nadia가 처리할 항목과 목표 대비 결과가 정리됨.

**실전 팁**: 검색에 쓰는 시간이 줄어 답이 빨라지고 사용량도 덜 듦.

---

## Using the Benevity connector in Claude

원문: https://academy.claude.com/tutorials/using-the-benevity-connector-in-claude
소요시간: 9분

**한 줄 요약**: Benevity의 검증된 비영리 DB를 cause, 지역, 키워드로 검색해 단체를 찾고 조사하는 connector.

**핵심 내용**
- 제공 기능: 검증된 비영리 DB, 사명, 프로그램, 활동 지역이 담긴 프로필, 국내외 키워드 검색, 검증된 웹사이트 링크.
- 모든 Claude 플랜에서 무료로 쓸 수 있고 Benevity 계정이 필요 없음.
- 설정: Owner는 Organization settings > Connectors > Add에서 Benevity를 찾아 팀에 추가함. 개인은 connectors directory에서 연결함.
- 예시 prompt: `Find nonprofits working on ocean conservation in the Pacific Northwest` / `What community organizations serve homeless populations in Denver?` / `Tell me about the mission and programs of [organization name]` / `Find verified nonprofits focused on STEM education for workplace giving programs`
- 조사 전용이라 기부는 해당 단체 웹사이트에서 해야 함. 데이터는 캐시를 쓰며 정기적으로 갱신됨. 해외 단체도 포함됨.

---

## Using the Blackbaud connector in Claude

원문: https://academy.claude.com/tutorials/using-the-blackbaud-connector-in-claude
소요시간: 10분

**한 줄 요약**: Raiser's Edge NXT의 후원자, 후원 내역, 행사 데이터를 자연어로 조회하고 맞춤형 감사 편지를 쓰는 connector.

**핵심 내용**
- 기능: constituent 프로필과 이름 검색(부분 이름 포함), 행사 검색(날짜, 장소, 모금액), 후원 기록(금액, 날짜, 캠페인), 커뮤니케이션 초안, 실시간 데이터.
- 설정은 3단계: (1) Blackbaud Marketplace admin이 Claude for Blackbaud 앱을 연결하고 scope 승인 → (2) Owner가 connectors directory에서 팀에 연결 → (3) 개인이 Blackbaud ID로 로그인하고 권한 부여하면 "Connected"로 표시됨.
- 예시 prompt: `Show me the profile for Jane Smith, including her contact information and recent donations.` (후원자 미팅 준비)
- `What are the details of John Doe's donations over the past year? Include amounts, dates, and campaigns.` (1~3년 범위일 때 잘 동작함)
- `Find any events titled 'Annual Gala' and show details including attendance and funds raised.`
- `Draft a personalized thank-you email to Sarah Johnson for her recent $500 donation to the Building Fund campaign.`
- `Find all constituents named Williams in our database.` (가족 구성원 찾기)

**실전 팁**: 정확히 조회하려면 전체 이름을 쓰기. 후원 내역은 기간을 지정하기. 동료에게 묻듯 자연스럽게 묻고 여러 요청을 묶어도 됨. 민감한 후원자 데이터가 들어간 글은 반드시 검토 후 발송하기. Claude는 본인 Blackbaud 계정이 허용한 데이터에만 접근함.

---

## Using the Candid connector in Claude

원문: https://academy.claude.com/tutorials/using-the-candid-connector-in-claude
소요시간: 10분

**한 줄 요약**: Candid의 비영리와 재단 DB, 지식 베이스, Philanthropy Classification System으로 단체를 조사하고 보조금을 찾고 분야 동향을 분석하는 connector(beta).

**핵심 내용**
- 기능: 이름, 사명, 지역, 활동 분야, transparency seal, 리더십 다양성(여성, BIPOC, LGBTQ+, 장애인) 기준 검색. 대화에 나온 단체를 자동으로 Candid 프로필에 연결. 리서치 보고서, 교육 자료, 뉴스 등 지식 검색. 분류 체계 용어 찾기.
- 유료 플랜이면 기본 검색은 무료이고, 일부 고급 기능은 추가 인증이 필요함.
- 설정: Owner는 Admin settings > Connectors > Browse connectors > Candid > Add to your team. 개인은 Settings > Connectors에서 설정.
- 예시 prompt: `Find foundations in California that fund youth education programs.` / `What are the latest trends in climate philanthropy?` / `Find nonprofits working on food access in Seattle that are highly transparent.` / `I'm new to grant writing. What are best practices?`
- Transparency seal 등급: Platinum(영향 지표까지 포함) > Gold(재무, 인구통계) > Silver(프로그램 정보) > Bronze(기본 정보).
- 미국 단체(501(c)(3), 미국 재단) 커버리지가 가장 강함. 데이터는 IRS 신고 등을 바탕으로 정기 갱신됨. 공개 정보만 사용하고 사용자 개인정보는 Candid에 공유되지 않음.

**실전 팁**
- 지역은 구체적으로 지정하기(예: "Brooklyn, New York"). "Northeast"처럼 넓은 범위는 피함.
- 키워드보다 하는 일을 묘사하기(예: "organizations helping homeless youth find permanent housing").
- 필터를 조합하기(예: "Healthcare nonprofits in Texas with Platinum transparency seals"). 이어서 "Are there similar organizations in other states?"처럼 후속 질문하기.
- 단체를 못 찾으면 EIN, 다른 이름이나 약어로 검색하거나 검색 범위를 넓힘.
