---
tags: [claude, claude-academy, tutorial, finance]
source: https://academy.claude.com/products/claude/tutorials
date: 2026-12-20
---

# Claude for Financial Services 튜토리얼 정리

## 그룹 핵심 정리

- **Claude for Financial Services = Claude Enterprise + 금융 특화 기능**. MCP connector로 금융 데이터 제공사(Daloopa, S&P Global, FactSet 등)를 직접 연결하고, 자연어로 질의해 출처 인용(source citation)이 달린 답을 받는 구조임. 투자 자문이 아니라 리서치·분석용임.
- **커넥터 설정 방식은 거의 동일함**. Organization owner가 `Organization settings > Connectors > Add`로 팀에 추가하고, 개인은 connectors directory에서 연결 후 로그인함. 대부분 해당 제공사의 별도 구독/라이선스/API key가 필요함.
- **3단계 워크플로: Retrieve → Analyze → Create**. 데이터 소스에서 가져오고, 지표 계산·비교로 인사이트를 뽑고, Word 메모·PowerPoint·interactive artifact(대시보드)로 산출물을 만듦.
- **프롬프트 원칙: 구체적으로, 필요한 것만, 양은 작게**. 데이터 소스명, ticker, 정확한 지표명, 기간, 출력 형식을 명시함. 상세 분석은 3–5개사, 대규모 분석은 5–10개 묶음으로 나눔. 복잡한 분석은 먼저 plan을 받아 검토하고 단계별로 진행함.
- **먼저 "무슨 데이터에 접근 가능한지" 물어보기**. 예: "Can you retrieve segment data through Daloopa?" 회사마다 보고하는 KPI가 다르므로 가용성부터 확인함.
- **Skills와 Plugins로 반복 산출물을 구조화**. Comps, DCF, initiating coverage, strip profile, DD data pack, earnings update 6개 Skill이 있고, 오픈소스 financial services plugin(core + IB/ER/PE/fund admin/operations)으로 `/comps`, `/dcf`, `/ic-memo` 같은 명령을 쓸 수 있음.
- **결과물은 신입 애널리스트 초안처럼 검증**. 핵심 숫자를 원천 데이터까지 추적(trace)하고, 판단은 사람이 내림. PowerPoint는 복잡한 템플릿 지원이 제한적이고, 복잡한 Excel 수식은 수동 검토가 필요함.
- **딜/투자 논리별로 Projects를 나눠 관리**. 10-K, IR 자료, 모델을 업로드해 대화 간 맥락을 유지하고, 잘 된 프롬프트 시퀀스는 템플릿으로 저장해 재사용함.

### 데이터 커넥터 한눈에 보기

| Connector | 제공 데이터 | 대표 활용 |
|---|---|---|
| Daloopa | 3,500+ 상장사 SEC filing 기반 fundamentals·KPI, 대부분 10년+ 이력, 데이터마다 원문 링크 | 다수 기업 벤치마킹, 시계열/QoQ 분석, 실적 직후 비교 |
| S&P Global (Kensho, "S&P - Deterministic Retrieval") | 가격/시가총액/EV, 재무제표, 200+ 지표, segment, 공급망·고객 관계, 경쟁사 목록 | 기업 프로필, 변동성·drawdown, 경쟁사·공급망 분석 |
| FactSet ("FactSet AI-Ready Data") | 2006년 이후 글로벌 가격, 표준화 fundamentals, consensus·earnings surprise, M&A, 지분·내부자 거래, 경영진 정보 | 종합 equity research, M&A 트렌드, 어닝 서프라이즈, 지분 추적 |
| Morningstar | Fair value, economic moat, star rating, uncertainty rating, 애널리스트 리서치, 테마 리서치 | 저평가 스크리닝, 포트폴리오 점검, 리스크·ESG 리서치 |
| PitchBook Premium | 비상장사 850만+, 딜 280만+, 투자자 59.7만+, 펀드 15.4만+, cap table, 관계 데이터 | 비상장사 펀딩 이력, 경쟁 벤치마킹, 투자자 관계 매핑 |
| Moody's ("Moody's Credit MCP") | 신용등급·outlook, rating driver, scorecard, 리서치 라이브러리 | 신용 프로필, M&A DD, 포트폴리오 등급 모니터링, 거래상대방 리스크 |
| LSEG | FX spot/forward, 금리 커브, FX forward curve, ISIN 기반 채권 가격, 멀티에셋 | 환율·헤지 분석, 수익률 곡선, 채권 스프레드 비교 |
| Aiera | 어닝콜 transcript, SEC filing(10-K/10-Q/8-K), IR 자료, Third Bridge 전문가 인터뷰, 이벤트 캘린더 | 실적 직후 분석, 애널리스트 질문 추적, 8-K 모니터링 |
| MT Newswires | 45,000+ 종목 실시간 뉴스, 월 28,000+ 오리지널 기사, 멀티에셋 | 종목·포트폴리오 뉴스 모니터링, 섹터·매크로 뉴스 |
| Chronograph | 포트폴리오 모니터링: 엔티티 검색, exposure, NAV/Called/Distributed/IRR/MOIC 등 | PE/LP 포트폴리오 성과·집중도 분석 |
| Egnyte | 사내 문서 저장소(data room) 검색·요약·문서 Q&A, Egnyte AI Assistant/Agents | 계약 검토, DD 문서 분석, 정책 조회 |
| Databricks | 사내 데이터: Unity Catalog Functions, AI Search(vector), Genie(NL→SQL) | Exit readiness, 신규 딜 밸류에이션, covenant 리스크 분석 |

---

## Claude for financial services overview

원문: https://academy.claude.com/tutorials/claude-for-financial-services-overview
소요시간: 4 min

**한 줄 요약**
금융 전문가를 위한 Claude의 대상 사용자, 핵심 기능(데이터 연동, 문서 생성), 대표 use case, 제약사항을 개괄하는 소개 글.

**핵심 내용**
- 대상: PE·헤지펀드 투자 애널리스트, corporate finance 팀, IB 애널리스트, PM·자산운용사. 대량의 금융 정보를 처리해 분석 산출물을 만드는 사용자에게 가장 적합함.
- 데이터 연동: Connectors로 Daloopa(3,500+ 상장사 SEC filing·재무제표·KPI), Morningstar(fair value, economic moat 등)에 직접 연결해 플랫폼 전환 없이 분석에 활용.
- Excel: DCF·LBO·comps 모델 구축, 수식 생성, 기존 모델 분석, 복잡한 모델의 가정 검증용 단순 모델 생성, CIM·PIB·data pack PDF에서 데이터 추출.
- Word: 투자 메모, 위원회 자료, DD 보고서, 시장 리서치 요약, 포트폴리오 업데이트 레터. PowerPoint: 투자위원회·이사회용 덱, PDF/Word를 PPT로 변환.
- 한 요청에서 여러 문서 처리 가능하여 data room 분석, 다수 파일에서 지표 추출, 소스 간 종합이 가능함.
- Use case: Due diligence(수백 개 문서에서 핵심 조건·리스크 식별), financial modeling(DCF 프레임, 성장 시나리오, 수식 오류 점검), investment memo(사내 템플릿 준수), market research(어닝콜·SEC filing·리포트 종합).

**실전 팁**
- 딜이나 투자 논리별로 Project를 따로 만들고, 10-K·IR 자료·모델을 업로드하며, 분석 단계별 공간과 명확한 naming convention을 유지할 것.
- 제약: PowerPoint는 복잡한 템플릿·서식 지원이 제한적, 복잡한 Excel 수식은 수동 검토 필요, 대용량 파일이나 다수 문서는 입력 한도를 넘을 수 있음.

---

## Financial analysis workflows with Claude

원문: https://academy.claude.com/tutorials/financial-analysis-workflows-with-claude
소요시간: 7 min

**한 줄 요약**
Retrieve → Analyze → Create 3단계로 투자 메모, 경쟁 분석 PPT, 포트폴리오 대시보드를 만드는 세 가지 end-to-end 예시.

**핵심 내용**
- 3단계 접근: Retrieve(Daloopa·S&P Global 등에서 데이터 수집, 제공사별 구독/API key 필요할 수 있음) → Analyze(추세·지표 계산·비교) → Create(메모, PPT, 모델, interactive dashboard).
- 사전 준비: 분석용 Project를 만들고 이전 분석이나 style guide 같은 참고 문서를 업로드.
- Workflow 1 (Microsoft 투자 메모): Daloopa로 최근 12분기 매출·영업이익률·FCF·segment 매출 수집 → S&P Global로 경쟁사 성장률·마진, 주요 고객·파트너 수집 → 클라우드 성장 vs 전체 성장, FCF conversion, 고객 집중 리스크 분석 → "2-page investment memo… Format as a Word document."
- Workflow 2 (SaaS 경쟁 분석): S&P Global로 CRM·NOW·DOCU의 시가총액, P/E, 매출 성장, EBITDA 마진 + 8분기 매출 → 성장·마진 순위, PEG 계산, 마진 하락 기업 표시 → 6장 PowerPoint(타이틀, 시장 개요, 비교표, 성장 차트, 밸류에이션, 추천).
- Workflow 3 (포트폴리오 리뷰): FactSet으로 MSFT·AAPL의 기간별 total return, 52주 고저, 실적·성장률, forward P/E, consensus rating, earnings surprise → 가중평균 수익률, NASDAQ-100 대비, 5년 평균 대비 forward P/E 분석 → position card, waterfall chart, scatter plot, drill-down이 있는 interactive artifact 생성.
- Artifact는 조직 내 공유 가능하여 이해관계자가 직접 데이터를 탐색할 수 있음.

**실전 팁**
- 초기 결과에 따라 후속 분석을 추가 요청할 것(예: 마진 확대가 회사 고유 현상인지 업계 전반인지 peer와 비교).
- PowerPoint는 복잡한 서식·사내 템플릿 제약이 있어 최종 서식은 수동 적용이 필요할 수 있음.
- 작은 데이터셋으로 먼저 테스트한 뒤 확장하고, 성공한 프롬프트 시퀀스는 반복 분석용 템플릿으로 저장할 것.

---

## Getting Started with Claude for Financial Services

원문: https://academy.claude.com/tutorials/getting-started-with-claude-for-financial-services
소요시간: 2 min

**한 줄 요약**
Claude for Financial Services가 무엇이고, 어떻게 도입하며, 어떤 지원이 제공되는지 짧게 소개하는 글.

**핵심 내용**
- Claude Enterprise에 금융 분석 특화 기능을 더한 솔루션으로, 여러 브라우저 탭을 오가는 수작업 데이터 수집을 줄이고 출처 검증을 개선함.
- MCP connector로 자연어 질의 후 출처 인용이 달린 답을 받음. 예시 제공사: Daloopa(SEC filing 기반 fundamentals·KPI), S&P Global(Capital IQ Financials, 어닝콜 transcript 등).
- 도입 요건: Claude for Financial Services 계약(Sales 팀 또는 AWS Marketplace)과 데이터 제공사의 유효한 라이선스.
- Use case: DD·리서치(딜 분석을 수주에서 수일로), benchmarking, financial modeling(audit trail 유지), portfolio management, investment memo 작성.
- 지원: 6주 구현 프로그램과 FSI 특화 교육, MCP server 설정 기술 지원, best practice 가이드, 지속적 통합 관리 지원.
- 리서치·분석용이며 투자 자문(investment advice)이 아님.

---

## Install financial services plugins for Claude

원문: https://academy.claude.com/tutorials/install-financial-services-plugins-for-cowork
소요시간: 3 min

**한 줄 요약**
Anthropic의 오픈소스 financial services plugin을 marketplace로 추가하고 설치·커스터마이즈하는 방법.

**핵심 내용**
- 구성: Financial analysis(core: comps, DCF, LBO, 3-statement, 공유 MCP connector 포함, 가장 먼저 추가), Investment banking(CIM, teaser, process letter, buyer list, merger model, strip profile), Equity research(earnings update, initiating coverage, catalyst 추적, 아이디어 스크리닝), Private equity(딜 소싱·스크리닝, DD 체크리스트, IC memo, 포트폴리오 KPI), Fund administration(GL 대사, break 추적, accrual·roll-forward, variance commentary, NAV tie-out), Operations(KYC 문서를 rules grid로 점검). LSEG·S&P Global의 partner plugin도 포함됨.
- Marketplace 추가: Plugins 페이지에서 `Add > Add marketplace` → `Browse Anthropic sources` → Financial Services 옆 `Add` → `Done`. Team/Enterprise 플랜은 admin이 Organization settings에서 조직 전체에 추가함.
- Plugin 추가: core(financial analysis)를 먼저, 이후 업무에 맞는 add-on 추가. connector가 있으면 요청 시 연결. 추가 후 자동 활성화되고, 관련 상황에서 Skill이 적용되거나 "/" 또는 "+"로 수동 호출 가능.
- 주요 Skill: `/comps [company]`, `/dcf [company]`, `/earnings [company] [quarter]`, `/one-pager [company]`, `/ic-memo [project name]`, `/source [criteria]`.
- Core plugin의 connector: Daloopa, Morningstar, S&P Global, FactSet, Moody's, MT Newswires, Aiera, LSEG, PitchBook, Chronograph, Egnyte(제공사별 구독/API key 필요할 수 있음).
- 커스터마이즈: 사내 용어·프로세스·서식 기준을 skill 파일에 추가, MCP connector 교체/추가, 워크플로 지시 수정, `/ppt-template`으로 사내 브랜드 PPT 레이아웃 학습. Claude가 수정하면 file card로 보여주고 `Save plugin`으로 저장.

**실전 팁**
- Plugin은 파일 기반이며 skill에 `scripts/` 폴더로 Python/JavaScript/Bash 스크립트를 넣을 수 있음. 코드 없이도 커스터마이즈 가능하고, Claude와 Claude Code 양쪽에서 동작함.
- AI가 만든 금융 분석은 의사결정에 쓰기 전 반드시 자격 있는 전문가가 검토해야 함.

---

## Prompting strategies for financial analysis

원문: https://academy.claude.com/tutorials/prompting-strategies-for-financial-analysis
소요시간: 15 min

**한 줄 요약**
금융 분석에서 명확성, 구체성, 데이터 양 관리, 단계적 접근으로 좋은 결과를 얻는 프롬프트 작성법.

**핵심 내용**
- 데이터 가용성 먼저 확인: "What S&P Global financial data can you access through Kensho?", "Can you retrieve segment data through Daloopa?"
- 구체적으로: "Analyze Microsoft"(나쁨) 대신 "Using Daloopa, retrieve Microsoft's (MSFT) revenue, operating margin, and free cash flow for Q1 2023 through Q4 2024, then calculate year-over-year growth rates"처럼 데이터 소스, ticker, 지표, 기간, 계산, 출력 형식을 명시.
- 필요한 것만: "Pull all financial data for Tesla, Ford, and GM" 대신 "automotive revenue and gross margins for the last 4 quarters"처럼 분석 목적에 맞는 지표만 요청.
- 데이터 양 통제: S&P 500 전체 이력 요청은 실패하기 쉬움. 상세 분석은 3–5개사, 재무제표 전체가 아닌 특정 line item, 필요한 기간만 요청.
- Plan 먼저: "Create a plan for valuing Netflix (NFLX) using DCF methodology. List the data you'll need, calculations you'll perform, and assumptions you'll make. Let me review before you proceed."
- 단계별·점진적: "First, pull their P/E ratios. Show me the results before proceeding." / Amazon segment 매출 확인 → AWS 성장률 → Azure와 비교 순으로 쌓아가기.
- 흔한 문제 해결: 데이터 부재는 먼저 가용성 질문으로, 50개 이상 기업은 5–10개 그룹으로 나누기(예: industrial REIT 5개 먼저), 모호한 표현("good value stocks")은 정량 기준("P/E below 15, positive free cash flow, and revenue growth above 5%")으로.

**실전 팁**
- 최종 목표를 먼저 밝히고, 용어를 일관되게 쓰고, 작은 테스트 요청부터 시작할 것.
- 데이터 소스(Daloopa, Kensho/S&P Global)를 프롬프트에 명시하고, 최신 vs 특정 과거 시점 등 data freshness를 지정할 것.
- 출력 형식(table, bullet, narrative)을 지정하고, 정확도가 중요하면 source citation을 요청할 것. 반복 분석은 재사용 가능한 프롬프트 구조를 만들 것.

---

## Six skills for financial service professionals

원문: https://academy.claude.com/tutorials/claude-for-financial-services-skills
소요시간: 5 min

**한 줄 요약**
Comps, DCF, initiating coverage, strip profile, DD data pack, earnings analysis 6개 금융 특화 Skill의 기능, 추천 데이터 소스, 산출물, 사용법.

**핵심 내용**
- Research preview이며 waitlist에 등록한 Claude for Financial Services 사용자에게만 제공됨. Enterprise 플랜은 account manager에게 문의하면 우선 접근 가능.
- 사전 조건: Enterprise owner가 Organization settings에서 code execution과 Skills를 모두 켜야 함("Skills" 검색). "Create and edit files"(code execution and file creation)가 켜져 있어야 하며 Skills는 sandbox 환경에서 실행됨.
- Comps analysis: public/private peer 벤치마킹 표(live data로 자동 갱신). 데이터: FactSet/CapIQ/Daloopa, PitchBook(비상장·M&A). 산출물: Excel 표 + peer 선정 근거 문서.
- DCF modeling: WACC, scenario toggle, sensitivity table 포함. 데이터: fundamentals, FactSet consensus, broker research. 산출물: Excel DCF, 민감도 분석, 밸류에이션 범위 요약.
- Initiating coverage: 사업모델·경쟁 포지션·재무 분석. 데이터: 웹 검색, EDGAR, fundamentals, Aiera transcript. 산출물: 투자의견·목표주가 리포트, 재무모델, IC용 요약 프레젠테이션.
- Strip profile: pitch book·buyer list용 1–2쪽 기업 요약(FactSet/CapIQ/Daloopa, PitchBook).
- DD data pack: CIM 등 data room 문서(SharePoint, Egnyte)를 재무·고객 목록·계약 조건이 담긴 표준화 Excel data pack으로 정리.
- Earnings analysis: 커버리지 기업의 beat/miss, 핵심 지표, 추정치 업데이트, thesis 수정을 담은 8–12쪽(3,000–5,000단어) 리포트(Aiera, Daloopa, FactSet/CapIQ).

**실전 팁**
- Skill은 요청에 맞으면 자동 적용되지만("Create a DCF model for Company XYZ"), 확실히 쓰려면 "please use DCF skill"처럼 명시할 것.
- 시작 전에 좋은 산출물의 기준(형식·내용)을 정해 두면 결과를 반응이 아니라 평가할 수 있음.
- 연습: 잘 아는 회사로 "Build a comps analysis for [company] with five public peers… Please use the comps analysis skill." 결과는 신입 애널리스트 초안처럼 검토하고, multiple 2–3개를 fundamentals까지 추적하고, peer 선정 근거를 내 기준과 비교한 뒤 수정 요청할 것.
- 여러 Skill을 조합할 것(예: initiating coverage로 리서치 후 DCF로 밸류에이션). 산출물이 기존 워크플로에 맞아야 하면 같은 프롬프트에 skill명과 형식을 함께 지정할 것.

---

## Using Aiera for earnings intelligence and market analysis

원문: https://academy.claude.com/tutorials/using-aiera-for-earnings-intelligence-and-market-analysis
소요시간: 15 min

**한 줄 요약**
Aiera connector로 어닝콜 transcript, SEC filing, IR 자료, Third Bridge 전문가 인터뷰에 접근해 실적·이벤트 기반 분석을 하는 방법.

**핵심 내용**
- 제공: 어닝콜 전문(경영진 발표, Q&A, 애널리스트 질문), 10-K/10-Q/8-K 검색, 보도자료·IR 자료, Third Bridge 전문가 인터뷰, watchlist·지수·섹터별 이벤트 캘린더, 모든 인사이트에 원문 링크.
- 설정: 활성 Aiera 구독 필요. Owner는 `Organization settings > Connectors`에서 Aiera 추가, 개인은 connectors directory에서 연결 후 Aiera dashboard 계정으로 로그인.
- 예시: "Pull the transcript from Netflix's most recent earnings call and summarize: (1) revenue and subscriber growth… (4) any forward guidance provided." (실적 발표 후 24–48시간 내 가장 유용)
- 기타 활용: 최근 3분기 Microsoft 애널리스트 질문의 반복 테마, Amazon capex·AWS 투자 발언의 톤 변화, S&P 500의 "AI" 언급 섹터 분석, 향후 2주 기술주 어닝콜 일정, watchlist 8-K 모니터링, 반도체 관련 Third Bridge 인터뷰.

**실전 팁**
- Bloomberg ticker 형식(NFLX US, AAPL US) 사용, 날짜 범위와 이벤트 유형(earnings call vs conference) 지정.
- 메타데이터만 필요하면 `include_transcripts=false`로 속도 향상, 대량 결과는 작은 page size로 테스트.
- 애널리스트 질문은 2–4분기, 경영진 발언 패턴은 3–6분기를 보면 좋음.

---

## Using Chronograph for portfolio monitoring

원문: https://academy.claude.com/tutorials/using-chronograph-for-portfolio-monitoring
소요시간: 10 min

**한 줄 요약**
Chronograph connector로 포트폴리오 exposure, commitment history, IRR·MOIC 등 성과 지표를 조회·계산하는 방법.

**핵심 내용**
- 제공: 기업·펀드·그룹·GP 엔티티 검색, 엔티티 상세, 투자 상태(Invested/Realized/Unrealized)별 top exposure, commitment history의 NAV·Called·Distributed·Unfunded·Net IRR·Net MOIC·Commitment Amount 집계, 개별 투자 metric calculator, Chronograph help center 검색.
- 설정: Chronograph 계정 필요. Owner가 Connectors에서 추가, 개인은 connectors directory에서 연결 후 Chronograph 계정으로 로그인.
- 예시: "Show me my portfolio's overall performance metrics including Net IRR, Net MOIC, and total commitments across all investments." / "What are my top 10 company exposures by unrealized value?"

**실전 팁**
- Metric 계산 전 Investment Metrics Calculator를 `query: {help: true}`로 먼저 호출해 가능한 옵션과 파라미터를 확인할 것.
- 상태 필터(Invested/Realized/Unrealized)로 포트폴리오 구간을 나눠 분석할 것.
- 제약: custom field나 Primary Metric Type label이 필요한 metric은 현재 접근 불가.

---

## Using Daloopa for financial analysis

원문: https://academy.claude.com/tutorials/using-daloopa-for-financial-analysis
소요시간: 15 min

**한 줄 요약**
Daloopa connector로 3,500+ 상장사의 filing 기반 재무 데이터와 기업별 KPI를 원문 링크와 함께 가져오는 방법.

**핵심 내용**
- 제공: ticker/회사명 검색(이름 변형 자동 매칭), 표준 재무제표 + 기업 고유 KPI(스트리밍 구독자 수, 반도체 wafer 출하량 등) 탐색, 대부분 10년+ 이력, 모든 값에 SEC filing/IR 자료 위치 하이퍼링크, 분기·연도 자유 조합, segment 매출 등 개별 line item.
- 설정: Daloopa에 MCP server 접근 문의. Owner가 Connectors에서 추가, 개인은 connectors directory에서 연결 후 로그인.
- 예시: "Using Daloopa, compare cash-on-cash returns for CAVA, SHAK, and CMG over the last 8 quarters…" / MSFT Q1 2023–Q1 2025 매출·총이익률 YoY / Microsoft Q4 2024를 직전·전년 분기와 segment별 비교 / Spotify 구독자·ARPU·콘텐츠 비용 KPI 탐색.

**실전 팁**
- 비교는 3–10개사, KPI는 한 번에 2–5개, 시계열은 4–24분기가 적당함.
- 낯선 회사는 넓게 metric을 탐색한 뒤 핵심 KPI로 좁힐 것.
- Daloopa는 실적 발표 후 업데이트되며 실시간 intraday 데이터는 없을 수 있음.

---

## Using Databricks for Data Analysis

원문: https://academy.claude.com/tutorials/using-databricks-for-data-analysis
소요시간: 15 min

**한 줄 요약**
Databricks connector로 사내 데이터(Unity Catalog Functions, AI Search, Genie)에 접근해 권한 범위 내에서 분석하는 방법.

**핵심 내용**
- 3대 구성요소: Unity Catalog Functions(사내 Python/SQL 함수, 예: 독자 스코어링·정규화 계산), AI Search(옛 Vector Search, 문서 의미 검색), Genie(자연어를 SQL로 변환).
- 권한 통제: 본인 Databricks 계정으로 로그인하면 Unity Catalog에서 본인이 권한을 가진 데이터·함수만 접근함.
- 설정: Functions Server, AI Search Server, Genie Agent Server를 각각 별도 connector로 추가. 사전에 workspace admin이 Previews 페이지에서 Managed MCP Servers를 켜고, IP 제한 시 Claude IP를 허용해야 함. Owner가 Connectors에서 custom 옵션(Web 선택) → workspace URL 입력 → 서버별 고유 이름(예: "Databricks UC", "Databricks Genie Agent") 지정. 인증은 OAuth. (connectors directory의 별도 Databricks Genie connector는 Genie One MCP server용)
- PE 예시 시나리오: `calculate_normalized_ebitda()`, `compute_portfolio_irr()`, `estimate_debt_capacity()` 함수와 `due_diligence_index`를 조합해 exit readiness 분석, 신규 딜(TechCorp) 밸류에이션·부채 여력, EBITDA 15–25% 하락 시 covenant breach 리스크 평가.

**실전 팁**
- "Analyze customers" 대신 "Show me our top 20 customers by…"처럼 구체적으로, 패턴 매칭에는 "find similar" 표현을 쓸 것.
- 표준 지표는 UC Function으로 만들어 계산 일관성을 확보하고, 복잡한 분석은 plan을 먼저 받아 검토할 것.

---

## Using Egnyte for data room management with Claude

원문: https://academy.claude.com/tutorials/using-egnyte-for-data-room-management-with-claude
소요시간: 15 min

**한 줄 요약**
Egnyte Remote MCP Server로 사내 문서를 검색·요약·질의하고 Egnyte AI Assistant/Agents를 활용하는 방법.

**핵심 내용**
- 제공: 기본/고급 검색(metadata, 날짜, 파일 유형, similarity), `ask_document`·`summarize_document`로 문서 Q&A·요약, 문서 전문 조회, `ask_ai_assistant`(파일/폴더 맥락 지정), Egnyte Agents 질의(Power User·Admin만), Egnyte 권한 준수.
- 사전 조건: 지원 플랜의 Egnyte 계정(일부 도구는 AI Add-On 필요), Claude.ai 또는 Claude Desktop, Egnyte domain과 계정.
- 설정: Owner가 Connectors에서 Egnyte 추가 → 연결 시 인증 페이지로 이동 → Egnyte domain 입력 후 로그인(OAuth 2.0) → 권한 부여. 개인은 connectors directory에서 연결.
- 활용: 계약서 조항 비교(종료 조건, liability cap), DD 폴더에서 TechCorp 재무·운영 리스크 요약, 사내 정책 조회, 고객별 Q4 2024 deliverable 요약.

**실전 팁**
- "Find the contract" 대신 "Search for PDF contracts in the Legal/Vendor folder from 2024"처럼 폴더 경로, 날짜, 파일 유형을 지정할 것.
- 대량 문서는 필터·metadata로 먼저 좁힌 뒤 분석하고, 복잡한 분석은 폴더 경로나 file ID를 제공할 것.

---

## Using FactSet for comprehensive financial research

원문: https://academy.claude.com/tutorials/using-factset-for-comprehensive-financial-research
소요시간: 15 min

**한 줄 요약**
FactSet AI-Ready Data connector로 가격, 표준화 fundamentals, 추정치, M&A, 지분, 경영진 데이터를 결합해 기관급 리서치를 하는 방법.

**핵심 내용**
- 제공: 2006년 이후 글로벌 주식·ADR·ETF 종가/OHLC/거래량/수익률(기업행위·배당 조정), 표준화 재무제표·segment·ratio, consensus·rating·earnings surprise, 상장/비상장 M&A, 공급망 관계(경쟁사·고객·공급사·파트너), 기관 보유·내부자 거래, 경영진·이사회·보수, 이벤트 캘린더.
- 설정: 연결 시 로그인 필요(접근은 FactSet 팀 문의). Owner가 Connectors에서 "FactSet AI-Ready Data" 추가, 개인은 directory에서 연결.
- 예시: AAPL 5년 total return, 분기 실적 YoY, consensus, 내부자 거래를 MSFT·GOOGL과 비교 / 최근 24개월 소프트웨어 섹터 $1B+ M&A와 활발한 인수자 / Netflix 8분기 EPS surprise와 발표 후 3일 주가 반응 / Tesla 상위 20개 기관 보유자와 $1M+ 내부자 거래 / NVIDIA 공급망 집중 리스크.

**실전 팁**
- 표준화 fundamentals 덕분에 회계 표시가 달라도 동일 기준 비교가 가능함.
- 지분 데이터는 분기 단위 lag, 내부자 거래는 filing 지연이 있으며, 관계·지분 데이터는 공시 기반이라 완전하지 않을 수 있음.
- 일별 가격은 날짜 범위로 양을 관리하고, 복잡한 분석은 일부 기업으로 시작할 것.

---

## Using LSEG for financial market data analysis

원문: https://academy.claude.com/tutorials/using-lseg-for-financial-market-data-analysis
소요시간: 15 min

**한 줄 요약**
LSEG connector로 FX, 금리 커브, 채권 가격 등 멀티에셋 시장 데이터와 계산 도구를 쓰는 방법.

**핵심 내용**
- 제공: FX spot, tenor별 FX forward rate·forward point, 금리 커브(LSEG 보유 커브 목록 포함), 지정 valuation date 기준 FX forward curve point, ISIN 기반 채권 가격·수익률·스프레드, 주식·채권·FX·원자재 등 멀티에셋.
- 설정: LSEG에 MCP server 접근 문의. Owner가 Connectors에서 추가, 개인은 directory에서 연결 후 로그인.
- 예시: USD/EUR spot과 3M·6M forward 및 forward point / USD SOFR swap curve 시각화 / ISIN FR0014012II5와 US91282CNT44 가격·스프레드 비교 / AUD/USD forward curve(AONIA·SOFR) / SOFR vs ESTR 커브 괴리 분석 / currency swap 가격 산정용 데이터.

**실전 팁**
- 통화쌍 표기(USD/EUR, GBP/USD), tenor(3M, 6M, 1Y), ISIN, valuation date를 명확히 지정할 것.
- 통화별 커브 관행(SOFR, ESTR, AONIA)을 이해하고, 해외 채권 비교 시 통화 환산에 유의할 것.

---

## Using Moody's for financial analysis

원문: https://academy.claude.com/tutorials/using-moodys-for-financial-analysis
소요시간: 15 min

**한 줄 요약**
Moody's Credit MCP로 신용등급, outlook, rating driver, scorecard, 리서치를 조합해 신용 리스크를 분석하는 방법.

**핵심 내용**
- 도구: `findEntity`(엔티티 검색, Moody's entity ID 획득), `getEntityRatings`(등급·outlook·일자), `getEntityRatingDrivers`(상향/하향 요인), `getEntityScorecard`(요인 가중치·평가 근거), `searchEntityDocuments`(리서치 라이브러리).
- 설정: OAuth 인증(Moody's 로그인 후 Claude로 복귀). Owner가 Connectors에서 "Moody's Credit MCP" 추가, 개인은 directory에서 연결.
- 활용 흐름: findEntity → ratings → drivers → scorecard → research 순. 예시로 XYZ Corp 신용 프로필과 downgrade 요인, ABC Manufacturing 인수 DD와 섹터 비교, 포트폴리오 등급 변화 모니터링, DEF Bank 거래상대방 리스크(자본 적정성, 자산 건전성, 유동성).

**실전 팁**
- "Apple" 대신 "Apple Inc. (AAPL)"처럼 식별자를 포함할 것.
- Rating driver로 향후 등급 변화 요인을 보고, 리서치 검색은 개별 기업뿐 아니라 섹터·테마로도 가능함(예: 재생에너지 섹터 신용 트렌드).
- 접근 범위는 본인 Moody's 구독 권한에 따름.

---

## Using Morningstar for investment research

원문: https://academy.claude.com/tutorials/using-morningstar-for-investment-research
소요시간: 15 min

**한 줄 요약**
Morningstar connector로 fair value, economic moat, star rating과 애널리스트·테마 리서치를 활용하는 방법.

**핵심 내용**
- 제공: 개별 종목 지표(fair value estimate, moat, star rating, 시가총액, EPS, NAV; 한 번에 한 종목씩 조회), 주식·ETF·채권·뮤추얼펀드 애널리스트 의견, 테마 리서치(투자전략, 지속가능 투자, 은퇴 설계, 시장 트렌드), 멀티에셋.
- 설정: MCP server 접근이 없으면 Morningstar에 문의. Owner가 Connectors에서 추가, 개인은 directory에서 연결 후 로그인.
- 예시: MSFT·AAPL·GOOGL·AMZN의 fair value 비율과 moat 비교 / 클린에너지 ETF 전망 / Apple fair value·moat·uncertainty rating과 리스크 / 보유 기술주 중 fair value 대비 할인 폭이 큰 종목 / Tesla 리스크 관점 분석 / ESG 전략 관점.

**실전 팁**
- Fair value는 투자 판단의 여러 입력 중 하나로만 쓰고, 장기 품질 평가에는 moat rating을 고려할 것.
- 종목별 개별 조회 구조라 대규모 포트폴리오는 핵심 포지션에 집중할 것. 리서치는 Morningstar의 분석 관점이며 실시간 시장 consensus가 아님.

---

## Using MT Newswires for real-Time financial news

원문: https://academy.claude.com/tutorials/using-mt-newswires-for-real-time-financial-news
소요시간: 15 min

**한 줄 요약**
MT Newswires connector로 실시간 멀티에셋 금융 뉴스를 받아 종목·포트폴리오·매크로 이벤트를 모니터링하는 방법.

**핵심 내용**
- 제공: 전 세계 45,000+ 종목의 실시간 뉴스, 기업별 공시·실적·중요 이벤트, 주식·채권·원자재·통화 뉴스, 월 28,000+ 오리지널 기사, 노이즈를 걸러낸 큐레이션 콘텐츠.
- 설정: MT Newswires에 MCP server 접근 문의. Owner가 Connectors에서 추가, 개인은 directory에서 연결 후 로그인.
- 예시: "What's the latest breaking news on Tesla (TSLA)? Focus on any news from the past 24 hours…" / AAPL·MSFT·GOOGL·AMZN·NVDA 포트폴리오 뉴스 / 반도체 섹터 뉴스 / Apple 실적 반응 요약 / Fed 정책·금리·물가 뉴스.

**실전 팁**
- 시간 범위(past hour/day/week)와 ticker를 지정하고, 다른 금융 데이터 connector와 조합해 분석할 것.

---

## Using PitchBook for investment research

원문: https://academy.claude.com/tutorials/using-pitchbook-for-investment-research
소요시간: 10 min

**한 줄 요약**
PitchBook Premium connector로 비상장 시장 데이터(기업, 딜, 투자자, 펀드, 관계)를 활용하는 방법.

**핵심 내용**
- 데이터 규모: 비상장사 850만+, 딜 280만+, 투자자 59.7만+, 펀드 15.4만+ (PitchBook 플랫폼의 일부 3rd-party 데이터는 제외).
- 제공: 기업·투자자·펀드·인물·LP·딜 검색(PBID), 기업 프로필·펀딩 이력·재무제표·팀·투자자, 투자자 AUM·포트폴리오·펀드·LP commitment, 딜 참여자·금액·밸류에이션·조건·cap table(지분율, liquidation preference), co-investor 등 관계 데이터.
- 설정: SSO 계정과 seat-based/unlimited/trial PitchBook 라이선스 필요. Owner가 Connectors에서 "PitchBook Premium" 추가, 개인은 directory에서 연결. 문제 시 support@pitchbook.com.
- 예시: Plaid 펀딩 현황(최근 라운드, 자금 용도, 대주·투자자, 뉴스) / healthtech wearables 기업 벤치마킹 / Instacart 투자자 → 상위 VC 포트폴리오 → 그 투자자들로 경쟁 지형 매핑.

**실전 팁**
- 프롬프트를 "Use PitchBook data to..."로 시작할 것.
- 마켓맵은 기업 → 핵심 투자자 → 포트폴리오 기업 → 네트워크 패턴 순의 multi-part 질문으로 구성할 것.
- PitchBook 데이터는 유일한 근거가 아닌 참고 자료로 쓸 것.

---

## Using S&P Global data for financial analysis

원문: https://academy.claude.com/tutorials/using-s-p-global-data-for-financial-analysis
소요시간: 15 min

**한 줄 요약**
Kensho LLM-ready API 기반 "S&P - Deterministic Retrieval" connector로 S&P Global의 시장·재무·관계 데이터를 분석하는 방법.

**핵심 내용**
- 제공: ticker/ISIN/CUSIP 기반 기업 정보, 일·주·월·연 OHLC·거래량·시가총액·EV(조정 가격), 연간/분기/LTM/YTD 재무제표, 200+ 지표(매출, EBITDA, R&D, debt-to-equity 등), segment·지역별 실적, 공급사·고객·파트너 관계, 경쟁사 목록(SEC filing, 자기 신고, 3rd-party), 결산월이 다른 기업 간 기간 정렬.
- 설정: S&P Global에 MCP server 접근 문의. Owner가 Connectors에서 "S&P - Deterministic Retrieval"(Kensho integration) 추가, 개인은 directory에서 연결.
- 예시: MSFT 종합 프로필(시가총액, EV, TTM 매출·마진, 지역별 매출, 경쟁사) / TSLA 5년 주간 가격으로 변동성·max drawdown·S&P 500 대비 / Apple 12분기 마진·R&D 비중과 rolling 4분기 평균 / Netflix 경쟁사 비교 / Amazon 8분기 segment 분석 / NVIDIA 공급망·고객 집중.

**실전 팁**
- 식별자 형식은 무엇이든 자동 변환됨. 시장 데이터와 fundamentals를 함께 요청하면 밸류에이션 맥락이 생김.
- 계절성 큰 기업은 LTM을 쓰고, latest reporting period 함수로 가용 기간을 확인할 것.
- Segment 가용성은 기업마다 다르며, 관계 데이터는 공시 기반이라 모든 파트너십을 포착하지 못할 수 있음. 경쟁사 source filter에 따라 관점이 다름(SEC filing은 회사 스스로 보는 위협).
