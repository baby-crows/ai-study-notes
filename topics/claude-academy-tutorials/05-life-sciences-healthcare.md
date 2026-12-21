---
tags: [claude, claude-academy, tutorial, life-sciences]
source: https://academy.claude.com/products/claude/tutorials
date: 2026-12-20
---

# Claude for Life Sciences & Healthcare — Skills · Connectors · Extensions

## 그룹 핵심 정리

- **세 가지 연결 방식**: (1) **Skill** = ZIP 업로드(Claude.ai) 또는 `~/.claude/skills/` / `/plugin install`(Claude Code), (2) **Connector** = 원격 MCP, Connectors 디렉터리에서 연결, (3) **Desktop Extension** = Claude Desktop App 전용 로컬 커넥터(10x Genomics, ToolUniverse).
- **Skill 사용 전제조건**: Settings에서 **Code execution**이 켜져 있어야 함. 조직은 Organization settings > Skills에서 skills와 code execution 스위치를 모두 켠 뒤 ZIP 업로드.
- **Connector 설정 패턴은 거의 동일**: 조직 Owner는 Organization settings > Connectors > Add, 개인은 디렉터리에서 Connect (+ 필요 시 해당 서비스 계정 인증). Claude Code에서는 같은 Claude 계정으로 `/login` → 재시작 → `/mcp`의 claude.ai 섹션에서 확인 (안 보이면 "Show unused connectors").
- **Healthcare 계열**(CMS Coverage, ICD-10, NPI Registry, Prior Auth Review)은 Claude Code에서 `anthropics/healthcare` 마켓플레이스 플러그인으로, **Life Sciences 샘플 스킬**은 `anthropics/life-sciences` 마켓플레이스로 설치.
- **"Sample skill"은 출발점**: Clinical Trial Protocol, Prior Auth Review 등은 README.md를 먼저 검토하고 조직 워크플로에 맞게 수정해서 쓰라고 명시. 결과는 사람이 검증해야 함(예: Prior Auth는 인간 리뷰어 검증 전제).
- **권한·출처 유지**: Benchling·Synapse·Medidata 등은 기존 접근 권한을 그대로 따르고, 대부분의 커넥터는 소스 인용/링크(DOI, NCT ID, PMID 등)와 함께 답을 줌.
- **소비자 건강 데이터(Function, HealthEx)**: 미국 Pro/Max/Ultra 사용자 대상, 명시적 동의 기반, 학습에 사용되지 않음, 의료 조언을 대체하지 않음. 최초 설정은 모바일 앱에서 불가.
- **데이터 한계 주의**: bioRxiv/medRxiv는 peer review 전, PubMed 전문은 PMC만, NPI 기록은 면허 증명이 아님, ICD-10 검색은 현재 회계연도 코드셋 기준, CMS Coverage는 Part B만(Part D·Medicare Advantage 제외).

| 이름 | 유형 | 제공 데이터·기능 | 대표 활용 |
|---|---|---|---|
| Clinical Trial Protocol Draft Generation | Skill (sample) | FDA 가이던스·OpenFDA·ClinicalTrials.gov 조사, 표본수 계산, FDA/NIH 템플릿 | Phase 2/3 IND·IDE 프로토콜 초안 |
| Instrument Data to Allotrope | Skill | 기기 원시 출력 → ASM JSON/평탄화 CSV, Python 파서 코드 생성 | LIMS·ELN·데이터레이크 연동 표준화 |
| Prior Auth Review | Skill (sample) | NPI·ICD-10·CMS Coverage·CPT 체크, 의학적 필요성 요약 | 보험사 사전승인 1차 검토 |
| Scientific Problem Selection | Skill | Fischbach et al., 2024 기반 문제 선정 워크플로 | 연구 주제 선정·리스크 평가·피벗 |
| scVI-Tools | Skill | scvi-tools/scVerse 딥러닝 단일세포 분석 모델 가이드 | 배치 통합, 세포 주석, 공간 deconvolution |
| single-cell-rna-qc | Skill | scverse 기반 MAD 필터링 QC, 시각화(.h5ad/.h5) | scRNA-seq 품질관리 |
| 10x Genomics | Extension | 10x Cloud에서 Cell Ranger 파이프라인 실행·모니터링 | 단일세포/공간 분석, 배치 처리 |
| Benchling | Connector | 실험·노트북·레지스트리·인벤토리 데이터 | 내부 데이터 + 문헌 교차 요약 |
| BioRender | Connector | 과학 figure 템플릿·아이콘, 내 파일, figure 초안 | 그랜트·논문·발표용 figure |
| bioRxiv / medRxiv | Connector | 프리프린트 검색·메타데이터·출판 추적·펀더 검색 | 최신 연구 모니터링 |
| ChEMBL | Connector | 화합물·타깃·생물활성(IC50 등)·MoA·ADMET | 신약 탐색, SAR, 리포지셔닝 |
| ClinicalTrials.gov | Connector | 60만+ 임상시험 검색·엔드포인트 분석·적격성 | 환자 모집, 경쟁 분석, 프로토콜 설계 |
| CMS Coverage | Connector | Medicare Part B NCD/LCD·billing article | 커버리지 확인, 코딩 컴플라이언스 |
| Function | Connector | 개인 Function 검사 결과·영양 플랜 | 개인 건강 요약 |
| HealthEx | Connector | 여러 의료기관의 개인 건강기록 통합 | 검사 결과 이해, 진료 준비 |
| ICD-10 | Connector | ICD-10-CM/PCS 코드 검색·검증·계층 | 의료 코딩·청구 검증 |
| Medidata | Connector | Site Ranking, Platform Help(Knowledge Hub) | 임상 사이트 선정, 제품 사용법 |
| NPI Registry | Connector | CMS NPPES 의료인/기관 조회·검증 | 의료인 자격 확인, 네트워크 구축 |
| Open Targets | Connector | 타깃-질병 연관성, GWAS, 안전성 데이터(GraphQL) | 타깃 발굴·우선순위화 |
| Owkin | Connector | Pathology Explorer: TCGA H&E 슬라이드 특징량 | 환자 층화, 생존분석 |
| PubMed | Connector | 4천만+ 인용, PMC 전문, ID 변환 | 문헌 검색·인용 검증 |
| Scholar Gateway (Wiley) | Connector | Wiley 2,000+ 저널 peer-reviewed 스니펫 | 인용 기반 문헌 리뷰 |
| Synapse.org | Connector | Synapse 데이터 검색·프로젝트 구조·메타데이터·provenance | 재사용 가능 데이터셋 탐색 |
| ToolUniverse | Extension | 600+ 과학 도구(UniProt, PDB, AlphaFold 등) | 멀티 DB 가설 탐색 워크플로 |

---

## Getting Started with Claude for Life Sciences

원문: https://academy.claude.com/tutorials/getting-started-with-claude-for-life-sciences
소요시간: 4 min

**한 줄 요약**
Claude for Life Sciences가 무엇이고, R&D·임상·규제 업무를 위한 커넥터와 도구에 어떻게 접근하는지 소개하는 입문 가이드.

**핵심 내용**
- R&D, clinical operations, regulatory affairs에서 쓰는 데이터 소스·도구·시스템에 Claude를 연결해 플랫폼 간 전환을 줄이고 제품 라이프사이클 전반의 인사이트를 제공.
- 접근: 개인은 Pro/Max/Ultra, 팀은 Team/Enterprise 플랜. Enterprise 문의는 Sales 팀.
- MCP 커넥터와 desktop extension으로 자연어 질의 + 출처 인용 응답 제공.
- 연구·발견: Benchling, 10x Genomics*, PubMed, Synapse.org, BioRender, Scholar Gateway, bioRxiv/medRxiv, ChEMBL, ToolUniverse*, Owkin, Open Targets. 임상·규제: Medidata, ClinicalTrials.gov. (*는 Claude Desktop App의 Desktop Extension)
- 그 외 Microsoft 365, Gmail, Google Drive, Box, Databricks, Slack 등 범용 커넥터와 custom connector도 추가 가능.
- 대표 활용: 다중 소스 데이터 분석·가설 생성, 인용 포함 문헌 종합, 프로토콜 최적화, 단일세포 데이터 처리(single-cell-rna-qc skill), 실험 설계 자동화, figure 해석·생성.

---

## How to use the Clinical Trial Protocol Draft Generation sample skill with Claude

원문: https://academy.claude.com/tutorials/how-to-use-the-clinical-trial-protocol-draft-generation-sample-skill-with-claude
소요시간: 4 min

**한 줄 요약**
신규 의료기기·임상시험용 의약품 자료를 받아 규제 가이드라인에 따라 Phase 2/3 임상시험 프로토콜 초안을 만드는 샘플 스킬.

**핵심 내용**
- 동작: FDA 가이던스 검색으로 분류·경로 결정 → OpenFDA·ClinicalTrials.gov에서 predicate device·유사 시험 검토 → 표본수 계산기로 treatment arm 결정 → FDA/NIH IND·IDE 공식 템플릿으로 전체 프로토콜 초안 작성.
- 대상: 제약·의료기기 회사의 regulatory affairs 담당자(코딩 없이 사용).
- Claude.ai: ZIP 다운로드 → 검토·수정 → (조직) Organization settings > Skills에서 skills/code execution 켜고 업로드, (개인) Skills > Add > 업로드.
- Claude Code: `/plugin marketplace add anthropics/life-sciences` → `/plugin install clinical-trial-protocol@life-sciences`

**실전 팁**
- 샘플 스킬이므로 사용 전에 README.md를 반드시 검토하고 조직 워크플로에 맞게 수정할 것.
- ClinicalTrials.gov 커넥터 문서에서도 이 스킬을 함께 참고하라고 안내함.

---

## How to use the Instrument Data to Allotrope Skill with Claude

원문: https://academy.claude.com/tutorials/how-to-use-the-instrument-data-to-allotrope-skill-with-claude
소요시간: 3 min

**한 줄 요약**
실험 기기의 원시 출력 파일(CSV, Excel, Txt 등)을 Allotrope Simple Model(ASM) JSON 또는 평탄화된 2D CSV로 변환하는 스킬.

**핵심 내용**
- 기기 유형 자동 감지, 가능하면 Benchling이 만든 `allotropy` 라이브러리로 파싱.
- 데이터 엔지니어가 프로덕션 파이프라인에서 재현할 수 있도록 내보내기 가능한 Python 파서 코드 생성.
- 대상: cell counter, plate reader, spectrophotometer 등 이질적인 출력을 LIMS·ELN·데이터레이크·규제 제출용으로 표준화해야 하는 lab scientist, data manager, informatics 팀.
- Claude Code: ZIP을 `~/.claude/skills/instrument-data-to-allotrope/`에 풀어 `SKILL.md` 위치 확인 → `/skills`로 목록 확인.

**실전 팁**
- Allotrope 표준 대신 자사 데이터 스키마나 출력 포맷을 쓰도록 스킬을 커스터마이즈하는 것도 고려하라고 안내.

---

## How to use the Prior Auth Review sample skill with Claude

원문: https://academy.claude.com/tutorials/how-to-use-the-prior-auth-review-sample-skill-with-claude-2ggy8
소요시간: 3 min

**한 줄 요약**
사전승인(prior authorization) 요청 문서 패킷을 읽고 초기 점검을 수행해 인간 리뷰어의 검증을 돕는 샘플 스킬.

**핵심 내용**
- 점검 항목: NPI Physician Registry, ICD-10 Lookup, CMS Coverage Database, CPT Codes.
- 임상 데이터를 추출해 의학적 필요성(medical necessity) 논거를 요약하고, 필수 서류가 모두 있는지 확인.
- 대상: 초기 권고까지의 시간을 크게 줄이려는 payer clinical reviewer.
- Claude Code: `/plugin marketplace add anthropics/healthcare` → `/plugin install prior-auth-review@healthcare`

**실전 팁**
- 결과는 인간 리뷰어가 검증하는 것을 전제로 함. README.md 검토 후 조직 워크플로에 맞게 수정해 사용.

---

## How to use the Scientific Problem Selection Skill with Claude

원문: https://academy.claude.com/tutorials/how-to-use-the-scientific-problem-selection-skill-with-claude
소요시간: 3 min

**한 줄 요약**
Fischbach et al., 2024를 바탕으로 아이디어 발상부터 프로젝트 실행까지 고임팩트 연구 문제를 고르도록 돕는 체계적 워크플로 스킬.

**핵심 내용**
- 구조화된 "intuition pumps"로 아이디어 생성 → assumption analysis로 리스크 평가 → 성공 지표 선택 → 파라미터 전략적 고정 → 역경 시 decision tree로 대응.
- 대상: 경력 단계·분야 무관한 과학자·엔지니어. 직관이나 즉흥적 멘토링에만 의존하지 않고 성공 가능성 대비 임팩트를 평가하고 피벗을 결정.
- End-to-end 협업자로도, 특정 단계 하나만으로도 사용 가능.
- Claude Code: `/plugin marketplace add anthropics/life-sciences` → `/plugin install scientific-problem-selection@life-sciences`

---

## How to use the scVI-Tools bioinformatics skill bundle with Claude

원문: https://academy.claude.com/tutorials/how-to-use-the-scvi-tools-bioinformatics-skill-bundle-with-claude
소요시간: 3 min

**한 줄 요약**
scvi-tools와 scVerse 생태계의 딥러닝 기반 단일세포 분석을 단계별 워크플로·파라미터 튜닝·트러블슈팅과 함께 제공하는 스킬.

**핵심 내용**
- 커버 범위: batch integration(scVI, scArches), cell type annotation(SCANVI, CellAssign), spatial deconvolution(DestVI, Tangram, cell2location, Stereoscope), chromatin accessibility(PeakVI, scBasset), multimodal(TotalVI for CITE-seq, MultiVI for RNA+ATAC), perturbation(contrastiveVI).
- 대상: 방대한 문서를 읽지 않고 scvi-tools를 쓰려는 단일세포(공간·후성유전·scRNA) 연구자. 특히 multi-batch, CITE-seq/multiome, spatial, scATAC-seq에서 모델 선택·튜닝 가이드가 필요한 경우.
- Claude Code: ZIP을 `~/.claude/skills/scvi-tools/`에 풀고 `/skills`로 확인. Claude.ai는 ZIP 업로드.

---

## How to use the single-cell-rna-qc skill with Claude

원문: https://academy.claude.com/tutorials/how-to-use-the-single-cell-rna-qc-skill-with-claude
소요시간: 3 min

**한 줄 요약**
scverse best practice에 따라 MAD 기반 필터링과 종합 시각화로 scRNA-seq 데이터 품질관리를 수행하는 스킬.

**핵심 내용**
- 입력: `.h5ad`, `.h5` 파일.
- 기능: 데이터 품질 빠른 평가, 저품질 세포 식별·필터링, 표준 QC 시각화 생성(코딩 없이).
- 대상: bioinformatician, computational biologist, single-cell genomics 연구자, data scientist.
- Claude Code: ZIP을 `~/.claude/skills/single-cell-rna-qc/`에 풀고 `/skills`로 확인. Claude.ai는 ZIP 업로드(code execution 필요).

---

## Using the 10x Genomics Extension in Claude

원문: https://academy.claude.com/tutorials/using-the-10x-genomics-extension-in-claude
소요시간: 3 min

**한 줄 요약**
단일세포·공간 분석을 대화형 워크플로로 바꿔주는 Claude Desktop App용 desktop extension.

**핵심 내용**
- 자연어로 데이터 업로드, Cell Ranger 파이프라인 구성·실행, 상태 모니터링, 결과 다운로드(10x Genomics Cloud에서 실행). gene expression, cell multiplexing, CRISPR screening 지원.
- 접근: 10x Cloud 계정(무료 생성 가능)만 있으면 사용 가능.
- 설치(개인): Desktop App > Settings > Extensions > Browse extensions > "10x Genomics Cloud" > Install → 10x Cloud 계정 인증.
- 조직: Organization settings > "Desktop extension allowlist" 확인. 스위치가 켜져 있으면 10x Genomics Cloud를 허용 목록에 추가(스위치 자체는 건드리지 말 것). 조직이 desktop extension을 차단하면 설치 불가.
- 활용: Cell Ranger count / multi(멀티플렉싱) 설정, 다중 샘플 배치 처리, 결과 모니터링·다운로드, QC 지표 해석.

---

## Using the Benchling connector in Claude

원문: https://academy.claude.com/tutorials/using-the-benchling-connector-in-claude
소요시간: 10 min

**한 줄 요약**
Benchling R&D 플랫폼 데이터(실험·노트북·구조화 레코드)를 기존 권한을 유지한 채 Claude에서 질의·요약하는 원격 커넥터.

**핵심 내용**
- 검색 범위: 실험 결과·스터디 데이터, 노트북 텍스트·첨부, 레지스트리·인벤토리·템플릿. 공개 문헌과 결합 가능. Benchling 권한 그대로 적용.
- 접근 조건: 테넌트에 Benchling Chat, V3 APIs, Benchling remote MCP가 활성화되어 있어야 함.
- 설정 시 Server URL `https://<tenant>.mcp.benchling.com/mcp` 입력 후 Benchling 로그인 인증.
- 예시 프롬프트: "Compare the IC50 results from my last two Benchling experiments with recent PubMed articles on AAV stability.", "Based on our last three in vivo results in Benchling and recent FDA guidance, what should we test next?"

---

## Using the BioRender Connector in Claude

원문: https://academy.claude.com/tutorials/using-the-biorender-connector-in-claude
소요시간: 9 min

**한 줄 요약**
BioRender 템플릿 라이브러리 검색, 내 BioRender 파일 찾기, 설명·스케치·템플릿으로 새 figure 초안 작성.

**핵심 내용**
- 전문 디자인 figure 템플릿과 의료 일러스트레이터가 큐레이션한 시각 자산 제공.
- 활성 BioRender 계정 필요. 검색은 모든 플랜에서 무료, figure 초안 생성은 BioRender AI 사용량에 포함. 일부 조직은 관리자 활성화 필요.
- 활용: 그랜트 제안서 figure, 저널 figure·graphical abstract, 학회·랩미팅 발표.
- 예시: "I need to create a graphical abstract about CRISPR-Cas9 gene editing in plant cells... Can you find me templates for CRISPR mechanisms and plant cell structures?"

---

## Using the bioRxiv and medRxiv Connector in Claude

원문: https://academy.claude.com/tutorials/using-the-biorxiv-and-medrxiv-connector-in-claude
소요시간: 15 min

**한 줄 요약**
openRxiv가 운영하는 bioRxiv(기초 생명과학)·medRxiv(임상·보건) 프리프린트를 검색·조회·요약하는 커넥터.

**핵심 내용**
- 2013년 이후 30만 건 이상. 정식 출판보다 수개월(3–12개월) 앞선 연구 접근.
- 도구: `search_preprints`(기간·카테고리), `get_preprint`(초록·교신저자·펀딩·라이선스·PDF·출판 여부), `get_categories`(27개 카테고리), `search_published_preprints`(프리프린트→저널 DOI, DOI prefix로 출판사 필터), `search_by_funder`(ROR ID), `get_content_statistics`/`get_usage_statistics`.
- 주의: 표절·비과학 콘텐츠 기본 스크리닝만 거치며 **peer review되지 않음**.
- 예시: "Find all preprints funded by the NIH (ROR ID: 01cwqze88) in the past year", "Track preprints that were published in high-impact journals with DOI prefix 10.1126 (Science)"

---

## Using the ChEMBL Connector in Claude

원문: https://academy.claude.com/tutorials/using-the-chembl-connector-in-claude
소요시간: 15 min

**한 줄 요약**
EMBL-EBI의 ChEMBL(200만+ 생물활성 화합물, 1,500만+ 활성 측정값)에 접근해 신약 탐색을 지원하는 커넥터.

**핵심 내용**
- 6개 도구: `compound_search`(이름·ID·SMILES), `target_search`(단백질·유전자·생물종), `get_bioactivity`(IC50/EC50/Ki/Kd, pChEMBL), `get_mechanism`(MoA), `drug_search`(MeSH 적응증), `get_admet`(ALogP, PSA, Rule of Five, QED).
- 모든 생물활성 데이터에 confidence score, validity flag, 원 문헌 provenance 포함.
- 활용: 타깃 기반 신약 탐색, SAR 분석·리드 최적화, 경쟁 정보·드럭 리포지셔닝.
- 예시: "Find all approved kinase inhibitors that target EGFR with IC50 less than 100 nM", "What are the ADMET properties for aspirin? Does it pass Lipinski's Rule of Five?"

---

## Using the ClinicalTrials.gov Connector in Claude

원문: https://academy.claude.com/tutorials/using-the-clinicaltrials-gov-connector-in-claude
소요시간: 15 min

**한 줄 요약**
NIH/NLM의 ClinicalTrials.gov API v2(60만+ 연구, 200+ 국가)로 임상시험 검색, 엔드포인트 분석, 연구 운영을 지원.

**핵심 내용**
- 디렉터리에는 **"Clinical Trials"** 라는 이름으로 등록됨.
- 도구: `search_trials`(질환·중재·지역·스폰서·모집상태·phase, Boolean·동의어 확장), `get_trial_details`(NCT ID), `search_by_sponsor`, `search_investigators`, `analyze_endpoints`(단일/집계 모드), `search_by_eligibility`(예: "BRCA mutation", "HbA1c > 8%").
- 데이터는 평일(월–금) 매일 갱신, MeSH 용어 사용.
- 예시: "Find all GLP-1 agonist trials for obesity. Who are the main sponsors and what endpoints are they measuring?", "What are the most common primary endpoints used in Phase 3 diabetes trials?"

**실전 팁**
- 프로토콜 설계 목적이라면 Clinical Trial Protocol 스킬과 함께 쓰도록 안내됨. (참고: Getting Started 문서는 500,000+로 표기)

---

## Using the CMS Coverage Connector in Claude

원문: https://academy.claude.com/tutorials/using-the-cms-coverage-connector-in-claude
소요시간: 15 min

**한 줄 요약**
CMS Medicare Coverage Database(API v1)에서 Medicare Part B의 NCD, LCD, billing article, 정책 변경을 검색하는 커넥터.

**핵심 내용**
- National(NCD, NCA, CAL, 자문위원회, 기술평가)과 Local(MAC별 LCD, proposed LCD, billing·coding article) 검색. NCD 본문·분석 상태 조회, MAC 목록, 최근 변경, self-administered drug 제외 확인.
- **Part D 처방약 formulary와 Medicare Advantage 정책은 포함하지 않음.** 제3자 라이선스 적용 데이터가 있을 수 있음.
- Claude Code: `/plugin marketplace add anthropics/healthcare` → `/plugin install healthcare@healthcare` → 재시작 → `/mcp` 확인.
- 예시: "Does Medicare cover continuous glucose monitoring for type 2 diabetes patients?", "What Medicare coverage policies have changed in the last 30 days?"

---

## Using the Function Connector in Claude

원문: https://academy.claude.com/tutorials/using-the-function-connector-in-claude
소요시간: 10 min

**한 줄 요약**
Function 회원이 자신의 검사 결과 요약, 건강 질문, 영양 플랜을 Claude에서 안전하게 확인하는 커넥터.

**핵심 내용**
- Function: 연 160+ 검사로 1,000+ 질환 모니터링. 카테고리별 결과 요약, 주의 영역 파악, 영양 플랜 조회.
- 대상: 미국 Claude Pro/Max/Ultra 사용자 중 Function 회원. 개인 사용자 설정만 안내되며, 최초 설정은 모바일 앱에서 불가.
- 프라이버시: 명시적 동의 시에만 연결, 대화별 커넥터 간 공유에 동의 필요, 질문에 필요한 데이터만 조회, 대화는 모델 학습에 미사용, memory는 민감 건강 데이터를 이후 대화에 쓰지 않음.
- 예시: "Which health categories are most out of range in my labs?", "How have my lab results changed since my last Function test?"

**실전 팁**
- 의료 조언·진단·치료 권고를 대체하지 않으므로 의사 결정은 반드시 의사와 상의.

---

## Using the HealthEx Connector in Claude

원문: https://academy.claude.com/tutorials/using-the-healthex-connector-in-claude
소요시간: 15 min

**한 줄 요약**
여러 의료기관에 흩어진 개인 건강기록을 HealthEx로 모아 Claude에서 요약·이해·진료 준비에 활용하는 환자용 커넥터.

**핵심 내용**
- 미국 Pro/Max/Ultra 사용자 무료. HIPAA Privacy Rule 준수, SOC2. 생체정보·신분증 정보는 Claude와 공유하지 않음.
- 설정(약 15분, 휴대폰·미국 정부 발급 ID·포털 로그인 필요): CLEAR로 본인 인증(셀피, ID 앞뒤) → 기록 접근 동의(HealthEx·Claude 각각 최대 1년, 언제든 철회 가능) → 자동 검색된 의료기관 포털 로그인(건너뛰기 가능, EPIC은 데이터셋·기간 선택) → Add a Provider → Access Records → Finish.
- 기록 준비에 10–30분 소요, 연결 완료 시 이메일 통지. 최초 설정은 모바일 앱에서 불가.
- 예시: "Help me understand my most recent lab results.", "What questions should I ask my doctor at my next visit?"

**실전 팁**
- Function과 동일한 프라이버시 원칙 적용(학습 미사용, 최소 데이터, 의사 대체 아님).

---

## Using the ICD-10 Connector in Claude

원문: https://academy.claude.com/tutorials/using-the-icd-10-connector-in-claude
소요시간: 5 min

**한 줄 요약**
ICD-10-CM(진단)·ICD-10-PCS(입원 처치) 코드를 검색·검증·계층 탐색해 HIPAA 준수 청구·문서화를 돕는 커넥터.

**핵심 내용**
- 도구: `search_codes`, `lookup_code`, `validate_code`(청구 가능 vs category header), `get_hierarchy`(예: E11 → 117개 코드), `get_by_category`, `get_by_body_system`.
- PCS는 일반 시술명 대신 표준 용어로 검색(예: "appendix", "resection", "percutaneous endoscopic"). Category header(E11, E11.3)는 청구 불가.
- 디렉터리 이름은 **"ICD-10 Codes"**. Claude Code는 `anthropics/healthcare` 마켓플레이스의 `healthcare@healthcare` 플러그인.
- 예시: "Validate code E11.65 for HIPAA billing. Is this code specific enough or is it a category header?"

**실전 팁**
- 기본은 현재 회계연도(매년 10월 1일 시행) 코드셋 기준 → 과거 진료는 **date of service를 함께 제공**.
- 검색·탐색은 현재 코드셋만 대상이라 폐기 코드는 안 나옴. 이력은 진단 FY2020, 처치 FY2021부터. 연중(보통 4월 1일) 변경은 CMS 파일로 재확인.

---

## Using the Medidata Connector in Claude

원문: https://academy.claude.com/tutorials/using-the-medidata-connector-in-claude
소요시간: 3 min

**한 줄 요약**
Medidata 플랫폼 데이터와 연결해 임상시험 사이트 선정(Site Ranking)과 제품 사용 지원(Platform Help)을 제공.

**핵심 내용**
- Site Ranking: 과거 운영 등록 데이터·인구/국가 데이터·표준화 사이트 데이터를 바탕으로 phase·적응증 등 입력에 따라 예측 등록률 순으로 사이트 순위화. Intelligent Trials/Study Feasibility 구독 고객 전용.
- Platform Help: Medidata Knowledge Hub 문서·FAQ 조회, 내부 문서·정책과 결합. 모든 Medidata 사용자 이용 가능.
- 대상: Clinical Feasibility Lead, Study Manager, Site Selection Manager, Country Manager.
- 예시: "Which sites rank in the top 25% for predicted performance based on my specified criteria?", "How do I configure edit checks for Rave EDC?"

---

## Using the NPI Registry Connector in Claude

원문: https://academy.claude.com/tutorials/using-the-npi-registry-connector-in-claude
소요시간: 15 min

**한 줄 요약**
CMS NPPES NPI Registry API v2.1로 미국 의료인(NPI-1)·기관(NPI-2)을 검증·조회·검색하는 커넥터.

**핵심 내용**
- 도구: `npi_validate`(API 호출 없이 형식·Luhn check digit 로컬 검증), `npi_lookup`(자격·taxonomy·주 면허번호·주소), `npi_search`(이름·기관·지역·전문분야, 와일드카드 지원).
- 데이터는 NPPES 등록 시 **자가 보고된 정보**.
- Claude Code: `anthropics/healthcare` 마켓플레이스 → `healthcare@healthcare` 설치 → `/mcp`.
- 예시: "Find all cardiologists practicing in Boston, Massachusetts", "I have a clinical trial investigator named Dr. Sarah Johnson in Minnesota. Can you find her NPI and verify her credentials?"

**실전 팁**
- NPI 기록은 면허 증명이 아님(CMS 경고). 면허 유효성은 주 면허위원회(state licensing board)에서 확인.

---

## Using the Open Targets Connector in Claude

원문: https://academy.claude.com/tutorials/using-the-open-targets-connector-in-claude
소요시간: 10 min

**한 줄 요약**
Open Targets Platform(GraphQL API, read-only)으로 질병 연관성 기반 치료 타깃을 식별·우선순위화하는 커넥터.

**핵심 내용**
- 공개 데이터셋을 통합해 target-disease association 점수화. 타깃·질병/표현형·약물·변이·GWAS·molecular QTL·credible set 주석 포함.
- 라이선스: 데이터 CC0 1.0(학술·상업 자유 이용), 커넥터 코드 Apache 2.0.
- 대상: 타깃 발굴 과학자, 연구·포트폴리오 리더, 학계 연구자, bioinformatics/ML/R&D IT 팀.
- 예시: "What are the top five targets associated with Alzheimer disease?", "Do you have any GWAS evidence for PSEN1? What studies are there?", "Are there known safety events associated with targeting PTGS2?"

---

## Using the Owkin Connector in Claude

원문: https://academy.claude.com/tutorials/using-the-owkin-connector-in-claude
소요시간: 15 min

**한 줄 요약**
Owkin AI 에이전트 Pathology Explorer로 TCGA H&E 병리 슬라이드를 질의 가능한 인사이트로 바꾸는 커넥터(Research Use Only).

**핵심 내용**
- 6개 세포 유형(lymphocyte, neutrophil, plasmocyte, fibroblast, eosinophil, cancer cell)별 count·density, 핵 형태(면적·원형도·둘레), 영역별(tumor, tumor core, stroma) 밀도, 20µm 반경 co-occurrence, TIL diffusivity 제공.
- 26개 TCGA 코호트(BRCA, LUAD, COAD, PRAD 등) 지원.
- 접근: K Pro 플랫폼 계정 + Claude.ai 또는 Claude Desktop. Owkin 자격증명으로 인증.
- 활용: 환자 층화, 슬라이드 썸네일 시각화, 생존분석, parquet 등 원자료 export로 재현성 확보, 모델 사양 질의.
- 예시: "Is the density of plasmocytes associated with overall survival in bladder carcinoma?"

---

## Using the PubMed Connector in Claude

원문: https://academy.claude.com/tutorials/using-the-pubmed-connector-in-claude
소요시간: 8 min

**한 줄 요약**
NLM의 PubMed(4천만+ 인용)에 연결해 논문 검색, 메타데이터·전문 조회, 인용 매칭을 하는 무료 커넥터.

**핵심 내용**
- 기능: 키워드·저자·저널·고급 쿼리 검색, 메타데이터, PMC 전문, NCBI 관련 논문, 인용→PMID 매칭, PMID/PMC ID/DOI 변환. Gene·Protein·Nucleotide DB 연결도 탐색 가능.
- Messages API로도 사용 가능: 베타 헤더 `anthropic-beta: mcp-client-2025-11-20`, `mcp_servers`에 `https://pubmed.mcp.claude.com/mcp` 추가, `tools`에 `mcp_toolset` 항목으로 참조.
- 예시: "Compare the methods of these two papers", "Look up this citation: Smith J, Nature 2020, vol 52, page 811"
- 공개 논문만 접근하며 개인 건강정보·환자 데이터는 접근하지 않음.

**실전 팁**
- 전문은 **PMC에 있는 논문만**. 나머지는 초록·메타데이터·링크만 제공.
- NCBI 가이드라인에 따른 rate limit이 있음. 메시지가 뜨면 잠시 후 재시도.

---

## Using the Scholar Gateway Connector in Claude

원문: https://academy.claude.com/tutorials/using-the-scholar-gateway-connector-in-claude
소요시간: 2 min

**한 줄 요약**
Wiley 2,000+ 저널의 peer-reviewed 논문 스니펫을 인증된 방식으로 가져와 검증 가능한 인용(DOI)과 함께 답하는 커넥터.

**핵심 내용**
- 물리·생명·보건·사회과학·인문학 커버. **Wiley 콘텐츠만** 대상.
- 플랜: Wiley 무료 플랜(월 쿼리 한도), 유료 개인 플랜, 기관 구독 시 기관 이메일로 사용. 전문 열람은 개인/기관 구독에 따라 다름.
- 디렉터리 이름은 "Wiley Scholar Gateway", Wiley 계정 인증 필요.
- 활용: 실험·연구 계획 시 문헌 리뷰, 의학·제약 분야 최신 연구 파악.

---

## Using the Synapse.org Connector in Claude

원문: https://academy.claude.com/tutorials/using-the-synapse-org-connector-in-claude
소요시간: 15 min

**한 줄 요약**
Sage Bionetworks의 Synapse 전체에서 생의학 데이터를 찾고 프로젝트 구조·메타데이터·provenance를 조회하는 커넥터.

**핵심 내용**
- 검색 및 (메타)데이터 조회 서비스. 프로젝트별 접근 제어 적용, 일부 데이터는 Synapse 거버넌스 팀 승인 필요.
- 접근: 무료 Synapse 계정 등록, 기여자에 따른 사용 제한 있을 수 있음.
- 활용: 재사용 데이터셋 검색, 프로젝트 내 폴더·파일·테이블 계층 확인, annotation·custom metadata 조회, 처리 이력(lineage) 확인.
- 예시: "Find RNA-seq datasets related to Alzheimer's disease in Synapse", "What's the processing history for file syn51543273?"

---

## Using the ToolUniverse Extension in Claude

원문: https://academy.claude.com/tutorials/using-the-tooluniverse-extension-in-claude
소요시간: 10 min

**한 줄 요약**
600+ 검증된 과학 도구에 접근해 가설 공간 탐색·경쟁 가설 비교·반복 분석을 하는 AI scientist용 desktop extension(오픈소스).

**핵심 내용**
- 로컬 Python 함수와 MCP 원격 서비스로 도구 실행을 표준화하고, 각 단계의 입력·출력을 기록해 검사 가능하게 함.
- 주요 리소스: UniProt, Ensembl, RCSB PDB, ChEMBL, NCBI, Gene Ontology, ESM, TranscriptFormer, PubChem, DrugBank, FDA DB, ClinicalTrials.gov, PubMed, Semantic Scholar, Europe PMC, OpenAlex, Crossref, OpenTargets, GTEx, GWAS Catalog, ClinVar, OMIM, TCGA, STRING, KEGG, Reactome, InterPro, AlphaFold, BLAST, ADMET-AI 등.
- Apache 2.0 무료. 설치: Desktop App > Settings > Extensions > Browse > ToolUniverse > Install (조직은 desktop extension allowlist 확인). Claude Code는 ToolUniverse 자체 가이드 참조.
- 예시: "From GWAS hits for type 2 diabetes, map variants to candidate genes, summarize functional annotations and tissue expression, and return enriched pathways with supporting references..."

**실전 팁**
- 프롬프트에 "중간 증거와 최종 shortlist 제공", "인용 포함 구조화 비교표"처럼 다단계 워크플로와 산출물 형태를 명시하는 예시가 제시됨.
- 외부 데이터의 정확성·가용성은 ToolUniverse가 책임지지 않는다는 면책 고지가 있음.
