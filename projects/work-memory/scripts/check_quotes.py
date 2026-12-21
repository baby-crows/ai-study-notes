#!/usr/bin/env python3
"""staging/*.json의 quote가 원본에 실제로 있는 문장인지 검사한다(지어낸 근거 잡기)."""
import json, pathlib, re, sys
norm = lambda s: re.sub(r"\s+", "", s)
bad = total = 0
for f in sorted(pathlib.Path("staging").glob("*.json")):
    d = json.loads(f.read_text(encoding="utf-8"))
    src = norm(pathlib.Path(d["source"]).read_text(encoding="utf-8"))
    for kind in ("decisions", "todos", "changes"):
        for item in d[kind]:
            q = item.get("quote")
            if not q: continue
            total += 1
            if norm(q) not in src:
                bad += 1; print(f"{f.name} [{kind}] 원본에 없는 인용: {q[:60]}")
print(f"인용 {total}개 중 원본에 없는 것 {bad}개")
sys.exit(1 if bad else 0)
