#!/usr/bin/env python3
"""deck.json -> deck.pptx
  python3 scripts/make_deck.py out/deck.json out/deck.pptx
templates/base.pptx 가 있으면 그 템플릿의 레이아웃에 채우고, 없으면 기본 디자인으로 그린다.
장표 종류(kind): bullets(기본) | two_col | table | chart
  bullets : {"headline", "bullets":[...]}
  two_col : {"headline", "left":{"title","bullets"}, "right":{"title","bullets"}}
  table   : {"headline", "columns":[...], "rows":[[...],...]}
  chart   : {"headline", "chart":{"type":"bar|line", "categories":[...], "series":[{"name","values":[...]}], "unit":"..."}}
공통: "source"(출처), "takeaway"(선택, 한 줄 시사점)
"""
import json, pathlib, sys
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION
from pptx.util import Emu, Inches, Pt

spec = json.load(open(sys.argv[1], encoding="utf-8"))
TPL = pathlib.Path("templates/base.pptx")

# ---- 내용 규칙 검사: 어기면 여기서 멈추고, Claude가 JSON을 고쳐 다시 실행한다 ----
def check(i, s):
    kind = s.get("kind", "bullets")
    assert 10 <= len(s["headline"]) <= 60, f"{i}장: headline은 10~60자의 결론 문장이어야 함"
    groups = {"bullets": [s.get("bullets", [])],
              "two_col": [s.get("left", {}).get("bullets", []), s.get("right", {}).get("bullets", [])]}.get(kind, [])
    for g in groups:
        assert 1 <= len(g) <= 4, f"{i}장: 묶음마다 bullets는 1~4개"
        for b in g: assert len(b) <= 40, f"{i}장: 40자를 넘는 줄: {b}"
    if kind == "table":
        assert len(s["rows"]) <= 7 and len(s["columns"]) <= 5, f"{i}장: 표는 7행 5열 이내"
        assert all(len(r) == len(s["columns"]) for r in s["rows"]), f"{i}장: 행과 열 개수가 다름"
    if kind == "chart":
        c = s["chart"]
        assert all(len(x["values"]) == len(c["categories"]) for x in c["series"]), f"{i}장: 차트 값 개수가 범주와 다름"
    assert s.get("source"), f"{i}장: source(출처)가 없음"
for i, s in enumerate(spec["slides"], 1): check(i, s)

prs = Presentation(str(TPL)) if TPL.exists() else Presentation()
if not TPL.exists(): prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
W, H = prs.slide_width, prs.slide_height
INK, MUTED, ACCENT = RGBColor(0x11, 0x11, 0x11), RGBColor(0x5C, 0x5C, 0x57), RGBColor(0x00, 0x47, 0xFF)

def find_layout(*wanted):
    """이름에 wanted가 들어간 레이아웃을 찾는다. templates/map.json이 있으면 그 지정을 먼저 쓴다."""
    m = pathlib.Path("templates/map.json")
    mapping = json.loads(m.read_text(encoding="utf-8")) if m.exists() else {}
    for key in wanted:
        name = mapping.get(key, key).lower()
        for lay in prs.slide_layouts:
            if name in lay.name.lower(): return lay
    return prs.slide_layouts[len(prs.slide_layouts) - 1]

def ph(slide, *types):
    for p in slide.placeholders:
        t = str(p.placeholder_format.type)
        if any(x in t for x in types): return p
    return None

def box(slide, x, y, w, h, text, size, color=INK, bold=False):
    tf = slide.shapes.add_textbox(x, y, w, h).text_frame; tf.word_wrap = True
    r = tf.paragraphs[0].add_run(); r.text = text
    r.font.size, r.font.bold, r.font.color.rgb = Pt(size), bold, color
    return tf

def fill_bullets(tf, bullets, size=18, heading=None):
    first = True
    if heading:
        tf.paragraphs[0].text = heading; tf.paragraphs[0].runs[0].font.bold = True
        tf.paragraphs[0].runs[0].font.size = Pt(size); first = False
    for b in bullets:
        p = tf.paragraphs[0] if first else tf.add_paragraph(); first = False
        p.text = b; p.space_after = Pt(10)
        for r in p.runs: r.font.size = Pt(size)

def body_rect(slide):
    """본문 자리의 위치·크기를 얻고 그 자리(placeholder)는 지운다. 표·차트를 그 자리에 넣기 위해서다."""
    p = ph(slide, "OBJECT", "BODY")
    if p is not None:
        r = (p.left, p.top, p.width, p.height); p._element.getparent().remove(p._element); return r
    return (int(W * 0.06), int(H * 0.30), int(W * 0.88), int(H * 0.52))

def add_slide(s, n):
    kind = s.get("kind", "bullets")
    lay = {"bullets": find_layout("bullets", "title and content"),
           "two_col": find_layout("two_col", "two content", "comparison"),
           "table":   find_layout("table", "title only", "title and content"),
           "chart":   find_layout("chart", "title only", "title and content")}[kind] if TPL.exists() else prs.slide_layouts[6]
    sl = prs.slides.add_slide(lay)
    title = ph(sl, "TITLE")
    if title is not None: title.text = s["headline"]
    else:
        bar = sl.shapes.add_shape(1, int(W * 0.06), int(H * 0.09), Inches(0.9), Inches(0.06))
        bar.fill.solid(); bar.fill.fore_color.rgb = ACCENT; bar.line.fill.background()
        box(sl, int(W * 0.06), int(H * 0.12), int(W * 0.88), int(H * 0.2), s["headline"], 28, bold=True)

    if kind == "bullets":
        body = ph(sl, "OBJECT", "BODY")
        tf = body.text_frame if body is not None else box(sl, *body_rect(sl), "", 20)
        fill_bullets(tf, s["bullets"], 20)
    elif kind == "two_col":
        bodies = [p for p in sl.placeholders if any(x in str(p.placeholder_format.type) for x in ("OBJECT",))][:2]
        if len(bodies) < 2:
            x, y, w, h = body_rect(sl); half = int(w * 0.47)
            tfs = [box(sl, x, y, half, h, "", 18), box(sl, x + w - half, y, half, h, "", 18)]
        else: tfs = [b.text_frame for b in bodies]
        for tf, col in zip(tfs, (s["left"], s["right"])): fill_bullets(tf, col["bullets"], 18, col.get("title"))
        for p in list(sl.placeholders):          # 쓰지 않은 소제목 자리는 지운다
            if "BODY" in str(p.placeholder_format.type) and not p.text_frame.text: p._element.getparent().remove(p._element)
    elif kind == "table":
        x, y, w, h = body_rect(sl); rows, cols = len(s["rows"]) + 1, len(s["columns"])
        t = sl.shapes.add_table(rows, cols, x, y, w, min(h, Emu(Inches(0.5)) * rows)).table
        for c, name in enumerate(s["columns"]): t.cell(0, c).text = name
        for r, row in enumerate(s["rows"], 1):
            for c, v in enumerate(row): t.cell(r, c).text = str(v)
        for r in range(rows):
            for c in range(cols):
                for p in t.cell(r, c).text_frame.paragraphs:
                    for run in p.runs: run.font.size = Pt(14)
    elif kind == "chart":
        x, y, w, h = body_rect(sl); c = s["chart"]; data = CategoryChartData(); data.categories = c["categories"]
        for ser in c["series"]: data.add_series(ser["name"], ser["values"])
        ctype = XL_CHART_TYPE.LINE_MARKERS if c.get("type") == "line" else XL_CHART_TYPE.COLUMN_CLUSTERED
        ch = sl.shapes.add_chart(ctype, x, y, w, h, data).chart
        ch.has_legend = len(c["series"]) > 1
        if ch.has_legend: ch.legend.position = XL_LEGEND_POSITION.BOTTOM; ch.legend.include_in_layout = False
        plot = ch.plots[0]; plot.has_data_labels = True; plot.data_labels.font.size = Pt(12)
        ch.value_axis.has_major_gridlines = False; ch.value_axis.visible = False
        ch.category_axis.tick_labels.font.size = Pt(12)

    foot = "출처: " + s["source"] + (("   |   " + s["takeaway"]) if s.get("takeaway") else "")
    box(sl, int(W * 0.06), int(H * 0.915), int(W * 0.82), Inches(0.35), foot, 10, MUTED)

# 표지
cover = prs.slides.add_slide(find_layout("cover", "title slide") if TPL.exists() else prs.slide_layouts[6])
t, sub = ph(cover, "TITLE"), ph(cover, "SUBTITLE")
if t is not None: t.text = spec["title"]
else: box(cover, int(W * 0.06), int(H * 0.35), int(W * 0.88), int(H * 0.2), spec["title"], 40, bold=True)
if sub is not None: sub.text = spec.get("subtitle", "")
else: box(cover, int(W * 0.06), int(H * 0.55), int(W * 0.88), int(H * 0.1), spec.get("subtitle", ""), 18, MUTED)
for n, s in enumerate(spec["slides"], 1): add_slide(s, n)
prs.save(sys.argv[2])
print(f"{sys.argv[2]}: {len(spec['slides']) + 1}장 ({'템플릿 ' + str(TPL) if TPL.exists() else '기본 디자인'})")
