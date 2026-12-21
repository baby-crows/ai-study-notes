#!/usr/bin/env python3
"""deck.json -> deck.pptx. 디자인은 여기서 고정한다(모델이 매번 다르게 그리지 않게)."""
import json, sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

spec = json.load(open(sys.argv[1], encoding="utf-8"))
for i, s in enumerate(spec["slides"], 1):
    assert len(s["bullets"]) <= 4, f"{i}장: bullets가 4개를 넘음"
    for b in s["bullets"]:
        assert len(b) <= 40, f"{i}장: 40자를 넘는 줄: {b}"

INK, ACCENT, MUTED = RGBColor(0x11, 0x11, 0x11), RGBColor(0x00, 0x47, 0xFF), RGBColor(0x5C, 0x5C, 0x57)
prs = Presentation(); prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
blank = prs.slide_layouts[6]

def text(slide, x, y, w, h, s, size, color=INK, bold=False):
    tf = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h)).text_frame
    tf.word_wrap = True
    r = tf.paragraphs[0].add_run(); r.text = s
    r.font.size, r.font.bold, r.font.color.rgb = Pt(size), bold, color
    return tf

s = prs.slides.add_slide(blank)
text(s, 0.8, 2.6, 11.7, 1.5, spec["title"], 40, bold=True)
text(s, 0.8, 4.1, 11.7, 1.0, spec.get("subtitle", ""), 18, MUTED)
for n, sl in enumerate(spec["slides"], 1):
    s = prs.slides.add_slide(blank)
    bar = s.shapes.add_shape(1, Inches(0.8), Inches(0.7), Inches(0.9), Inches(0.06))
    bar.fill.solid(); bar.fill.fore_color.rgb = ACCENT; bar.line.fill.background()
    text(s, 0.8, 0.9, 11.7, 1.6, sl["headline"], 28, bold=True)
    tf = text(s, 0.8, 2.8, 11.7, 3.6, "", 20)
    for i, b in enumerate(sl["bullets"]):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        r = p.add_run(); r.text = "— " + b; r.font.size = Pt(20); r.font.color.rgb = INK
        p.space_after = Pt(14)
    text(s, 0.8, 6.8, 10.5, 0.4, "출처: " + sl.get("source", ""), 10, MUTED)
    text(s, 12.0, 6.8, 0.6, 0.4, str(n), 10, MUTED)
prs.save(sys.argv[2]); print(f"{sys.argv[2]}: {len(spec['slides']) + 1}장")
