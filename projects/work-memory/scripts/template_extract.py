#!/usr/bin/env python3
"""PPT 템플릿의 골자를 뽑는다. 내용(슬라이드)은 버리고 디자인(마스터·레이아웃)만 남긴다.
  python3 scripts/template_extract.py <원본.pptx>
결과(모두 templates/ 아래, git에 올라가지 않음):
  base.pptx     슬라이드를 전부 지운 빈 덱. 마스터·레이아웃·테마만 들어 있다.
  layouts.json  레이아웃별 자리(placeholder) 이름·종류·위치, 슬라이드 크기, 테마 색·글꼴
"""
import json, pathlib, re, sys, zipfile
from pptx import Presentation
from pptx.util import Emu

src = pathlib.Path(sys.argv[1]); out = pathlib.Path("templates"); out.mkdir(exist_ok=True)
prs = Presentation(str(src))

# 1) 슬라이드 전부 제거(내용을 남기지 않는다)
ids = prs.slides._sldIdLst
for sld in list(ids):
    prs.part.drop_rel(sld.rId); ids.remove(sld)

# 2) 레이아웃 골자
inch = lambda v: round(Emu(v).inches, 2) if v is not None else None
layouts = []
for i, lay in enumerate(prs.slide_layouts):
    phs = [{"idx": p.placeholder_format.idx, "type": str(p.placeholder_format.type).split(".")[-1].split(" ")[0],
            "name": p.name, "x": inch(p.left), "y": inch(p.top), "w": inch(p.width), "h": inch(p.height)}
           for p in lay.placeholders]
    layouts.append({"index": i, "name": lay.name, "placeholders": phs})

# 3) 테마 색·글꼴(theme1.xml에서 직접 읽는다)
theme = {}
with zipfile.ZipFile(src) as z:
    names = [n for n in z.namelist() if re.match(r"ppt/theme/theme\d+\.xml", n)]
    if names:
        xml = z.read(sorted(names)[0]).decode("utf-8", "replace")
        theme["colors"] = dict(re.findall(r"<a:(dk1|lt1|dk2|lt2|accent\d|hlink)>.*?(?:lastClr|val)=\"([0-9A-Fa-f]{6})\"", xml, re.S))
        theme["fonts"] = re.findall(r"<a:(?:latin|ea) typeface=\"([^\"]+)\"", xml)[:6]

prs.save(str(out / "base.pptx"))
info = {"slide_size_in": [inch(prs.slide_width), inch(prs.slide_height)], "theme": theme, "layouts": layouts}
(out / "layouts.json").write_text(json.dumps(info, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"레이아웃 {len(layouts)}개, 슬라이드 0장으로 저장: templates/base.pptx, templates/layouts.json")
for l in layouts:
    print(f"  [{l['index']}] {l['name']}: " + ", ".join(f"{p['type']}#{p['idx']}" for p in l["placeholders"]))
