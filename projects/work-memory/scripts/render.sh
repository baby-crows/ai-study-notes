#!/bin/bash
# pptx를 장마다 그림으로 바꾼다: bash scripts/render.sh out/deck.pptx  →  out/preview/p-1.png ...
# 이 그림은 확인용이다. 여기 없는 글꼴은 다른 글꼴로 대신 그려지므로 줄바꿈은 PowerPoint와 조금 다를 수 있다.
set -e
f="$1"; d="$(dirname "$f")/preview"; mkdir -p "$d"
find "$d" -name 'p-*.png' -delete
soffice --headless --convert-to pdf --outdir "$d" "$f" >/dev/null 2>&1
pdftoppm -r 70 -png "$d/$(basename "${f%.pptx}").pdf" "$d/p"
ls "$d"/p-*.png
