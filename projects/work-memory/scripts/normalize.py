#!/usr/bin/env python3
"""메신저 내보내기 파일을 {date, time, who, text} 한 줄 JSON으로 바꾼다. 모델 없이 동작한다."""
import json, re, sys, pathlib

def kakao(text):
    date = None
    for line in text.splitlines():
        m = re.match(r"-+ (\d{4})년 (\d{1,2})월 (\d{1,2})일", line)
        if m:
            date = "%s-%02d-%02d" % (m[1], int(m[2]), int(m[3])); continue
        m = re.match(r"\[(.+?)\] \[(오전|오후) (\d{1,2}):(\d{2})\] (.*)", line)
        if m and date:
            h = int(m[3]) % 12 + (12 if m[2] == "오후" else 0)
            yield {"date": date, "time": "%02d:%s" % (h, m[4]), "who": m[1], "text": m[5]}

def slack(text):
    for msg in json.loads(text):
        yield {"date": msg["ts"][:10], "time": msg["ts"][11:16], "who": msg["user"], "text": msg["text"]}

path = pathlib.Path(sys.argv[1])
raw = path.read_text(encoding="utf-8")
rows = list(slack(raw) if path.suffix == ".json" else kakao(raw))
if not rows:
    sys.exit(f"메시지를 하나도 못 읽음: {path}")
for r in rows:
    print(json.dumps(r, ensure_ascii=False))
