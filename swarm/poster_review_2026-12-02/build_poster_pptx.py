# Builds the SARD team poster starter on Pace Template 02 (48 x 36 in).
# Keeps the template header, logos, and bars; replaces the 4-column body with
# the table architecture (ARCHITECTURE_V2 / TEMPLATE_CHECK in this folder).
# Usage: python3 build_poster_pptx.py <template_without_column_outlines.pptx> <out.pptx>
# Every number traces to the record: see POSTER_SPEC_AND_RESEARCH_REVIEW_2026-12-02.md.
# LAYA item counts: swarm/math_audits/mmfb_resim_out.json (n 9,999).
import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.dml import MSO_LINE_DASH_STYLE
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION, XL_LABEL_POSITION, XL_MARKER_STYLE

SRC, OUT = sys.argv[1], sys.argv[2]
FONT = "Arial"
INK, GREY, FAINT = "1A1A1A", "595959", "767676"
PANEL, LINE, WHITE = "EEF1F4", "8C8C8C", "FFFFFF"
BLUE, BLUE_DK, BLUE_LT, ACC, ACC_T = "0072B2", "005A8C", "A6CDE6", "D55E00", "F9E7D9"
rgb = lambda h: RGBColor.from_string(h)

prs = Presentation(SRC)
slide = prs.slides[0]

# ---- 1. remove the template's body placeholders and its two loose text boxes
keep_ph = {150, 151, 153}
for sh in list(slide.shapes):
    if sh.is_placeholder and sh.placeholder_format.idx not in keep_ph:
        sh._element.getparent().remove(sh._element)
    elif sh.shape_type == 17 and sh.name in ("Text Placeholder 3", "Text Placeholder 14"):
        sh._element.getparent().remove(sh._element)

# ---- 2. header: fill the kept placeholders, keeping template run formatting
def set_ph(idx, text, size=None):
    ph = [s for s in slide.placeholders if s.placeholder_format.idx == idx][0]
    para = ph.text_frame.paragraphs[0]
    runs = para.runs
    runs[0].text = text
    for r in runs[1:]:
        r._r.getparent().remove(r._r)
    for extra in ph.text_frame.paragraphs[1:]:
        extra._p.getparent().remove(extra._p)
    if size:
        runs[0].font.size = Pt(size)
    runs[0].font.name = FONT

set_ph(153, "Multimodal Misinformation Detection: What Does Each Kind of Evidence Tell Us?", 56)
set_ph(151, "[CONFIRM AUTHORS] Ananya Ganni, Harika Etikela, Rafiul Haider, and Faculty Advisor Dr. Krishna Bathula", 40)
set_ph(150, "Seidenberg School of Computer Science & Information Systems, Pace University", 36)

# ---- helpers
def box(x, y, w, h, fill=None, line=None, lw=1.5, radius=0.18, dash=False, name=None):
    shp = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    shp.adjustments[0] = min(0.5, radius / min(w, h))
    if fill:
        shp.fill.solid(); shp.fill.fore_color.rgb = rgb(fill)
    else:
        shp.fill.background()
    if line:
        shp.line.color.rgb = rgb(line); shp.line.width = Pt(lw)
        if dash:
            shp.line.dash_style = MSO_LINE_DASH_STYLE.DASH
    else:
        shp.line.fill.background()
    shp.shadow.inherit = False
    if name:
        shp.name = name
    shp.text_frame.text = ""
    return shp

def text(x, y, w, h, paras, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, name=None, margin=0.0):
    """paras: list of paragraphs; each paragraph is a list of (text, size, bold, color) runs."""
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    for side in ("left", "right", "top", "bottom"):
        setattr(tf, f"margin_{side}", Inches(margin))
    for i, runs in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.line_spacing = 1.08
        for (t, size, bold, color) in runs:
            r = p.add_run(); r.text = t
            r.font.size = Pt(size); r.font.bold = bold; r.font.name = FONT
            r.font.color.rgb = rgb(color)
    if name:
        tb.name = name
    return tb

def one(t, size, bold=False, color=INK):
    return [[(t, size, bold, color)]]

# ---- geometry (inches). Content edges align with the template logos: 0.5 to 47.5.
L, R = 0.5, 47.5
LAB_X, LAB_W = 0.5, 5.2
AX_X, AX_W, AX_G = 5.95, 4.55, 0.25
PR_X = AX_X + 4 * AX_W + 3 * AX_G + 0.35          # 25.25
PR_W = R - PR_X                                   # 22.25
ax_x = lambda j: AX_X + j * (AX_W + AX_G)

# ---- 3. claim band
band = box(L, 5.85, R - L, 4.3, fill=BLUE_DK, radius=0.3, name="Claim band")
text(L, 5.85, R - L, 4.3,
     [[("A misinformation score is only as strong", 120, True, WHITE)],
      [("as the axis it does not report.", 120, True, WHITE)]],
     align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, name="Claim")

# ---- 4. table header
HDR_Y = 10.45
text(LAB_X, HDR_Y, LAB_W, 1.9, [[("Three detectors,", 32, True, INK)], [("three ways to fail", 32, True, INK)]],
     anchor=MSO_ANCHOR.MIDDLE, name="Grid heading")
axes = [("Evidence kind", "What may it look at?"), ("Decision form", "How does it decide?"),
        ("Claim form", "What does it claim?"), ("Transfer kind", "How far from home?")]
for j, (a, q) in enumerate(axes):
    text(ax_x(j), HDR_Y, AX_W, 1.9, [[(a, 34, True, INK)], [(q, 24, False, GREY)]],
         align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, name=f"Axis {a}")
text(PR_X + 0.3, HDR_Y, PR_W - 0.3, 1.9, [[("The proof", 34, True, INK)],
     [("Every number sits at the end of its own row.", 24, False, GREY)]],
     anchor=MSO_ANCHOR.MIDDLE, name="Proof heading")

# ---- 5. the three track rows
rows = [
    ("Text", ["SVM + DistilBERT,", "trained on WELFake"],
     ["The article's|words", "Score, then|cut at 0.5", "Accuracy at home,|read abroad", "New source;|short claims"],
     2, "Confidence did|not travel", 12.45, 4.55),
    ("Image", ["CLIP + DINOv2 fusion,", "trained on CIFAKE", "+ 6 generators"],
     ["Pixels only", "Score, then|threshold", "Ranking|(AUC)", "Held-out generator;|outside source"],
     3, "Best image size|reverses", 17.25, 4.55),
    ("Combined (LAYA)", ["Small vision-language", "model; MMFakeBench,", "NewsCLIPpings, VERITE"],
     ["Image + caption,|plus retrieved text", "Typed questions;|may say 'uncertain'", "Macro-F1; risk on|decided items", "New source,|same task"],
     0, "Signal on 1 of|3 benchmarks", 22.05, 5.5),
]
for (name, sub, cells, acc, tag, y, h) in rows:
    box(LAB_X, y, LAB_W, h, fill=PANEL, name=f"{name} label panel")
    text(LAB_X + 0.3, y, LAB_W - 0.4, h,
         [[(name, 36, True, INK)]] + [[(s, 24, False, GREY)] for s in sub],
         anchor=MSO_ANCHOR.MIDDLE, name=f"{name} label")
    for j, c in enumerate(cells):
        x = ax_x(j)
        lines = c.split("|")
        if j == acc:
            box(x, y, AX_W, h, fill=ACC_T, line=ACC, lw=8, name=f"{name} failure cell")
            paras = [[(l, 26, False, INK)] for l in lines] + [[(" ", 12, False, INK)]]
            tl = tag.split("|")
            paras += [[("▲ " + tl[0], 26, True, INK)]] + [[(t2, 26, True, INK)] for t2 in tl[1:]]
        else:
            box(x, y, AX_W, h, fill=WHITE, line=LINE, lw=1.5, name=f"{name} cell {j+1}")
            paras = [[(l, 26, False, INK)] for l in lines]
        text(x + 0.15, y, AX_W - 0.3, h, paras, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE,
             name=f"{name} cell {j+1} text")
    box(PR_X, y, PR_W, h, fill=PANEL, name=f"{name} proof panel")

# ---- chart helpers
def style_chart(chart, legend=True):
    chart.font.name = FONT; chart.font.size = Pt(24); chart.font.color.rgb = rgb(INK)
    chart.has_title = False
    chart.has_legend = legend
    if legend:
        chart.legend.position = XL_LEGEND_POSITION.BOTTOM
        chart.legend.include_in_layout = False
        chart.legend.font.size = Pt(24); chart.legend.font.name = FONT

# ---- 6. proof: text track (clustered bar, ensemble against majority line)
y = 12.45
text(PR_X + 0.3, y + 0.15, PR_W - 0.6, 0.55,
     one("99.5% on its own data; at or below the majority line abroad.", 30, True), name="Text proof heading")
cd = CategoryChartData()
cd.categories = ["LIAR", "FakeNewsNet", "WELFake"]          # bar charts draw bottom-up
cd.add_series("Ensemble accuracy (%)", (51.0, 56.1, 99.5))
cd.add_series("Majority line (%)", (55.9, 57.5, 54.6))
gf = slide.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, Inches(PR_X + 0.2), Inches(y + 0.75),
                            Inches(13.8), Inches(3.7), cd)
gf.name = "Text chart"
ch = gf.chart; style_chart(ch)
plot = ch.plots[0]; plot.gap_width = 45; plot.overlap = -5
plot.has_data_labels = True
dl = plot.data_labels; dl.number_format = '0.0'; dl.number_format_is_linked = False
dl.position = XL_LABEL_POSITION.OUTSIDE_END; dl.font.size = Pt(24); dl.font.name = FONT
s_model, s_maj = plot.series
for i, col in enumerate([ACC, "6E6E6E", BLUE_DK]):
    pt = s_model.points[i]; pt.format.fill.solid(); pt.format.fill.fore_color.rgb = rgb(col)
s_model.format.fill.solid(); s_model.format.fill.fore_color.rgb = rgb(BLUE_DK)
for i, col in enumerate([ACC, "6E6E6E", BLUE_DK]):
    pt = s_model.points[i]; pt.format.fill.solid(); pt.format.fill.fore_color.rgb = rgb(col)
s_maj.format.fill.solid(); s_maj.format.fill.fore_color.rgb = rgb("CFCFCF")
va = ch.value_axis; va.minimum_scale = 0; va.maximum_scale = 115; va.visible = False
va.has_major_gridlines = False
ca = ch.category_axis; ca.tick_labels.font.size = Pt(24); ca.format.line.color.rgb = rgb(LINE)
text(PR_X + 14.4, y + 0.7, 7.6, 1.0, one("99.5%", 64, True, BLUE_DK), name="Text big 1")
text(PR_X + 14.4, y + 1.7, 7.6, 0.45, one("WELFake test, n = 9,552", 24, False, GREY))
text(PR_X + 14.4, y + 2.15, 7.6, 1.0, one("51.0%", 64, True, ACC), name="Text big 2")
text(PR_X + 14.4, y + 3.15, 7.6, 1.3, [[("LIAR short claims; majority line 55.9%.", 24, False, GREY)],
     [("Calibration error 0.005 to 0.018 at home, 0.23 to 0.43 abroad.", 24, False, GREY)]])

# ---- 7. proof: image track (slope chart)
y = 17.25
text(PR_X + 0.3, y + 0.15, PR_W - 0.6, 0.55,
     one("The best image size inside the benchmark is the worst outside it.", 30, True), name="Image proof heading")
cd = CategoryChartData()
cd.categories = ["32 px", "224 px"]
cd.add_series("Held-out generators", (0.693, 0.886))
cd.add_series("CIFAKE test (outside)", (0.818, 0.427))
cd.add_series("Chance", (0.5, 0.5))
gf = slide.shapes.add_chart(XL_CHART_TYPE.LINE_MARKERS, Inches(PR_X + 0.2), Inches(y + 0.75),
                            Inches(13.8), Inches(3.7), cd)
gf.name = "Image chart"
ch = gf.chart; style_chart(ch)
for s, col, show in zip(ch.plots[0].series, [BLUE, ACC, "8C8C8C"], [True, True, False]):
    s.smooth = False
    s.format.line.color.rgb = rgb(col); s.format.line.width = Pt(4.5 if show else 2)
    if show:
        s.marker.style = XL_MARKER_STYLE.CIRCLE; s.marker.size = 14
        s.marker.format.fill.solid(); s.marker.format.fill.fore_color.rgb = rgb(col)
        s.marker.format.line.color.rgb = rgb(col)
        s.data_labels.show_value = True; s.data_labels.number_format = '0.000'
        s.data_labels.number_format_is_linked = False
        lo_hi = [XL_LABEL_POSITION.BELOW, XL_LABEL_POSITION.ABOVE] if col == BLUE else [XL_LABEL_POSITION.ABOVE, XL_LABEL_POSITION.BELOW]
        for i in range(2):
            dlp = s.points[i].data_label
            dlp.position = lo_hi[i]; dlp.font.size = Pt(24); dlp.font.color.rgb = rgb(col)
            dlp.has_text_frame = False
        s.data_labels.font.size = Pt(24); s.data_labels.font.color.rgb = rgb(col)
    else:
        s.marker.style = XL_MARKER_STYLE.NONE
        s.format.line.dash_style = MSO_LINE_DASH_STYLE.DASH
va = ch.value_axis; va.minimum_scale = 0.3; va.maximum_scale = 1.0; va.major_unit = 0.1
va.has_major_gridlines = False; va.tick_labels.font.size = Pt(24); va.format.line.color.rgb = rgb(LINE)
va.tick_labels.number_format = '0.0'; va.tick_labels.number_format_is_linked = False
ca = ch.category_axis; ca.tick_labels.font.size = Pt(24); ca.format.line.color.rgb = rgb(LINE)
text(PR_X + 14.4, y + 0.8, 7.6, 1.0, one("0.886", 64, True, BLUE_DK), name="Image big 1")
text(PR_X + 14.4, y + 1.85, 7.6, 0.45, one("AUC, held-out generators, 224 px", 24, False, GREY))
text(PR_X + 14.4, y + 2.45, 7.6, 1.0, one("0.427", 64, True, ACC), name="Image big 2")
text(PR_X + 14.4, y + 3.5, 7.6, 0.9, one("AUC, CIFAKE test: same model, same size, below chance", 24, False, GREY))

# ---- 8. proof: LAYA (ranking line + 9,999-item bar + the three standard numbers)
y = 22.05
text(PR_X + 0.3, y + 0.15, PR_W - 0.6, 0.55,
     one("Ranking AUC 0.84 on MMFakeBench; 0.47 to 0.54 on the other two.", 30, True), name="LAYA proof heading")
text(PR_X + 0.3, y + 0.72, PR_W - 0.6, 0.45,
     one("MMFakeBench test, n = 9,999, scored once. Forced to choose: macro-F1 0.6020 (baseline 0.2037).", 24, False, GREY))
cd = CategoryChartData()
cd.categories = ["Items"]
segs = [("Decided, right: 4,070", 4070, BLUE_DK, WHITE), ("Decided, wrong: 2,303", 2303, "6E6E6E", WHITE),
        ("Held back as 'uncertain', right: 2,059", 2059, BLUE_LT, INK), ("Held back, wrong: 1,567", 1567, "D9D9D9", INK)]
for nm, v, _, _ in segs:
    cd.add_series(nm, (v,))
gf = slide.shapes.add_chart(XL_CHART_TYPE.BAR_STACKED_100, Inches(PR_X + 0.2), Inches(y + 1.2),
                            Inches(PR_W - 0.4), Inches(2.1), cd)
gf.name = "LAYA bar"
ch = gf.chart; style_chart(ch)
ch.plots[0].gap_width = 25; ch.plots[0].overlap = 100
for s, (nm, v, col, lab) in zip(ch.plots[0].series, segs):
    s.format.fill.solid(); s.format.fill.fore_color.rgb = rgb(col)
ch.value_axis.visible = False; ch.value_axis.has_major_gridlines = False
ch.category_axis.visible = False
nums = [("63.7%", "decided (6,373 of 9,999)"),
        ("2,059", "right answers held back as 'uncertain'"),
        ("0.361", "error on decided items [0.350, 0.373]; arithmetic, no target was registered")]
cw = (PR_W - 0.6) / 3
for k, (v, cap) in enumerate(nums):
    text(PR_X + 0.3 + k * cw, y + 3.35, cw - 0.3, 0.95, one(v, 60, True, INK), name=f"LAYA big {k+1}")
    text(PR_X + 0.3 + k * cw, y + 4.3, cw - 0.3, 1.1, one(cap, 24, False, GREY))

# ---- 9. literature row
y, h = 27.8, 1.9
box(LAB_X, y, LAB_W, h, line=LINE, dash=True, name="Review label")
text(LAB_X + 0.3, y, LAB_W - 0.4, h, [[("Typical reviewed", 26, True, FAINT)], [("system (SpotFake, EANN)", 24, False, FAINT)]],
     anchor=MSO_ANCHOR.MIDDLE)
for j, c in enumerate(["Image + caption", "Direct label", "Accuracy at home", "None tested"]):
    box(ax_x(j), y, AX_W, h, line=LINE, dash=True, name=f"Review cell {j+1}")
    text(ax_x(j) + 0.15, y, AX_W - 0.3, h, one(c, 26, False, FAINT), align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
box(PR_X, y, PR_W, h, line=LINE, dash=True, name="Review proof")
text(PR_X + 0.3, y, PR_W - 0.6, h,
     one("Our review: [N] studies on a 37-field form. Abstention reported in [k] of [N]. (Fill or delete before print.)", 26, False, FAINT),
     anchor=MSO_ANCHOR.MIDDLE, name="Review proof text")

# ---- 10. bottom band
y = 30.05
box(L, y, ax_x(3) + AX_W - L, 4.4, fill=WHITE, line=LINE, lw=2, name="Rule box")
text(L + 0.5, y, ax_x(3) + AX_W - L - 1.0, 4.4,
     [[("Print the row beside the number:", 60, True, INK)],
      [("evidence kind, decision form, claim form, transfer kind.", 44, True, BLUE_DK)]],
     anchor=MSO_ANCHOR.MIDDLE, name="Rule")
lim = ["MMD-Agent scores 0.615 on MMFakeBench, above our 0.6020.",
       "MMFakeBench test set scored once (n = 9,999), now closed.",
       "Image track: two outside sources only.",
       "Review: second human check of extracted fields not yet done.",
       "Ranking fix: registered, not yet run."]
tb = text(PR_X, y, 14.4, 3.2, [[("Limits", 26, True, INK)]] + [[("• " + t, 24, False, INK)] for t in lim],
          name="Limits")
text(PR_X, y + 3.25, 14.4, 1.15,
     one("References: Chow 1970; Geifman and El-Yaniv 2017; Ojha et al. 2023; Shu et al. 2018. Full list behind the QR code.", 24, False, GREY),
     name="References")
for k, lab in enumerate(["Live demo", "Paper and code"]):
    qx = 40.1 + k * 3.85
    box(qx, y + 0.1, 3.3, 3.3, fill=WHITE, line=INK, lw=2, radius=0.05, name=f"QR placeholder {k+1}")
    text(qx, y + 0.1, 3.3, 3.3, one("QR", 40, True, GREY), align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    text(qx - 0.2, y + 3.5, 3.7, 0.5, one(lab, 24, True, INK), align=PP_ALIGN.CENTER)

prs.save(OUT)
print("saved", OUT)
