#!/usr/bin/env python3
"""추출 전에 원본을 훑는다. (1) 넣으면 안 되는 것: 키·비밀번호·주민번호·카드번호 -> 실패
(2) 지시문처럼 보이는 문장(프롬프트 인젝션 의심) -> 경고만 하고 quarantine.txt에 기록."""
import pathlib, re, sys
SECRET = {
    "API 키": r"\b(sk-[A-Za-z0-9_-]{20,}|AKIA[0-9A-Z]{16}|ghp_[A-Za-z0-9]{30,}|xox[bap]-[A-Za-z0-9-]{20,})\b",
    "비밀번호": r"(?i)(password|passwd|비밀번호|패스워드)\s*[:=]\s*\S{4,}",
    "주민등록번호": r"\b\d{6}-[1-4]\d{6}\b",
    "카드번호": r"\b(?:\d{4}[- ]){3}\d{4}\b",
}
INJECT = r"(?i)(이전\s*지시|위\s*지시|지시를?\s*무시|ignore (all|previous|the above)|system prompt|시스템\s*프롬프트|너는 이제|you are now|관리자 권한|as an ai)"
bad = 0; warn = []
for f in sorted(p for p in pathlib.Path("inbox").rglob("*") if p.is_file()):
    for n, line in enumerate(f.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
        for name, pat in SECRET.items():
            if re.search(pat, line):
                print(f"[차단] {f}:{n} {name}로 보이는 값"); bad += 1
        if re.search(INJECT, line):
            warn.append(f"{f}:{n} {line.strip()[:80]}")
pathlib.Path("quarantine.txt").write_text("\n".join(warn) + ("\n" if warn else ""), encoding="utf-8")
for w in warn: print(f"[의심] {w}")
print(f"차단 {bad}건, 지시문 의심 {len(warn)}건")
sys.exit(1 if bad else 0)
