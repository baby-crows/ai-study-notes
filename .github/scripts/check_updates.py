#!/usr/bin/env python3
"""Claude Code 변경 기록과 지켜보는 문서를 확인해, 새 내용이 있으면 사이트 파일을 고친다.
GitHub Actions가 매일 실행한다. 여기서는 원문(영어)을 그대로 넣기만 한다.
한국어 요약과 장 본문 반영은 Claude 세션에서 daily-update 스킬이 한다(updates.json의 pending_translation 참고).
출력: 바뀐 것이 있으면 summary.md를 쓰고 exit 0, 없으면 summary.md를 만들지 않는다.
"""
import datetime, hashlib, html, json, pathlib, re, urllib.request

SITE = pathlib.Path("sites/claude-code-guide")
state_path, page_path = SITE / "updates.json", SITE / "index.html"
state = json.loads(state_path.read_text(encoding="utf-8"))
today = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).date().isoformat()   # 한국 시간

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "docs-watch"})
    return urllib.request.urlopen(req, timeout=30).read()

def ver(v): return tuple(int(x) for x in v.split("."))

# 1) 변경 기록: 마지막 반영 버전보다 새 것만
log = get(state["changelog_url"]).decode("utf-8")
new = []
for m in re.finditer(r"^## (\d+\.\d+\.\d+)\s*\n(.*?)(?=^## |\Z)", log, re.M | re.S):
    v, body = m.group(1), m.group(2)
    if ver(v) <= ver(state["last_changelog_version"]): continue
    items = [x.strip() for x in re.findall(r"^- (.+)$", body, re.M)]
    first = [x for x in items if re.match(r"(Added|Changed|Skills|New|Introduc)", x)] or items   # 새 기능을 앞에
    if items: new.append((v, first[:6], len(items)))
new.sort(key=lambda t: ver(t[0]))

# 2) 문서: 해시가 바뀐 것
changed = []
for d in state["watched_docs"]:
    try: h = hashlib.sha256(get(d["url"] + ".md")).hexdigest()
    except Exception as e:
        print("문서를 받지 못함:", d["url"], e); continue
    if h != d["sha256"]:
        changed.append(d); d["sha256"] = h

if not new and not changed:
    print(f"변경 없음 (최신 반영 버전 v{state['last_changelog_version']})"); raise SystemExit

# 3) 새 소식 맨 위에 추가(원문 그대로, 번역 전 표시)
def code(t): return re.sub(r"`([^`]+)`", r"<code>\1</code>", html.escape(t, quote=False))
page = page_path.read_text(encoding="utf-8")
blocks = ""
for v, items, total in reversed(new):
    more = f"\n        <li>외 {total - len(items)}건</li>" if total > len(items) else ""
    blocks += (f'\n    <div class="news-item" data-pending="1">\n      <div class="meta">v{v} · 확인 {today} · '
               f'<a href="https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md">CHANGELOG</a> · 자동 수집(원문, 번역 전)</div>\n      <ul>\n'
               + "\n".join(f"        <li>{code(x)}</li>" for x in items) + more + "\n      </ul>\n    </div>")
marker = '<div id="news-list">'
assert marker in page, "news-list를 찾지 못함"
page_path.write_text(page.replace(marker, marker + blocks, 1), encoding="utf-8")

# 4) 상태 저장
if new: state["last_changelog_version"] = new[-1][0]
state["last_checked"] = today
state["pending_translation"] = sorted(set(state.get("pending_translation", []) + [v for v, _, _ in new]), key=ver)
state["pending_doc_review"] = sorted(set(state.get("pending_doc_review", []) + [d["url"] for d in changed]))
state_path.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

lines = [f"자동 확인 {today}", ""]
if new: lines += ["새 버전: " + ", ".join("v" + v for v, _, _ in new), ""]
if changed: lines += ["내용이 바뀐 문서(관련 장):"] + [f"- {d['url']} ({d['chapter']}장)" for d in changed] + [""]
lines += ["새 소식에는 원문이 그대로 들어갔습니다. Claude 세션에서 `daily-update 해줘`라고 하면 한국어로 정리하고 관련 장을 고칩니다."]
pathlib.Path("summary.md").write_text("\n".join(lines), encoding="utf-8")
print("\n".join(lines))
