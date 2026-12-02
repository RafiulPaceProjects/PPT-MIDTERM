# Builds the SARD team poster on Pace Template 02 WITHOUT changing the template:
# master, layout, header, logos, column outlines, section headings and their
# positions all stay as given. Content goes into the template's own body
# placeholders (inheriting the template's text style) plus figures placed
# inside the columns.
# Usage: python3 build_poster_pptx.py <Poster_Template_02.pptx (original)> <out.pptx>
# Numbers trace to the record (POSTER_SPEC_AND_RESEARCH_REVIEW_2026-12-02.md).
# LAYA item counts: swarm/math_audits/mmfb_resim_out.json (n 9,999).
# References come from finals/paper bibliography files only.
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
FONT = "Calibri"                       # the template's theme body font
INK, GREY = "1A1A1A", "595959"
PANEL, LINE, WHITE = "EEF1F4", "8C8C8C", "FFFFFF"
BLUE, BLUE_DK, BLUE_LT, ACC, ACC_T = "0072B2", "005A8C", "A6CDE6", "D55E00", "F9E7D9"
rgb = lambda h: RGBColor.from_string(h)

prs = Presentation(SRC)
slide = prs.slides[0]
ph = {s.placeholder_format.idx: s for s in slide.placeholders}

# ---------- helpers
def fill_ph(shape, paras, keep_first_run_format=False):
    """paras: list of paragraphs, each a list of (text, size_or_None, bold_or_None, color_or_None).
    None means inherit the template's style."""
    tf = shape.text_frame
    first_p = tf.paragraphs[0]
    for extra in tf.paragraphs[1:]:
        extra._p.getparent().remove(extra._p)
    for r in list(first_p.runs):
        r._r.getparent().remove(r._r)
    for i, runs in enumerate(paras):
        p = first_p if i == 0 else tf.add_paragraph()
        p.space_after = Pt(10)
        for (t, size, bold, color) in runs:
            r = p.add_run(); r.text = t
            if size: r.font.size = Pt(size)
            if bold is not None: r.font.bold = bold
            if color: r.font.color.rgb = rgb(color)

def set_header(idx, t, size):
    shp = ph[idx]
    runs = shp.text_frame.paragraphs[0].runs
    runs[0].text = t
    for r in runs[1:]:
        r._r.getparent().remove(r._r)
    runs[0].font.size = Pt(size)

def box(x, y, w, h, fill=None, line=None, lw=1.5, radius=0.15, name=None):
    shp = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    shp.adjustments[0] = min(0.5, radius / min(w, h))
    if fill:
        shp.fill.solid(); shp.fill.fore_color.rgb = rgb(fill)
    else:
        shp.fill.background()
    if line:
        shp.line.color.rgb = rgb(line); shp.line.width = Pt(lw)
    else:
        shp.line.fill.background()
    shp.shadow.inherit = False
    if name: shp.name = name
    return shp

def text(x, y, w, h, paras, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, name=None):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    for side in ("left", "right", "top", "bottom"):
        setattr(tf, f"margin_{side}", Inches(0.05))
    for i, runs in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        for (t, size, bold, color) in runs:
            r = p.add_run(); r.text = t
            r.font.size = Pt(size); r.font.bold = bold; r.font.name = FONT; r.font.color.rgb = rgb(color)
    if name: tb.name = name
    return tb

def style_chart(ch, legend=True):
    ch.font.name = FONT; ch.font.size = Pt(24); ch.font.color.rgb = rgb(INK)
    ch.has_title = False; ch.has_legend = legend
    if legend:
        ch.legend.position = XL_LEGEND_POSITION.BOTTOM; ch.legend.include_in_layout = False
        ch.legend.font.size = Pt(24); ch.legend.font.name = FONT

B = lambda t, s=None, c=None: (t, s, True, c)     # bold run
N = lambda t, s=None, c=None: (t, s, None, c)     # template-style run

# ---------- header (template placeholders, template position)
set_header(153, "Multimodal Misinformation Detection: What Does Each Kind of Evidence Tell Us?", 56)
set_header(151, "[CONFIRM AUTHORS] Ananya Ganni, Harika Etikela, Rafiul Haider, and Faculty Advisor Dr. Krishna Bathula", 40)
set_header(150, "Seidenberg School of Computer Science & Information Systems, Pace University", 40)

# ---------- column 1
fill_ph(ph[10], [
    [N("We built three misinformation detectors: one reads article text, one reads images, and one, LAYA, reads an image and its caption together. Each scored well on its own data and failed somewhere else, and each failed in a different place.")],
    [N("We describe every detector on four axes: what evidence it may look at, how it decides, what its number claims, and how far from its training data it was tested. On these axes the three failures do not overlap.")],
    [N("Our new part is a reporting standard for detectors that can answer 'uncertain': print the decided fraction, the correct answers held back, and the error on decided items, side by side.")],
])
fill_ph(ph[96], [
    [N("Many systems we reviewed, such as SpotFake and EANN, read image and caption, give a direct label, and report accuracy on their own collection, with no outside test.")],
    [N("Agent systems add retrieved evidence and typed questions. MMD-Agent scores 0.615 macro-F1 on MMFakeBench, above our 0.6020.")],
    [N("Answering only when sure has a long theory (Chow 1970; Geifman and El-Yaniv 2017), but the systems we reviewed seldom report what abstention does to their headline number.")],
    [N("Protocol: [N] studies, each extracted on a 37-field form. Second human check still pending.")],
])
ds = [s for s in slide.shapes if (not s.is_placeholder) and s.has_text_frame and s.text_frame.text.startswith("Type your text")][0]
fill_ph(ds, [
    [B("Text: ", 25), N("trained on WELFake only (test n = 9,552); tested on ISOT, FakeNewsNet (PolitiFact, n = 426), and LIAR short claims.", 25)],
    [B("Image: ", 25), N("CIFAKE (held-out n = 3,973) plus six GenImage generators, one held out each time; outside tests on CIFAKE test and StyleGAN faces; sizes 32 to 224 px.", 25)],
    [B("Combined: ", 25), N("MMFakeBench (test n = 9,999, scored once, now closed), NewsCLIPpings, VERITE. Source metadata is never shown to the model.", 25)],
])
for p in ds.text_frame.paragraphs:
    for r in p.runs:
        r.font.name = FONT

# ---------- column 1 extra: the typical reviewed system, as one row on the same four axes
TY = 22.7
text(0.75, TY, 10.5, 0.55, [[("A typical reviewed system, on the same four axes", 26, True, INK)]])
tw = (10.5 - 3 * 0.12) / 4
for j, (ax, v) in enumerate([("Evidence", "Image + caption"), ("Decision", "Direct label"),
                              ("Claim", "Accuracy at home"), ("Transfer", "None tested")]):
    x = 0.75 + j * (tw + 0.12)
    b = box(x, TY + 0.65, tw, 1.75, fill=WHITE, line=LINE, lw=1.5, name=f"Typical {ax}")
    b.line.dash_style = MSO_LINE_DASH_STYLE.DASH
    text(x + 0.05, TY + 0.65, tw - 0.1, 1.75, [[(ax, 24, True, GREY)], [(v, 24, False, INK)]],
         align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

# ---------- column 2 top: our standard (space above METHODOLOGY)
box(12.75, 6.3, 10.5, 7.3, fill=WHITE, line=BLUE_DK, lw=4, name="Standard box")
text(13.05, 6.45, 9.9, 7.0, [
    [("Our standard for detectors that can say 'uncertain'", 36, True, BLUE_DK)],
    [("Print all three numbers, side by side:", 30, False, INK)],
    [("1. Decided fraction: ", 30, True, INK), ("the share of items it answered.", 30, False, INK)],
    [("2. Held back right: ", 30, True, INK), ("correct labels it withheld as 'uncertain'.", 30, False, INK)],
    [("3. Delivered risk: ", 30, True, INK), ("error on the decided items, with a paired interval.", 30, False, INK)],
    [("Applied to LAYA: the last row of Results.", 28, False, GREY)],
], anchor=MSO_ANCHOR.MIDDLE, name="Standard text")

# ---------- column 2: METHODOLOGY body + LAYA flow
fill_ph(ph[21], [
    [B("Text: "), N("TF-IDF with a linear SVM, and DistilBERT; an equal-weight ensemble averages their probabilities and cuts at 0.5.")],
    [B("Image: "), N("ResNet18 baseline; a fusion of frozen CLIP ViT-B/16 and DINOv2-small features with a 42-feature frequency and noise block, trained leave-one-generator-out.")],
    [B("LAYA: "), N("a 201M-parameter typed-decision vision-language model, fine-tuned on 490 MMFakeBench development items; the winner trains the language encoder and head (soft-ce, 735 steps).")],
    [B("Rules: "), N("the test set was scored once; differences are decided only when a paired resampling interval excludes zero.")],
])
# LAYA architecture: a faithful poster-scale redraw of the paper's fig_arch
# (finals/paper/versions/v0.3.0/figures/fig_arch.pdf): same boxes, labels, colours, arrows.
from pptx.enum.shapes import MSO_CONNECTOR
from pptx.oxml.ns import qn
from lxml import etree

def arrow(x1, y1, x2, y2, kind=MSO_CONNECTOR.STRAIGHT):
    c = slide.shapes.add_connector(kind, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    c.line.color.rgb = rgb("333333"); c.line.width = Pt(4)
    ln = c.line._get_or_add_ln()
    tail = etree.SubElement(ln, qn("a:tailEnd")); tail.set("type", "triangle"); tail.set("w", "med"); tail.set("len", "med")
    return c

def node(x, y, w, h, lines, fill, name):
    box(x, y, w, h, fill=fill, line="333333", lw=1.5, radius=0.15, name=name)
    text(x + 0.06, y, w - 0.12, h, [[(l, 24, i == 0, INK)] for i, l in enumerate(lines)],
         align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

F_IN, F_FROZEN, F_TRAIN, F_Q, F_ARB = "DCE9F7", "E6E6E6", "FDEBD3", "E3F1E5", "EEE4F5"
AX0, AWID = 12.75, 10.5
# section heading in the template's own heading style: theme heading font, 40 pt, bold,
# centred, accent5 at 50% luminance (as the template's METHODOLOGY heading)
from pptx.enum.dml import MSO_THEME_COLOR
hd = slide.shapes.add_textbox(Inches(12.53), Inches(20.3), Inches(10.99), Inches(0.85))
hd.name = "ARCHITECTURE heading"
htf = hd.text_frame; htf.word_wrap = True; htf.vertical_anchor = MSO_ANCHOR.MIDDLE
hp = htf.paragraphs[0]; hp.alignment = PP_ALIGN.CENTER
hr_ = hp.add_run(); hr_.text = "ARCHITECTURE"
hr_.font.size = Pt(40); hr_.font.bold = True; hr_.font.name = "+mj-lt"
hr_.font.color.theme_color = MSO_THEME_COLOR.ACCENT_5; hr_.font.color.brightness = -0.5
text(AX0, 21.2, AWID, 0.6, [[("LAYA-Vision: one forward pass, two typed questions", 28, True, INK)]],
     align=PP_ALIGN.CENTER, name="Arch title")
# columns: inputs | encoders | head | questions
xi, wi = 12.75, 1.9
xe, we = 15.15, 2.5
xh, wh = 18.15, 2.0
xq, wq = 20.65, 2.6
ya, ha = 22.35, 2.3          # top row: vision tower, choice question
yb, hb = 26.25, 2.6          # bottom row: language encoder, noul screen
node(xi, ya + 0.35, wi, 1.6, ["Image"], F_IN, "Image")
node(xi, yb + 0.5, wi, 1.6, ["Caption /", "context text"], F_IN, "Caption")
node(xe, ya, we, ha, ["Vision tower", "FROZEN in", "both arms"], F_FROZEN, "Vision tower")
node(xe, yb, we, hb, ["Language encoder", "full arm: trained", "LoRA arm: adapters"], F_TRAIN, "Language encoder")
yh, hh = 24.5, 2.2
node(xh, yh, wh, hh, ["Two-layer", "decision head"], F_TRAIN, "Decision head")
node(xq, ya, wq, ha, ["Choice question", "probabilities over the pack's classes"], F_Q, "Choice question")
node(xq, yb, wq, hb, ["Noul screen", "P(fake), binary"], F_Q, "Noul screen")
# bottom row: arbitration -> verdict
yr, hr = 29.7, 1.7
node(14.3, yr, 6.0, hr, ["Arbitration: choice verdict headlines;", "disagreement labelled 'uncertain'"], F_ARB, "Arbitration")
node(20.85, yr, 2.4, hr, ["Verdict"], F_ARB, "Verdict")
# arrows, as in the figure
arrow(xi + wi, ya + 1.15, xe, ya + 1.15)                         # image -> vision tower
arrow(xi + wi, yb + 1.3, xe, yb + 1.3)                           # caption -> language encoder
arrow(xe + we, ya + 1.15, xh, yh + 0.6)                          # vision -> head
arrow(xe + we, yb + 1.3, xh, yh + hh - 0.6)                      # encoder -> head
arrow(xh + wh, yh + 0.6, xq, ya + 1.15)                          # head -> choice
arrow(xh + wh, yh + hh - 0.6, xq, yb + 1.3)                      # head -> noul
arrow(xq + 0.35, ya + ha, 19.6, yr)                              # choice -> arbitration (passes left of the noul box)
arrow(xq + wq / 2, yb + hb, 20.0, yr)                            # noul -> arbitration
arrow(20.3, yr + hr / 2, 20.85, yr + hr / 2)                     # arbitration -> verdict
text(AX0, yr + hr + 0.25, AWID, 1.3, [
    [("201,161,347 parameters; 114,728,323 trained (encoder + head). Source metadata is never an input.", 24, False, GREY)],
    [("Each verdict feeds our accounting: decided, held back right, risk.", 24, False, GREY)],
], name="Arch note")


# ---------- column 3 top: the claim (space above RESULTS & ANALYSIS)
box(24.75, 6.35, 10.5, 5.5, fill=BLUE_DK, radius=0.3, name="Claim box")
text(25.05, 6.35, 9.9, 5.5, [[("A misinformation score is only as strong as the axis it does not report.", 54, True, WHITE)]],
     align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, name="Claim")

# ---------- column 3: RESULTS & ANALYSIS as the row table (architecture v2)
fill_ph(ph[23], [[N("One row per detector: its four axes, then its proof. Orange marks where it broke.")]])
CX, CWID = 24.75, 10.5
LBW, AG = 1.0, 0.08
AW = (CWID - LBW - 4 * AG) / 4
axx = lambda j: CX + LBW + AG + j * (AW + AG)
HY = 14.3
for j, a in enumerate(["Evidence", "Decision", "Claim", "Transfer"]):
    text(axx(j), HY, AW, 0.5, [[(a, 24, True, GREY)]], align=PP_ALIGN.CENTER, name=f"Header {a}")

def strip(y, name, cells, acc, tag, h):
    box(CX, y, LBW, h, fill=PANEL, name=f"{name} label")
    text(CX + 0.02, y, LBW - 0.04, h, [[(name, 24, True, INK)]], align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    for j, c in enumerate(cells):
        x = axx(j)
        if j == acc:
            box(x, y, AW, h, fill=ACC_T, line=ACC, lw=6, name=f"{name} failure")
            tl = tag.split("|")
            paras = [[(l, 24, False, INK)] for l in c.split("|")] + [[("▲ " + tl[0], 24, True, INK)]] + [[(t2, 24, True, INK)] for t2 in tl[1:]]
        else:
            box(x, y, AW, h, fill=WHITE, line=LINE, lw=1.5, name=f"{name} cell {j+1}")
            paras = [[(l, 24, False, INK)] for l in c.split("|")]
        text(x + 0.05, y, AW - 0.1, h, paras, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

# row 1: text
y = HY + 0.6
strip(y, "Text", ["Article|words", "Score,|then cut", "Home|accuracy", "New source;|short claims"], 2, "Confidence|did not travel", 1.75)
text(CX, y + 1.85, CWID, 0.55, [[("99.5% at home; at or below the majority line abroad", 28, True, INK)]])
cd = CategoryChartData(); cd.categories = ["LIAR", "FakeNewsNet", "WELFake"]
cd.add_series("Ensemble accuracy (%)", (51.0, 56.1, 99.5)); cd.add_series("Majority line (%)", (55.9, 57.5, 54.6))
gf = slide.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, Inches(CX), Inches(y + 2.4), Inches(CWID), Inches(3.5), cd)
ch = gf.chart; style_chart(ch); pl = ch.plots[0]; pl.gap_width = 45; pl.overlap = -5
pl.has_data_labels = True; dl = pl.data_labels; dl.number_format = '0.0'; dl.number_format_is_linked = False
dl.position = XL_LABEL_POSITION.OUTSIDE_END; dl.font.size = Pt(24)
sm, sj = pl.series
sm.format.fill.solid(); sm.format.fill.fore_color.rgb = rgb(BLUE_DK)
for i, col in enumerate([ACC, "6E6E6E", BLUE_DK]):
    pt = sm.points[i]; pt.format.fill.solid(); pt.format.fill.fore_color.rgb = rgb(col)
sj.format.fill.solid(); sj.format.fill.fore_color.rgb = rgb("CFCFCF")
ch.value_axis.minimum_scale = 0; ch.value_axis.maximum_scale = 118; ch.value_axis.visible = False
ch.value_axis.has_major_gridlines = False; ch.category_axis.tick_labels.font.size = Pt(24)
text(CX, y + 5.9, CWID, 0.5, [[("Calibration error: 0.005 to 0.018 at home, 0.23 to 0.43 abroad.", 24, True, ACC)]])

# row 2: image
y = HY + 0.6 + 6.5
strip(y, "Image", ["Pixels|only", "Score, then|threshold", "Ranking|(AUC)", "Outside|source"], 3, "Best size|reverses", 1.75)
text(CX, y + 1.85, CWID, 0.55, [[("The best size inside the benchmark is the worst outside it", 28, True, INK)]])
cd = CategoryChartData(); cd.categories = ["32 px", "224 px"]
cd.add_series("Held-out generators", (0.693, 0.886)); cd.add_series("CIFAKE test (outside)", (0.818, 0.427))
cd.add_series("Chance", (0.5, 0.5))
gf = slide.shapes.add_chart(XL_CHART_TYPE.LINE_MARKERS, Inches(CX), Inches(y + 2.4), Inches(CWID), Inches(4.0), cd)
ch = gf.chart; style_chart(ch)
for s, col, show in zip(ch.plots[0].series, [BLUE, ACC, "8C8C8C"], [True, True, False]):
    s.smooth = False; s.format.line.color.rgb = rgb(col); s.format.line.width = Pt(4.5 if show else 2)
    if show:
        s.marker.style = XL_MARKER_STYLE.CIRCLE; s.marker.size = 14
        s.marker.format.fill.solid(); s.marker.format.fill.fore_color.rgb = rgb(col); s.marker.format.line.color.rgb = rgb(col)
        s.data_labels.show_value = True; s.data_labels.number_format = '0.000'; s.data_labels.number_format_is_linked = False
        s.data_labels.font.size = Pt(24); s.data_labels.font.color.rgb = rgb(col)
        pos = [XL_LABEL_POSITION.BELOW, XL_LABEL_POSITION.ABOVE] if col == BLUE else [XL_LABEL_POSITION.ABOVE, XL_LABEL_POSITION.BELOW]
        for i in range(2):
            d = s.points[i].data_label; d.position = pos[i]; d.font.size = Pt(24); d.font.color.rgb = rgb(col)
    else:
        s.marker.style = XL_MARKER_STYLE.NONE; s.format.line.dash_style = MSO_LINE_DASH_STYLE.DASH
va = ch.value_axis; va.minimum_scale = 0.3; va.maximum_scale = 1.0; va.major_unit = 0.1; va.has_major_gridlines = False
va.tick_labels.font.size = Pt(24); va.tick_labels.number_format = '0.0'; va.tick_labels.number_format_is_linked = False
ch.category_axis.tick_labels.font.size = Pt(24)

# row 3: LAYA
y = HY + 0.6 + 2 * 6.5
strip(y, "LAYA", ["Image +|caption", "Typed questions;|may say|'uncertain'", "Macro-F1;|risk on|decided", "New source,|same task"], 0, "Signal|only on|MMFakeBench", 2.4)
text(CX, y + 2.5, CWID, 0.55, [[("Ranking AUC 0.84 on MMFakeBench; 0.47 to 0.54 on the other two", 26, True, ACC)]])
text(CX, y + 3.05, CWID, 0.5, [[("Counting 'uncertain' on the MMFakeBench test (n = 9,999, scored once):", 24, False, GREY)]])
cd = CategoryChartData(); cd.categories = ["Items"]
segs = [("Decided, right: 4,070", 4070, BLUE_DK), ("Decided, wrong: 2,303", 2303, "6E6E6E"),
        ("Held back, right: 2,059", 2059, BLUE_LT), ("Held back, wrong: 1,567", 1567, "D9D9D9")]
for nm, v, _ in segs: cd.add_series(nm, (v,))
gf = slide.shapes.add_chart(XL_CHART_TYPE.BAR_STACKED_100, Inches(CX), Inches(y + 3.5), Inches(CWID), Inches(1.8), cd)
ch = gf.chart; style_chart(ch); ch.plots[0].gap_width = 20; ch.plots[0].overlap = 100
for s, (nm, v, col) in zip(ch.plots[0].series, segs):
    s.format.fill.solid(); s.format.fill.fore_color.rgb = rgb(col)
ch.value_axis.visible = False; ch.value_axis.has_major_gridlines = False; ch.category_axis.visible = False
cw = CWID / 3
for k, (v, cap) in enumerate([("63.7%", "decided"), ("2,059", "right, held back"), ("0.361", "risk [0.350, 0.373]")]):
    text(CX + k * cw, y + 5.3, cw - 0.1, 0.75, [[(v, 44, True, INK)]])
    text(CX + k * cw, y + 6.0, cw - 0.1, 0.5, [[(cap, 24, False, GREY)]])

# ---------- column 4
fill_ph(ph[26], [
    [B("Print the row beside the number: evidence kind, decision form, claim form, transfer kind.", None, BLUE_DK)],
    [N("Each track failed on a different axis, so no single fix repairs all three.")],
    [N("Our best-looking LAYA gain (+0.2467) was flat once 'uncertain' answers were counted (0.5133 vs 0.5167).")],
    [B("Limits: "), N("forced to choose, LAYA scores macro-F1 0.6020 (baseline 0.2037), below MMD-Agent's 0.615; two outside image sources only; the 0.361 risk is arithmetic, as no target was registered.")],
    [B("Next: "), N("the ranking fix and a frozen-feature probe are registered, not yet run; seed variance on validation only.")],
])
fill_ph(ph[28], [
    [N("Chow, C. K. (1970). On optimum recognition error and reject tradeoff. IEEE Trans. Information Theory.", 24)],
    [N("Geifman, Y., & El-Yaniv, R. (2017). Selective classification for deep neural networks. NeurIPS.", 24)],
    [N("Liu, X., et al. (2024). MMFakeBench: A mixed-source multimodal misinformation detection benchmark for LVLMs.", 24)],
    [N("Luo, G., Darrell, T., & Rohrbach, A. (2021). NewsCLIPpings: Automatic generation of out-of-context multimodal media.", 24)],
    [N("Papadopoulos, S.-I., et al. (2023). VERITE: A robust benchmark for multimodal misinformation detection accounting for unimodal bias.", 24)],
    [N("Singhal, S., et al. (2019). SpotFake: A multi-modal framework for fake news detection.", 24)],
    [N("Wang, Y., et al. (2018). EANN: Event adversarial neural networks for multi-modal fake news detection.", 24)],
    [N("[Add the text and image track references from the team paper.]", 24)],
])
fill_ph(ph[30], [[N("[Acknowledgements: your wording.]")]])
for k, lab in enumerate(["Live demo", "Paper and code"]):
    qx = 37.0 + k * 5.2
    box(qx, 30.4, 3.4, 3.4, fill=WHITE, line=INK, lw=2, radius=0.05, name=f"QR placeholder {k+1}")
    text(qx, 30.4, 3.4, 3.4, [[("QR", 40, True, GREY)]], align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    text(qx - 0.4, 33.85, 4.2, 0.5, [[(lab, 24, True, INK)]], align=PP_ALIGN.CENTER)

prs.save(OUT)
print("saved", OUT)
