#!/usr/bin/env python3
"""deck.json -> deck.pptx
  python3 scripts/make_deck.py out/deck.json out/deck.pptx

templates/base.pptx 가 있으면 그 템플릿(마스터·레이아웃·테마 색·글꼴) 위에 그리고,
없으면 같은 구조를 기본 디자인으로 그린다. 템플릿은 scripts/template_extract.py 로 만든다.

장표 종류(kind). 내용의 모양에 맞는 것을 고른다:
  summary : {"blocks":[{"lead":"굵은 한 문장","bullets":[...]}]}             글로 쓰는 요약 장
  matrix  : {"columns":[...],"rows":[[...]],"highlight_col":2}                항목×기준 표 (첫 열이 행 이름)
  compare : {"left":{"title","bullets"},"right":{...},"highlight":"right"}    두 쪽 대비
  chart   : {"chart":{"title","type":"bar|line","categories","series"},
             "panel":{"title","bullets"}}                                     숫자 + 오른쪽 해석
  flow    : {"steps":[{"title","bullets"}],"panel":{"title","bullets"}}       단계 흐름 + 오른쪽 해석
공통: "headline"(결론 문장, 필수), "tag"(제목 앞 분류, 선택), "subtitle"(선택),
      "source"(필수), "notes"(각주 목록, 선택)
글머리표가 "[라벨] 내용" 꼴이면 라벨을 굵게 쓴다.
"""
import json, pathlib, re, sys
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

spec = json.load(open(sys.argv[1], encoding="utf-8"))
TDIR = pathlib.Path("templates"); TPL = TDIR / "base.pptx"
ALIAS = {"bullets": "summary", "two_col": "compare", "table": "matrix"}   # 예전 이름도 받는다

# ---------- 1. 내용 규칙 검사: 어기면 멈추고, Claude가 JSON을 고쳐 다시 실행한다 ----------
def fail(i, msg): sys.exit(f"[deck.json 오류] {i}장: {msg}")
def check_bullets(i, bl, n=5, width=48):
    if not 1 <= len(bl) <= n: fail(i, f"글머리표는 묶음당 1~{n}개 (지금 {len(bl)}개)")
    for b in bl:
        if len(b) > width: fail(i, f"{width}자를 넘는 줄({len(b)}자): {b}")
def check(i, s):
    k = s["kind"] = ALIAS.get(s.get("kind", "summary"), s.get("kind", "summary"))
    if not 12 <= len(s.get("headline", "")) <= 70: fail(i, "headline은 12~70자의 결론 문장")
    if not s.get("source"): fail(i, "source(출처)가 없음")
    if k == "summary":
        if "bullets" in s: s["blocks"] = [{"lead": "", "bullets": s.pop("bullets")}]
        if not 1 <= len(s["blocks"]) <= 4: fail(i, "blocks는 1~4개")
        for b in s["blocks"]:
            if len(b.get("lead", "")) > 90: fail(i, "lead는 90자 이내")
            check_bullets(i, b.get("bullets", ["-"]), 4, 80)
    elif k == "matrix":
        if not (2 <= len(s["columns"]) <= 5 and 2 <= len(s["rows"]) <= 7): fail(i, "표는 2~5열, 2~7행")
        for r in s["rows"]:
            if len(r) != len(s["columns"]): fail(i, f"행의 칸 수가 열 수와 다름: {r}")
            for c in r:
                if len(str(c)) > 60: fail(i, f"칸 하나는 60자 이내: {c}")
    elif k == "compare":
        for side in ("left", "right"): check_bullets(i, s[side]["bullets"], 5, 44)
    elif k == "chart":
        c = s["chart"]
        if not 2 <= len(c["categories"]) <= 8: fail(i, "차트 범주는 2~8개")
        for x in c["series"]:
            if len(x["values"]) != len(c["categories"]): fail(i, "차트 값 개수가 범주 수와 다름")
        if "panel" in s: check_bullets(i, s["panel"]["bullets"], 4, 40)
    elif k == "flow":
        if not 3 <= len(s["steps"]) <= 5: fail(i, "steps는 3~5개")
        for st in s["steps"]: check_bullets(i, st["bullets"], 3, 30)
        if "panel" in s: check_bullets(i, s["panel"]["bullets"], 4, 40)
    else: fail(i, f"모르는 kind: {k}")
for i, s in enumerate(spec["slides"], 1): check(i, s)

# ---------- 2. 템플릿·색 ----------
use_tpl = TPL.exists()
prs = Presentation(str(TPL)) if use_tpl else Presentation()
if not use_tpl: prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
info = json.loads((TDIR / "layouts.json").read_text(encoding="utf-8")) if (TDIR / "layouts.json").exists() else {}
conf = json.loads((TDIR / "map.json").read_text(encoding="utf-8")) if (TDIR / "map.json").exists() else {}
tc = info.get("theme", {}).get("colors", {})
def rgb(key, default): return RGBColor.from_string(conf.get("colors", {}).get(key) or default)
BLUE = rgb("accent", tc.get("accent3", "1F4FD8"))      # 강조
DARK = rgb("dark", tc.get("accent1", "0B1F3A"))        # 표 머리, 진한 막대
PALE = rgb("pale", "DCE5FF")                           # 강조 칸 바탕
GREY = rgb("grey", "EDEDED")                           # 해석 패널 바탕
LINE = rgb("line", "9A9A9A"); INK = RGBColor(0, 0, 0); MUTED = RGBColor(0x55, 0x55, 0x55); WHITE = RGBColor(255, 255, 255)
LAY = {"cover": "Title", "content": "Default", "end": "End", **conf.get("layouts", {})}

def layout(key):
    if use_tpl:
        for lay in prs.slide_layouts:
            if lay.name.strip().lower() == LAY[key].strip().lower(): return lay
        if key == "end": return None
    return prs.slide_layouts[6 if not use_tpl else 1]

# 본문 영역(인치). 템플릿의 제목 자리에서 왼쪽 여백과 너비를 따온다.
L, Wd, TOP, BOT = 0.61, 12.12, 1.62, 6.5
if use_tpl:
    for p in layout("content").placeholders:
        if "TITLE" in str(p.placeholder_format.type): L, Wd = p.left / 914400, p.width / 914400

# ---------- 3. 그리기 도구 ----------
def I(v): return Inches(v)
def runs(p, text, size, color=INK, bold=False):
    """'[라벨] 내용' 꼴이면 라벨만 굵게."""
    m = re.match(r"^(\[[^\]]+\])\s*(.*)$", text)
    parts = [(m.group(1) + " ", True), (m.group(2), bold)] if m else [(text, bold)]
    for t, b in parts:
        r = p.add_run(); r.text = t; r.font.size = Pt(size); r.font.bold = b; r.font.color.rgb = color

def text(sl, x, y, w, h, lines, size=12, color=INK, bold=False, bullet=False, align=None, anchor=MSO_ANCHOR.TOP, gap=4):
    tb = sl.shapes.add_textbox(I(x), I(y), I(w), I(h)); tf = tb.text_frame; tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0; tf.vertical_anchor = anchor
    for n, ln in enumerate([lines] if isinstance(lines, str) else lines):
        p = tf.paragraphs[0] if n == 0 else tf.add_paragraph()
        if align: p.alignment = align
        p.space_after = Pt(gap)
        runs(p, ("•  " if bullet else "") + str(ln), size, color, bold)
    return tb

def rule(sl, x, y, w, color=LINE, weight=0.75):
    c = sl.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, I(x), I(y), I(x + w), I(y)); c.line.color.rgb = color; c.line.width = Pt(weight)
def vrule(sl, x, y, h, color=LINE):
    c = sl.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, I(x), I(y), I(x), I(y + h)); c.line.color.rgb = color; c.line.width = Pt(0.75)

def block(sl, x, y, w, h, fill, label=None, size=12, color=WHITE, shape=MSO_SHAPE.RECTANGLE, bold=True):
    s = sl.shapes.add_shape(shape, I(x), I(y), I(w), I(h)); s.fill.solid(); s.fill.fore_color.rgb = fill; s.line.fill.background(); s.shadow.inherit = False
    if label is not None:
        tf = s.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        tf.margin_left = tf.margin_right = I(0.08); tf.margin_top = tf.margin_bottom = I(0.03)
        p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER; runs(p, label, size, color, bold)
    return s

def panel(sl, s, x, y, w, h):
    """오른쪽 해석 패널: 옅은 바탕 + 소제목 + 글머리표."""
    block(sl, x, y, w, h, GREY)
    text(sl, x + 0.2, y + 0.2, w - 0.4, 0.3, s["panel"].get("title", "시사점"), 13, bold=True)
    rule(sl, x + 0.2, y + 0.55, w - 0.4, INK)
    text(sl, x + 0.2, y + 0.7, w - 0.4, h - 0.9, s["panel"]["bullets"], 12, bullet=True, gap=10)

def frame(s, n):
    """제목, 부제, 출처, 각주, 쪽 번호. 모든 내용 장의 공통 틀."""
    sl = prs.slides.add_slide(layout("content"))
    title = next((p for p in sl.placeholders if "TITLE" in str(p.placeholder_format.type)), None)
    sub = next((p for p in sl.placeholders if "SUBTITLE" in str(p.placeholder_format.type)), None)
    if title is None: title = text(sl, L, 0.35, Wd, 0.8, "", 22)
    rule(sl, L, 1.36, Wd, INK, 0.5)
    tf = title.text_frame; p = tf.paragraphs[0]
    if s.get("tag"):
        r = p.add_run(); r.text = f"[{s['tag']}] "; r.font.color.rgb = BLUE
        if not use_tpl: r.font.size, r.font.bold = Pt(22), True
    r = p.add_run(); r.text = s["headline"]
    if not use_tpl: r.font.size, r.font.bold = Pt(22), True
    if sub is not None:
        if s.get("subtitle"): sub.text = s["subtitle"]
        else: sub._element.getparent().remove(sub._element)
    for p in list(sl.placeholders):            # 쓰지 않는 나머지 자리는 지운다
        if "BODY" in str(p.placeholder_format.type): p._element.getparent().remove(p._element)
    notes = [f"{k}. {v}" for k, v in enumerate(s.get("notes", []), 1)]
    text(sl, L, 7.02 - 0.16 * len(notes), 9.5, 0.2 + 0.16 * len(notes), notes + ["자료: " + s["source"]], 8, MUTED, gap=1)
    if not use_tpl: text(sl, L + Wd - 1, 7.02, 1, 0.2, str(n), 8, MUTED, align=PP_ALIGN.RIGHT)
    return sl

# ---------- 4. 장표 종류 ----------
def summary(sl, s):
    y = TOP; total = sum(1.2 + len(b["bullets"]) for b in s["blocks"]); unit = min(0.52, (BOT - TOP) / total)
    for b in s["blocks"]:
        if b.get("lead"):
            text(sl, L, y, Wd, unit, b["lead"], 16, bold=True); y += unit * 1.2
        text(sl, L + 0.15, y, Wd - 0.15, unit * len(b["bullets"]), b["bullets"], 14, bullet=True, gap=8)
        y += unit * len(b["bullets"]) + unit * 0.5

def matrix(sl, s):
    cols, rows = s["columns"], s["rows"]; n = len(cols)
    w0 = 2.2; ws = s.get("widths") or [w0] + [(Wd - w0) / (n - 1)] * (n - 1)
    xs = [L + sum(ws[:k]) for k in range(n)]
    hh = 0.42; rh = min(0.95, (BOT - TOP - hh) / len(rows)); hc = s.get("highlight_col")
    for k in range(1, n):                       # 머리: 진한 띠
        block(sl, xs[k] + 0.04, TOP, ws[k] - 0.08, hh, BLUE if k == hc else DARK, cols[k], 12)
    text(sl, xs[0], TOP, ws[0], hh, cols[0], 12, bold=True, anchor=MSO_ANCHOR.MIDDLE)
    if hc: block(sl, xs[hc] + 0.04, TOP + hh, ws[hc] - 0.08, rh * len(rows), PALE)
    for r, row in enumerate(rows):
        y = TOP + hh + r * rh
        rule(sl, L, y + rh, Wd)
        text(sl, xs[0], y, ws[0] - 0.15, rh, str(row[0]), 12, bold=True, anchor=MSO_ANCHOR.MIDDLE)
        for k in range(1, n):
            text(sl, xs[k] + 0.14, y, ws[k] - 0.28, rh, str(row[k]), 12, BLUE if k == hc else INK, bold=(k == hc), anchor=MSO_ANCHOR.MIDDLE)

def compare(sl, s):
    half = (Wd - 0.5) / 2; h = BOT - TOP
    for k, side in enumerate(("left", "right")):
        x = L + k * (half + 0.5); d = s[side]; hot = s.get("highlight") == side
        block(sl, x, TOP, half, 0.45, BLUE if hot else DARK, d["title"], 13)
        if hot: block(sl, x, TOP + 0.45, half, h - 0.45, PALE)
        n = len(d["bullets"]); rh = min(0.85, (h - 0.6) / n)
        for j, b in enumerate(d["bullets"]):
            y = TOP + 0.6 + j * rh
            text(sl, x + 0.2, y, half - 0.4, rh, b, 13, bullet=True, anchor=MSO_ANCHOR.MIDDLE)
            if j < n - 1: rule(sl, x + 0.2, y + rh, half - 0.4)

def chart(sl, s):
    c = s["chart"]; has_p = "panel" in s; cw = Wd * (0.62 if has_p else 1.0)
    text(sl, L, TOP, cw, 0.3, c.get("title", ""), 13, bold=True); rule(sl, L, TOP + 0.36, cw, INK)
    data = CategoryChartData(); data.categories = c["categories"]
    for ser in c["series"]: data.add_series(ser["name"], ser["values"])
    kind = XL_CHART_TYPE.LINE_MARKERS if c.get("type") == "line" else XL_CHART_TYPE.COLUMN_CLUSTERED
    ch = sl.shapes.add_chart(kind, I(L), I(TOP + 0.5), I(cw), I(BOT - TOP - 0.5), data).chart
    ch.has_title = False; ch.has_legend = len(c["series"]) > 1
    if ch.has_legend:
        ch.legend.position = XL_LEGEND_POSITION.TOP; ch.legend.include_in_layout = False; ch.legend.font.size = Pt(11)
    plot = ch.plots[0]; plot.has_data_labels = True; plot.data_labels.font.size = Pt(12); plot.data_labels.font.bold = True
    if kind == XL_CHART_TYPE.COLUMN_CLUSTERED: plot.gap_width = 90
    fills = [BLUE, DARK, LINE]; hi = c.get("highlight")       # highlight: 강조할 범주 이름(계열이 하나일 때)
    for k, ser in enumerate(plot.series):
        col = fills[k % 3]
        if kind == XL_CHART_TYPE.COLUMN_CLUSTERED:
            ser.format.fill.solid(); ser.format.fill.fore_color.rgb = col if not hi else DARK
            if hi and hi in c["categories"]:
                pt = ser.points[c["categories"].index(hi)]; pt.format.fill.solid(); pt.format.fill.fore_color.rgb = BLUE
        else: ser.format.line.color.rgb = col; ser.format.line.width = Pt(2.25)
    ch.value_axis.visible = False; ch.value_axis.has_major_gridlines = False
    ch.category_axis.tick_labels.font.size = Pt(12); ch.category_axis.format.line.color.rgb = INK
    if has_p: panel(sl, s, L + cw + 0.35, TOP, Wd - cw - 0.35, BOT - TOP)

def flow(sl, s):
    has_p = "panel" in s; fw = Wd * (0.68 if has_p else 1.0); n = len(s["steps"]); sw = fw / n
    for k, st in enumerate(s["steps"]):
        x = L + k * sw
        block(sl, x, TOP, sw - 0.04, 0.6, BLUE if k == n - 1 else DARK, st["title"], 12,
              shape=MSO_SHAPE.PENTAGON if k == 0 else MSO_SHAPE.CHEVRON)
        text(sl, x + 0.12, TOP + 0.85, sw - 0.3, BOT - TOP - 0.9, st["bullets"], 12, bullet=True, gap=10)
        if k: vrule(sl, x, TOP + 0.8, BOT - TOP - 0.85)
    if has_p: panel(sl, s, L + fw + 0.3, TOP, Wd - fw - 0.3, BOT - TOP)

DRAW = {"summary": summary, "matrix": matrix, "compare": compare, "chart": chart, "flow": flow}

# ---------- 5. 조립 ----------
cover = prs.slides.add_slide(layout("cover"))
got = {str(p.placeholder_format.type).split(".")[-1].split(" ")[0]: p for p in cover.placeholders}
if "TITLE" in got: got["TITLE"].text = spec["title"]
else: text(cover, L, 2.6, Wd, 1.2, spec["title"], 36, bold=True)
if "SUBTITLE" in got: got["SUBTITLE"].text = spec.get("subtitle", "")
else: text(cover, L, 4.0, Wd, 0.5, spec.get("subtitle", ""), 16, MUTED)
for p in list(cover.placeholders):
    if not p.has_text_frame or not p.text_frame.text: p._element.getparent().remove(p._element)
for n, s in enumerate(spec["slides"], 2):
    DRAW[s["kind"]](frame(s, n), s)
if use_tpl and layout("end") is not None: prs.slides.add_slide(layout("end"))
prs.save(sys.argv[2])
print(f"{sys.argv[2]}: {len(prs.slides)}장 ({'템플릿 ' + str(TPL) if use_tpl else '기본 디자인'}) " + ", ".join(s["kind"] for s in spec["slides"]))
