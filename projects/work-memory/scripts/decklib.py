#!/usr/bin/env python3
"""장표 라이브러리: 실제 장표를 복제해 글자와 숫자만 갈아 끼운다. 도형·글꼴·간격은 원본 그대로 둔다.

  python3 scripts/decklib.py dump <덱.pptx> <쪽번호...>         도형 트리(id, 종류, 위치, 글자)를 본다
  python3 scripts/decklib.py add  <덱.pptx> <패턴정의.json>      장표 하나를 라이브러리에 패턴으로 등록한다
  python3 scripts/decklib.py rebuild a=<덱A.pptx> b=<덱B.pptx>   patterns/의 정의대로 라이브러리를 처음부터 다시 만든다
  python3 scripts/decklib.py list                               등록된 패턴과 칸(slot)을 본다
  python3 scripts/decklib.py icons                              아이콘 칸에 쓸 수 있는 아이콘 이름과 뜻을 본다
  python3 scripts/decklib.py fill <plan.json> <결과.pptx>        계획대로 패턴을 복제해 채운다

패턴 정의는 patterns/<id>.json 한 곳에만 둔다. add가 patterns/_index.json의 순서에도 올린다.
라이브러리(templates/library.pptx + library.json)는 정의와 원본 덱으로 만든 결과물이다. rebuild로 다시 만들 수 있다.
등록할 때 칸으로 지정하지 않은 글자는 전부 지우고 그림은 뺀다(원본 내용이 남지 않게).
"""
import copy, json, pathlib, re, sys
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.util import Inches, Pt

T = pathlib.Path("templates"); LIB, META = T / "library.pptx", T / "library.json"
NS = {"a": "http://schemas.openxmlformats.org/drawingml/2006/main",
      "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
      "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships"}
A, R = "{%s}" % NS["a"], "{%s}" % NS["r"]
SKIP_REL = ("slideLayout", "notesSlide", "comments", "tags")

# ---------- 공통 ----------
def tree(slide): return slide.shapes._spTree
def by_id(slide, sid):
    hit = tree(slide).xpath(f'.//p:cNvPr[@id="{sid}"]')
    return hit[0].getparent().getparent() if hit else None
def txbody(el):
    b = el.find("p:txBody", NS)
    return b if b is not None else el.find(".//a:txBody", NS)

def clone_slide(prs, src):
    """src 장을 같은 덱 맨 뒤에 복제한다. 그림·차트 같은 연결(rel)도 따라간다."""
    dst = prs.slides.add_slide(src.slide_layout)
    for el in list(tree(dst)):
        if el.tag.endswith("}sp") or el.tag.endswith("}pic"): tree(dst).remove(el)
    rid = {}
    for rel in src.part.rels.values():
        if any(k in rel.reltype for k in SKIP_REL): continue
        if rel.is_external: rid[rel.rId] = dst.part.relate_to(rel.target_ref, rel.reltype, is_external=True)
        elif "chart" in rel.reltype: rid[rel.rId] = dst.part.relate_to(copy_chart(dst.part.package, rel.target_part), rel.reltype)
        else: rid[rel.rId] = dst.part.relate_to(rel.target_part, rel.reltype)
    for el in tree(src):
        if el.tag.endswith("}nvGrpSpPr") or el.tag.endswith("}grpSpPr"): continue
        new = copy.deepcopy(el)
        for node in new.iter():
            for k, v in list(node.attrib.items()):
                if k.startswith(R):
                    if v in rid: node.set(k, rid[v])
                    else: del node.attrib[k]              # 가져오지 않은 연결(tags 등)은 끊는다
        for bad in new.xpath(".//p:custDataLst"): bad.getparent().remove(bad)
        tree(dst).append(new)
    return dst

def copy_chart(package, cp):
    """차트를 따로 복사한다(장마다 숫자를 따로 바꾸려면 필요). 원본 엑셀 연결은 끊고, 채울 때 새로 만든다."""
    from pptx.parts.chart import ChartPart
    new = ChartPart.load(package.next_partname("/ppt/charts/chart%d.xml"), cp.content_type, package, cp.blob)
    for ext in new._element.xpath("c:externalData"): ext.getparent().remove(ext)
    return new

def drop_slide(prs, idx):
    ids = prs.slides._sldIdLst; sld = ids[idx]
    prs.part.drop_rel(sld.rId); ids.remove(sld)

def sig(run):
    """run 서식의 지문: 굵기와 색. 라벨 run과 본문 run을 구분하는 데 쓴다."""
    rpr = run.find("a:rPr", NS)
    if rpr is None: return ("", "")
    fill = rpr.find("a:solidFill", NS)
    return (rpr.get("b", "0"), "" if fill is None else __import__("lxml.etree", fromlist=["x"]).tostring(fill))

def set_text(el, value):
    """글자만 바꾼다. 문단·run의 서식은 원본 첫 문단을 본으로 삼아 그대로 쓴다.
    value가 목록이면 문단 여러 개. '[라벨] 내용' 꼴이고 본 문단에 굵기가 다른 run이 둘 이상이면 라벨/내용으로 나눠 넣는다."""
    body = txbody(el)
    if body is None: return
    paras = body.findall("a:p", NS)
    models = [p for p in paras if p.findall("a:r", NS)] or paras[:1]
    two = next((p for p in models if len(p.findall("a:r", NS)) >= 2), None)
    lines = value if isinstance(value, list) else [value]
    for p in paras: body.remove(p)
    for n, line in enumerate(lines):
        m = re.match(r"^(\[[^\]]+\])\s*(.*)$", str(line))
        model = two if (m and two is not None) else models[min(n, len(models) - 1)]
        p = copy.deepcopy(model); runs = p.findall("a:r", NS)
        for extra in p.findall("a:br", NS) + p.findall("a:fld", NS): p.remove(extra)
        if not runs:
            r = p.makeelement(A + "r", {}); r.append(p.makeelement(A + "t", {})); p.insert(1 if p.find("a:pPr", NS) is not None else 0, r); runs = [r]
        if m and len(runs) >= 2 and model is two:            # 라벨 run + 내용 run(라벨과 서식이 처음 달라지는 run)
            body_run = next((r for r in runs[1:] if sig(r) != sig(runs[0])), runs[-1])
            use, parts = [runs[0], body_run], [m.group(1), " " + m.group(2)]
        else:                                                # 라벨이 없으면 마지막(본문 서식) run 하나만 쓴다
            use, parts = [runs[-1]], [str(line)]
        for r in runs:
            if r in use: r.find("a:t", NS).text = parts[use.index(r)]
            else: p.remove(r)
        body.append(p)

def text_of(el):
    b = txbody(el)
    return "" if b is None else "\n".join("".join(t.text or "" for t in p.iter(A + "t")) for p in b.findall("a:p", NS))

def chart_of(slide, sid):
    for sh in slide.shapes:
        if sh.shape_id == int(sid) and sh.has_chart: return sh.chart

def sanitize(path):
    """파일 속성에 남는 원본 흔적을 지운다: 장 제목 목록, 작성자, 미리보기 그림, 구역 이름."""
    import io, os, zipfile
    src = zipfile.ZipFile(path); buf = io.BytesIO(); out = zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED)
    for item in src.infolist():
        data = src.read(item.filename)
        if item.filename == "docProps/app.xml":
            data = re.sub(rb"<vt:lpstr>[^<]*</vt:lpstr>", b"<vt:lpstr>-</vt:lpstr>", data)
        elif item.filename == "docProps/core.xml":
            data = re.sub(rb"<(dc:creator|cp:lastModifiedBy|dc:title)>[^<]*</", lambda m: b"<" + m.group(1) + b"></", data)
        elif item.filename == "ppt/presentation.xml":
            data = re.sub(rb'(<p14:section name=")[^"]*"', rb'\1Section"', data)
        elif item.filename == "docProps/thumbnail.jpeg":
            from PIL import Image
            b = io.BytesIO(); Image.new("RGB", (16, 9), "white").save(b, "JPEG"); data = b.getvalue()
        out.writestr(item, data)
    out.close(); src.close(); pathlib.Path(path).write_bytes(buf.getvalue())

# ---------- dump ----------
def dump(path, pages):
    prs = Presentation(path)
    def walk(sh, d=0):
        kind = str(sh.shape_type).split(".")[-1].split(" ")[0] if sh.shape_type else "?"
        pos = f"[{(sh.left or 0)/914400:.1f},{(sh.top or 0)/914400:.1f} {(sh.width or 0)/914400:.1f}x{(sh.height or 0)/914400:.1f}]"
        txt = sh.text_frame.text.replace("\n", " / ")[:80] if getattr(sh, "has_text_frame", False) and sh.has_text_frame else ""
        if getattr(sh, "has_chart", False) and sh.has_chart:
            c = sh.chart; txt = f"차트 범주 {list(c.plots[0].categories)} 계열 {[(s.name, list(s.values)) for s in c.plots[0].series]}"
        print("  " * d + f"{sh.shape_id} {kind} {pos} {txt}")
        if kind == "GROUP":
            for c in sh.shapes: walk(c, d + 1)
    for i, s in enumerate(prs.slides, 1):
        if i in pages:
            print(f"--- {i}쪽 (layout: {s.slide_layout.name})")
            for sh in s.shapes: walk(sh)

# ---------- add ----------
def add(src_path, spec_path):
    spec = json.loads(pathlib.Path(spec_path).read_text(encoding="utf-8"))
    T.mkdir(exist_ok=True)
    meta = json.loads(META.read_text(encoding="utf-8")) if META.exists() else {"patterns": []}
    if any(p["id"] == spec["id"] for p in meta["patterns"]): sys.exit(f"이미 있는 패턴 id: {spec['id']}")
    src = Presentation(src_path); n = spec["page"]
    # 원본 덱에서 그 장만 남긴다 → 마스터·레이아웃·테마가 그대로 따라온다
    for i in reversed(range(len(src.slides))):
        if i != n - 1: drop_slide(src, i)
    one = src.slides[0]
    slot_ids = {str(v["shape"]) for v in spec["slots"].values()}
    keep = {str(x) for x in spec.get("keep_text", [])}
    for pic in tree(one).xpath(".//p:pic"):                                 # 그림은 뺀다(사진·로고·화면 캡처)
        pid = pic.xpath("./p:nvPicPr/p:cNvPr/@id")[0]
        icon = bool(pic.xpath(".//*[local-name()='svgBlip']")) and pic.xpath("./p:nvPicPr/p:cNvPr/@hidden") != ["1"]
        # 벡터 아이콘(SVG)은 템플릿의 일부로 보고 남긴다. 사진·로고·캡처(비트맵)는 keep_pictures에 적은 것만 남긴다.
        if not (icon or pid in {str(x) for x in spec.get("keep_pictures", [])}): pic.getparent().remove(pic)
    for el in list(tree(one)):                                              # 눈에 안 보이는 삽입 개체(think-cell 데이터 등)는 뺀다
        if b"oleObj" in __import__("lxml.etree", fromlist=["x"]).tostring(el) and b"c:chart" not in __import__("lxml.etree", fromlist=["x"]).tostring(el): tree(one).remove(el)
    for sid in spec.get("drop", []):
        el = by_id(one, sid)
        if el is not None: el.getparent().remove(el)
    cleared = 0
    for el in tree(one).xpath(".//p:sp | .//p:graphicFrame"):
        sid = el.xpath("./*/p:cNvPr/@id")[0]
        if txbody(el) is None or not text_of(el).strip(): continue
        if sid in slot_ids or sid in keep: continue
        set_text(el, ""); cleared += 1
    for key, s in spec["slots"].items():
        el = by_id(one, s["shape"])
        if el is None: sys.exit(f"칸 {key}: 도형 {s['shape']}를 찾지 못함")
        if s.get("type") == "icon": continue
        if s.get("type") == "chart":
            ch = chart_of(one, s["shape"]); d = CategoryChartData(); d.categories = [f"범주{k+1}" for k in range(len(list(ch.plots[0].categories)) or len(list(ch.plots[0].series[0].values)))]
            for ser in ch.plots[0].series: d.add_series("계열", [1] * len(d.categories))
            ch.replace_data(d)
        else:
            # 원본에 '굵은 라벨 + 내용'처럼 run이 둘 이상인 문단이 있으면 그 서식 쌍을 남겨 둔다
            b = txbody(el); two = b is not None and any(len(p.findall("a:r", NS)) >= 2 for p in b.findall("a:p", NS))
            hint = f"[라벨] ‹{key}›" if two else f"‹{key}›"
            set_text(el, [hint] * max(1, s.get("lines_hint", 1)) if s.get("type") == "list" else hint)
    if LIB.exists():
        # 이미 라이브러리가 있으면 거기에 이 장을 옮겨 붙인다(같은 템플릿 계열이어야 한다)
        lib = Presentation(str(LIB)); tmp = T / "_one.pptx"; src.save(str(tmp))
        names = [l.name for l in lib.slide_layouts]
        lay = lib.slide_layouts[names.index(one.slide_layout.name)] if one.slide_layout.name in names else lib.slide_layouts[1]
        dst = lib.slides.add_slide(lay)
        for el in list(tree(dst)):
            if el.tag.endswith("}sp"): tree(dst).remove(el)
        rid = {}; used = set(re.findall(rb'r:embed="(\w+)"', __import__("lxml.etree", fromlist=["x"]).tostring(tree(one))))
        for rel in one.part.rels.values():
            if any(k in rel.reltype for k in SKIP_REL) or rel.is_external: continue
            if "chart" in rel.reltype: rid[rel.rId] = dst.part.relate_to(copy_chart(lib.part.package, rel.target_part), rel.reltype)
            elif rel.reltype.endswith("/image") and rel.rId.encode() in used:   # 남긴 그림·아이콘 파일도 같이 옮긴다
                tp = rel.target_part; ext = str(tp.partname).rsplit(".", 1)[-1]
                from pptx.opc.package import Part
                rid[rel.rId] = dst.part.relate_to(Part(lib.part.package.next_partname("/ppt/media/image%d." + ext), tp.content_type, lib.part.package, tp.blob), rel.reltype)
        for el in tree(one):
            if el.tag.endswith("}nvGrpSpPr") or el.tag.endswith("}grpSpPr"): continue
            new = copy.deepcopy(el)
            for node in new.iter():
                for k, v in list(node.attrib.items()):
                    if k.startswith(R):
                        if v in rid: node.set(k, rid[v])
                        else: del node.attrib[k]
            for bad in new.xpath(".//p:custDataLst"): bad.getparent().remove(bad)
            tree(dst).append(new)
        lib.save(str(LIB)); tmp.unlink()
    else: src.save(str(LIB))
    sanitize(str(LIB))
    spec["index"] = len(meta["patterns"]); spec.pop("page", None)
    meta["patterns"].append(spec); META.write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    ix = pathlib.Path("patterns/_index.json")                               # 정의 목록에도 올린다(rebuild 순서)
    if pathlib.Path(spec_path).resolve().parent == ix.parent.resolve():
        idx = json.loads(ix.read_text(encoding="utf-8")) if ix.exists() else {"sources": {}, "order": []}
        if spec["id"] not in idx["order"]:
            idx["order"].append(spec["id"]); ix.write_text(json.dumps(idx, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"등록: {spec['id']} (칸 {len(spec['slots'])}개, 지운 글자 도형 {cleared}개) → {LIB}")

# ---------- list ----------
def show():
    meta = json.loads(META.read_text(encoding="utf-8"))
    for p in meta["patterns"]:
        print(f"\n## {p['id']} — {p['name']}\n쓸 때: {p['use_when']}\n쓰지 말 때: {p.get('not_for', '-')}")
        for k, s in p["slots"].items():
            lim = f"{s.get('max', '?')}자" + (f" × {s['lines']}줄 이내" if s.get("type") == "list" else "")
            if s.get("type") == "chart": lim = f"차트: 범주 {s['categories']}개, 계열 {s['series']}개"
            if s.get("type") == "icon": lim = "아이콘 이름"
            print(f"  - {k} ({'필수' if s.get('required', True) else '선택'}, {lim}): {s.get('desc', '')}")

# ---------- 아이콘 ----------
IC = pathlib.Path("icons")
def ICONS(): return json.loads((IC / "_index.json").read_text(encoding="utf-8")) if (IC / "_index.json").exists() else {}
def set_icon(slide, pic, name, color):
    """그림 도형의 SVG를 icons/<name>.svg로 바꾼다. 자리·크기는 그대로, 색은 칸에 정해 둔 색으로 맞춘다."""
    svg = (IC / f"{name}.svg").read_text(encoding="utf-8")
    if color: svg = re.sub(r"#[0-9A-Fa-f]{6}\b", "#" + color, svg)
    from pptx.opc.package import Part
    pkg = slide.part.package
    rid = slide.part.relate_to(Part(pkg.next_partname("/ppt/media/image%d.svg"), "image/svg+xml", pkg, svg.encode("utf-8")), "http://schemas.openxmlformats.org/officeDocument/2006/relationships/image")
    for b in pic.xpath(".//*[local-name()='svgBlip']"): b.set(R + "embed", rid)
    for b in pic.xpath(".//a:blip"):
        if b.get(R + "embed"): del b.attrib[R + "embed"]                     # 예전 그림의 대체 이미지는 끊는다
def show_icons():
    for k, v in ICONS().items(): print(f"  {k}: {v}")

# ---------- fill ----------
def fill(plan_path, out_path):
    plan = json.loads(pathlib.Path(plan_path).read_text(encoding="utf-8"))
    meta = {p["id"]: p for p in json.loads(META.read_text(encoding="utf-8"))["patterns"]}
    errs = []
    for n, s in enumerate(plan["slides"], 1):                               # 먼저 전부 검사한다
        p = meta.get(s["pattern"])
        if not p: errs.append(f"{n}장: 없는 패턴 {s['pattern']}"); continue
        for k, sl in p["slots"].items():
            v = s["slots"].get(k)
            if k == "source" and s.get("source"): continue
            if v is None:
                if sl.get("required", True): errs.append(f"{n}장({p['id']}): 필수 칸 {k}가 비었음")
                continue
            if sl.get("type") == "icon":
                if v not in ICONS(): errs.append(f"{n}장: {k}에 없는 아이콘 {v} (python3 scripts/decklib.py icons)")
                continue
            if sl.get("type") == "chart":
                if len(v["categories"]) != sl["categories"] or len(v["series"]) != sl["series"]:
                    errs.append(f"{n}장: 차트 {k}는 범주 {sl['categories']}개·계열 {sl['series']}개여야 함")
                continue
            lines = v if isinstance(v, list) else [v]
            if sl.get("type") == "list" and len(lines) > sl.get("lines", 9): errs.append(f"{n}장: {k}는 {sl['lines']}줄 이내 (지금 {len(lines)}줄)")
            if sl.get("type") != "list" and isinstance(v, list): errs.append(f"{n}장: {k}는 한 덩어리 글자여야 함")
            for ln in lines:
                if len(str(ln)) > sl.get("max", 999): errs.append(f"{n}장: {k}가 {sl['max']}자를 넘음({len(str(ln))}자): {ln}")
        for k in s["slots"]:
            if k not in p["slots"]: errs.append(f"{n}장({p['id']}): 없는 칸 {k}")
    if errs: sys.exit("[plan.json 오류]\n" + "\n".join(errs))
    prs = Presentation(str(LIB)); base = len(prs.slides)
    for s in plan["slides"]:
        p = meta[s["pattern"]]; sl = clone_slide(prs, prs.slides[p["index"]])
        for k, d in p["slots"].items():
            v = s["slots"].get(k); el = by_id(sl, d["shape"])
            if el is None or (k == "source" and s.get("source")): continue
            if v is None:
                for sid in [d["shape"]] + d.get("with", []):               # 안 쓰는 선택 칸은 딸린 도형과 함께 지운다
                    e = by_id(sl, sid)
                    if e is not None: e.getparent().remove(e)
            elif d.get("type") == "icon": set_icon(sl, el, v, d.get("color"))
            elif d.get("type") == "chart":
                data = CategoryChartData(); data.categories = v["categories"]
                for ser in v["series"]: data.add_series(ser["name"], ser["values"])
                ch = chart_of(sl, d["shape"]); ch.replace_data(data); ch.has_title = False
                try:
                    dl = ch.plots[0].data_labels; dl.number_format = v.get("format", "#,##0.##"); dl.number_format_is_linked = False
                except Exception: pass
                try: ch.value_axis.maximum_scale = None; ch.value_axis.minimum_scale = 0      # 원본 눈금 고정을 푼다
                except Exception: pass
            else: set_text(el, v)
        if s.get("source") and "source" in p["slots"]: set_text(by_id(sl, p["slots"]["source"]["shape"]), "자료: " + s["source"])
        elif s.get("source"):
            tb = sl.shapes.add_textbox(Inches(0.61), Inches(7.05), Inches(8), Inches(0.2)); tf = tb.text_frame
            tf.margin_left = tf.margin_top = tf.margin_bottom = 0; tf.word_wrap = True
            r = tf.paragraphs[0].add_run(); r.text = "자료: " + s["source"]; r.font.size = Pt(8)
    for _ in range(base): drop_slide(prs, 0)                                # 패턴 원본 장은 빼고 저장
    prs.save(out_path); sanitize(out_path)
    print(f"{out_path}: {len(prs.slides)}장 — " + ", ".join(s["pattern"] for s in plan["slides"]))

if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "dump": dump(sys.argv[2], [int(x) for x in sys.argv[3:]])
    elif cmd == "add": add(sys.argv[2], sys.argv[3])
    elif cmd == "rebuild":
        srcs = dict(a.split("=", 1) for a in sys.argv[2:]); idx = json.loads(pathlib.Path("patterns/_index.json").read_text(encoding="utf-8"))
        for f in (LIB, META):
            if f.exists(): f.unlink()
        for pid in idx["order"]:
            key = json.loads(pathlib.Path(f"patterns/{pid}.json").read_text(encoding="utf-8")).get("src")
            if key not in srcs: print(f"건너뜀: {pid} (원본 {key} 경로가 없음)"); continue
            add(srcs[key], f"patterns/{pid}.json")
    elif cmd == "list": show()
    elif cmd == "icons": show_icons()
    elif cmd == "fill": fill(sys.argv[2], sys.argv[3])
    else: print(__doc__)
