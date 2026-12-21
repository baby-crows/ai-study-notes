# 실제 기록을 inbox까지 가져오는 방법

확인일 2026-12-21. **문서 조사 결과이고, 실제 기기·계정에서 돌려 본 것은 없다.** 1차 출처로 확인하지 못한 것은 (미확인), 회사 IT 승인이 필요할 수 있는 것은 [관리자]로 표시했다.

## 결론

| 기록 | 지금 바로 되는 길 | 손 가는 정도 | 승인받으면 되는 길 |
|---|---|---|---|
| iPhone 녹음 | 음성 메모 → 공유 → OneDrive 폴더에 M4A 저장 → PC가 폴더를 보고 전사 | 녹음당 3~4탭 | 단축어 "오디오 녹음 → 파일 저장"을 액션 버튼에 (2탭) |
| Outlook 메일 | 규칙으로 "기록용" 폴더에 모으고, Claude의 Outlook 커넥터로 그 폴더만 읽어 `inbox/mail/`에 저장 | 주 1회 지시 한 번 | Power Automate: 새 메일 → OneDrive에 파일 생성 (0탭) [관리자] |
| Slack | Claude의 Slack 커넥터로 지정 채널·스레드를 읽어 `inbox/chat/`에 저장 | 주 1회 지시 한 번 | 관리자 내보내기(JSON)로 과거 분량 한꺼번에 [관리자] |

## iPhone 녹음: 완전 자동은 근거를 찾지 못했다

- 단축어에 음성 메모 앱의 녹음 파일을 꺼내는 동작이 없다. Apple 문서에는 iOS 18.4에 설정 읽기·바꾸기 동작이 추가됐다고만 나온다. https://support.apple.com/121131
- 개인용 자동화 트리거 목록에 "새 녹음이 생김"이 없다. https://support.apple.com/guide/shortcuts/create-a-new-personal-automation-apdfbdbd7123/ios
- 그래서 고를 수 있는 것은 둘이다.
  1. **수동 공유**: 음성 메모에서 녹음 → 공유 → OneDrive. 확실히 된다.
  2. **단축어에서 직접 녹음**: "오디오 녹음" + "파일 저장". 녹음은 음성 메모 앱에 남지 않는다. 공개 사례 한 건은 저장 대상으로 OneDrive가 선택되지 않고 iCloud Drive만 됐다고 적었다(미확인, 회사 기기에서 5분 테스트 필요). https://github.com/ForeignTrades/voice-notes-to-obsidian
- 전사는 폰이 아니라 PC에서 하는 쪽이 안정적이다. 음성 메모의 전사문은 복사만 되고 파일로 자동 저장되지 않는다.
  - PC 로컬 전사: faster-whisper (`language="ko"`, m4a 직접 입력). 오디오가 PC 밖으로 나가지 않는다. 설치 허용 여부 [관리자]. 한국어 품질 수치는 확인하지 못했다(미확인). https://github.com/SYSTRAN/faster-whisper
  - 설치가 안 되면: Word의 Transcribe에 M4A 업로드. 한국어 지원, 월 300분, PC·웹 전용. https://support.microsoft.com/en-us/office/transcribe-your-recordings-7fc2efec-245e-45f0-b053-2a97531ecf57
- 폴더 감시는 Windows 작업 스케줄러로 5분마다 "새 m4a 있으면 전사해서 `inbox/voice/날짜-제목.txt`로" 스크립트를 돌리는 방식이 가장 단순하다(위 공개 사례와 같은 구성).

## Outlook

- Power Automate 표준 커넥터 둘로 된다: "When a new email arrives (V3)"(폴더 지정) → OneDrive for Business "Create file". 둘 다 Standard 등급이라 추가 라이선스가 없다. 회사 데이터 정책(DLP)이 막으면 흐름 저장이 안 된다 [관리자]. https://learn.microsoft.com/en-us/connectors/office365/
- 주의: 암호화 메일은 본문이 안 온다. 규칙으로 받은편지함 밖으로 옮긴 메일은 받은편지함 트리거에 안 걸리니 트리거 폴더를 "기록용" 폴더로 잡는다.
- 전체 메일함이 아니라 폴더 하나로 좁게 시작한다. 메일은 남이 쓴 글이라 지시문이 섞일 수 있다. `scan_inbox.py`와 "지시문 의심" 규칙을 그대로 거친다.

## Slack

- 일반 멤버용 내보내기는 없다(Owner/Admin 전용). https://slack.com/help/articles/201658943-Export-your-workspace-data
- 공식 Slack MCP 서버와 Claude 커넥터가 있고 채널·스레드·DM 기록을 읽는다. 워크스페이스 관리자가 승인·관리한다 [관리자]. https://docs.slack.dev/ai/slack-mcp-server/
- 비공식 추출 도구는 승인 없이 쓰지 않는다.

## 이 프로젝트의 보안 설계와 맞추기

수집 단계는 커넥터가 필요하고, 이후 단계는 커넥터를 전부 끈다(`settings.json`의 `mcp__*` deny). 그래서 **수집은 별도 세션**에서 하고 결과를 파일로만 넘긴다.

1. 수집 세션(커넥터 켬, 읽기 도구만): "기록용 폴더의 이번 주 메일과 #채널 스레드를 `inbox/`에 원문 그대로 저장". 요약·판단은 시키지 않는다.
2. `bash scripts/pipeline.sh`(커넥터 끔): 검사 → 지문 → 추출 → 반영.

이렇게 나누면 메일 속 지시문이 읽히는 세션에는 메일을 보내거나 Slack에 쓸 도구가 없다.

## 직접 확인할 것

1. 회사 iPhone 단축어 "파일 저장"에서 OneDrive 폴더가 선택되는지.
2. 음성 메모 한국어 전사가 켜지는지.
3. make.powerautomate.com에서 Outlook → OneDrive 흐름이 저장되는지.
4. 회사 PC에 Python과 faster-whisper 설치가 허용되는지.

## 참고한 공개 사례

- Karpathy의 LLM Wiki 패턴: https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f
- ForeignTrades/voice-notes-to-obsidian (iPhone 단축어 → Windows 작업 스케줄러 → faster-whisper → 마크다운)
- eitanfire/memnon (음성 메모 → whisper.cpp → Obsidian, Mac)
- 위키 쪽은 공개 사례가 많지만 메일·Slack 수집까지 포함한 것은 찾지 못했다.
