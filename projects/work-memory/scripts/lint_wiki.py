#!/usr/bin/env python3
"""위키 검사: 목록 줄(- )마다 [src: 경로]가 있는지, 그 경로가 실제 파일인지."""
import re, sys, pathlib
bad = 0
for md in sorted(pathlib.Path("wiki").rglob("*.md")):
    if md.name == "log.md":
        continue
    for n, line in enumerate(md.read_text(encoding="utf-8").splitlines(), 1):
        if not line.lstrip().startswith("- "):
            continue
        srcs = re.findall(r"\[src: ([^\]\s]+)", line)
        if not srcs:
            print(f"{md}:{n} 출처 없음: {line.strip()[:50]}"); bad += 1
        for s in srcs:
            if not pathlib.Path(s).exists():
                print(f"{md}:{n} 없는 파일: {s}"); bad += 1
print(f"문제 {bad}건")
sys.exit(1 if bad else 0)
