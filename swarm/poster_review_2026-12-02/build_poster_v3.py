# v3 reimagined poster on Pace Template 02 (template unchanged). See POSTER_V3_NOTES.md.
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

BODY = 28                                           # body text size (template default is 25)
B = lambda t, s=BODY, c=None: (t, s, True, c)     # bold run
N = lambda t, s=BODY, c=None: (t, s, None, c)     # template-style run

# ======================= v3: reimagined body (template untouched) =======================
from pptx.enum.shapes import MSO_CONNECTOR
from pptx.oxml.ns import qn
from pptx.enum.dml import MSO_THEME_COLOR
from lxml import etree
from PIL import Image, ImageDraw
import os, tempfile

TOP = 6.07
HB = 0.95
def place(shape, y): shape.top = Inches(y)
def heading(x, y, label, name):
    hd = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(10.99), Inches(0.85)); hd.name = name
    tf = hd.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER; r = p.add_run(); r.text = label
    r.font.size = Pt(40); r.font.bold = True; r.font.name = "+mj-lt"
    r.font.color.theme_color = MSO_THEME_COLOR.ACCENT_5; r.font.color.brightness = -0.5

# ---------- header ----------
set_header(153, "Multimodal Misinformation Detection: What Does Each Kind of Evidence Tell Us?", 56)
set_header(151, "Ananya Ganni, Harika Etikela, Rafiul Haider, and Faculty Advisor Dr. Krishna Bathula", 40)
set_header(150, "Seidenberg School of Computer Science & Information Systems, Pace University", 40)

# ======================= column 1: claim, guess, review, data =======================
fill_ph(ph[10], [
    [B("A misinformation score is only as strong as the axis it does not report.", 40, BLUE_DK)],
    [N("We built three detectors, one for text, one for images and one for an image with its caption. Each scored well on its own data and failed in a different place outside it.")],
    [N("Our new part is a reporting standard for detectors that can answer 'uncertain': print the decided fraction, the correct answers held back, and the error on decided items together.")],
])
GY = 13.1
box(0.75, GY, 10.5, 3.3, fill=PANEL, radius=0.25, name="Guess card")
text(1.05, GY + 0.15, 9.9, 3.0, [
    [("Before you read on: guess.", 34, True, BLUE_DK)],
    [("Ask us to show you one image and its caption from the benchmark.", 26, False, INK)],
    [("Will LAYA decide, or say 'uncertain'?", 30, True, INK)],
], anchor=MSO_ANCHOR.MIDDLE, name="Guess text")

C1_LIT = 17.6
place(ph[20], C1_LIT); place(ph[96], C1_LIT + HB)
fill_ph(ph[96], [
    [N("Systems we reviewed, such as SpotFake and EANN, read image and caption, give a direct label, and report accuracy on their own collection without an outside test.")],
    [N("MMD-Agent adds retrieved evidence and typed questions and scores 0.615 macro-F1 on MMFakeBench, above our 0.6020. Answering only when sure has a long theory (Chow 1970; Geifman and El-Yaniv 2017), yet the systems we reviewed seldom report what abstention does to their score.")],
])
TY = C1_LIT + HB + 4.55
text(0.75, TY, 10.5, 0.55, [[("A typical reviewed system on the four axes", 26, True, INK)]])
tw = (10.5 - 3 * 0.12) / 4
for j, (ax, v) in enumerate([("Evidence", "Image + caption"), ("Decision", "Direct label"), ("Claim", "Accuracy at home"), ("Transfer", "None tested")]):
    x = 0.75 + j * (tw + 0.12)
    b = box(x, TY + 0.6, tw, 1.7, fill=WHITE, line=LINE, lw=1.5, name=f"Typical {ax}"); b.line.dash_style = MSO_LINE_DASH_STYLE.DASH
    text(x + 0.05, TY + 0.6, tw - 0.1, 1.7, [[(ax, 24, True, GREY)], [(v, 26, False, INK)]], align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

C1_DS = 27.5
ds_head = [s for s in slide.shapes if (not s.is_placeholder) and s.has_text_frame and s.text_frame.text.startswith("DATASET")][0]
ds = [s for s in slide.shapes if (not s.is_placeholder) and s.has_text_frame and s.text_frame.text.startswith("Type your text")][0]
place(ds_head, C1_DS); place(ds, C1_DS + HB)
for p_ in ds_head.text_frame.paragraphs:
    for r_ in p_.runs: r_.text = r_.text.replace("PREPERATION", "PREPARATION")
fill_ph(ds, [
    [B("Text, Harika Etikela: "), N("trained on WELFake (test n = 9,552); tested on FakeNewsNet (n = 426) and LIAR short claims.")],
    [B("Image, Ananya Ganni: "), N("CIFAKE (held-out n = 3,973) plus six GenImage generators, one held out at a time; sizes 32 to 224 px.")],
    [B("LAYA, Rafiul Haider: "), N("MMFakeBench (test n = 9,999, scored once, closed), NewsCLIPpings, VERITE. Source metadata is never an input.")],
])
for p in ds.text_frame.paragraphs:
    for r in p.runs: r.font.name = FONT

# ======================= column 2: methodology, standard, architecture =======================
place(ph[22], TOP); place(ph[21], TOP + HB)
fill_ph(ph[21], [
    [B("Text (Harika Etikela): "), N("TF-IDF with a linear SVM, and DistilBERT; their average is cut at 0.5.")],
    [B("Image (Ananya Ganni): "), N("ResNet18 baseline; frozen CLIP ViT-B/16 and DINOv2-small features with a 42-feature frequency and noise block, trained leave-one-generator-out.")],
    [B("LAYA (Rafiul Haider): "), N("a 201M-parameter typed-decision vision-language model; encoder and head fine-tuned on 490 MMFakeBench items.")],
    [B("Rules: "), N("the test set was scored once; differences count only when a paired resampling interval excludes zero.")],
])
SY = 13.1
box(12.75, SY, 10.5, 4.3, fill=WHITE, line=BLUE_DK, lw=6, name="Standard box")
text(13.05, SY + 0.15, 9.9, 4.0, [
    [("Our standard: print all three, together", 36, True, BLUE_DK)],
    [("1  Decided fraction", 32, True, INK)], [("the share of items it answered", 26, False, GREY)],
    [("2  Correct answers held back", 32, True, INK)], [("labels that were right but withheld as 'uncertain'", 26, False, GREY)],
    [("3  Error on decided items", 32, True, INK)], [("with a paired interval", 26, False, GREY)],
], anchor=MSO_ANCHOR.MIDDLE, name="Standard text")

C2_ARCH = 17.85
heading(12.53, C2_ARCH, "ARCHITECTURE", "ARCHITECTURE heading")
text(12.75, C2_ARCH + 0.9, 10.5, 0.6, [[("LAYA-Vision: one forward pass, two typed questions", 28, True, INK)]], align=PP_ALIGN.CENTER)
def arrow(x1, y1, x2, y2):
    c = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    c.line.color.rgb = rgb("333333"); c.line.width = Pt(4)
    t = etree.SubElement(c.line._get_or_add_ln(), qn("a:tailEnd")); t.set("type", "triangle"); t.set("w", "med"); t.set("len", "med")
def node(x, y, w, h, lines, fill, name):
    box(x, y, w, h, fill=fill, line="333333", lw=1.5, radius=0.15, name=name)
    text(x + 0.06, y, w - 0.12, h, [[(l, 24, i == 0, INK)] for i, l in enumerate(lines)], align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
F_IN, F_FROZEN, F_TRAIN, F_Q, F_ARB = "DCE9F7", "E6E6E6", "FDEBD3", "E3F1E5", "EEE4F5"
FS = 1.1; FY0 = C2_ARCH + 1.65
xi, wi, xe, we, xh, wh, xq, wq = 12.75, 1.9, 15.15, 2.5, 18.15, 2.0, 20.65, 2.6
ya, ha = FY0, 2.4 * FS; yb, hb = FY0 + 4.1 * FS, 2.7 * FS; yh, hh = FY0 + 2.05 * FS, 2.3 * FS; yr, hr = FY0 + 7.65 * FS, 1.6 * FS
node(xi, ya + ha / 2 - 0.85, wi, 1.7, ["Image"], F_IN, "Image")
node(xi, yb + hb / 2 - 0.85, wi, 1.7, ["Caption /", "context text"], F_IN, "Caption")
node(xe, ya, we, ha, ["Vision tower", "FROZEN in", "both arms"], F_FROZEN, "Vision tower")
node(xe, yb, we, hb, ["Language encoder", "full arm: trained", "LoRA arm: adapters"], F_TRAIN, "Language encoder")
node(xh, yh, wh, hh, ["Two-layer", "decision head"], F_TRAIN, "Decision head")
node(xq, ya, wq, ha, ["Choice question", "probabilities over the pack's classes"], F_Q, "Choice question")
node(xq, yb, wq, hb, ["Noul screen", "P(fake), binary"], F_Q, "Noul screen")
node(14.3, yr, 6.0, hr, ["Arbitration: choice verdict headlines;", "disagreement labelled 'uncertain'"], F_ARB, "Arbitration")
node(20.85, yr, 2.4, hr, ["Verdict"], F_ARB, "Verdict")
arrow(xi + wi, ya + ha / 2, xe, ya + ha / 2); arrow(xi + wi, yb + hb / 2, xe, yb + hb / 2)
arrow(xe + we, ya + ha / 2, xh, yh + 0.6 * FS); arrow(xe + we, yb + hb / 2, xh, yh + hh - 0.6 * FS)
arrow(xh + wh, yh + 0.6 * FS, xq, ya + ha / 2); arrow(xh + wh, yh + hh - 0.6 * FS, xq, yb + hb / 2)
arrow(xq + 0.35, ya + ha, 19.6, yr); arrow(xq + wq / 2, yb + hb, 20.0, yr); arrow(20.3, yr + hr / 2, 20.85, yr + hr / 2)

# ---- where LAYA stands (col 2, under the architecture) ----
LX, LWD = 12.75, 10.5
y = yr + hr + 0.55
# Where LAYA stands: published macro-F1 on the official MMFakeBench test
# (paper short-v1.0.1, Protocol A table; verified official-test rows only).
text(LX, y, LWD, 0.6, [[("Where LAYA stands: official MMFakeBench test, macro-F1 (%)", 28, True, INK)]], align=PP_ALIGN.CENTER)
y += 0.7
LAD = [("MMD-Agent (GPT-4V + tools)", 61.5, "61.5", GREY),
       ("LAYA-Vision, ours (201M)", 60.20, "60.20", BLUE_DK),
       ("SCPO", 57.3, "57.3", "A6A6A6"),
       ("GPT-4V, standard", 48.8, "48.8", "A6A6A6"),
       ("LLaVA-1.6-34B, standard", 25.7, "25.7", "A6A6A6"),
       ("LAYA before training", 20.37, "20.37", "D9D9D9")]
LW_, RH = 4.3, 0.41
BMAX = LWD - LW_ - 1.1
for i, (nm, v, vs, col) in enumerate(LAD):
    ry = y + i * RH
    bold = nm.startswith("LAYA-Vision")
    text(LX, ry, LW_ - 0.1, RH, [[(nm, 24, bold, BLUE_DK if bold else INK)]], align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE)
    box(LX + LW_, ry + 0.06, BMAX * v / 65.0, RH - 0.12, fill=col, radius=0.0, name=f"ladder bar {i+1}")
    text(LX + LW_ + BMAX * v / 65.0 + 0.08, ry, 1.0, RH, [[(vs, 24, True, BLUE_DK if bold else INK)]], anchor=MSO_ANCHOR.MIDDLE)
y += len(LAD) * RH + 0.05
text(LX, y, LWD, 0.75, [[("Beat: every other verified system. Not beaten: MMD-Agent, which adds GPT-4V and tools. DeceptionDecoded reports 58.66 on a split we could not verify.", 22, False, GREY)]], align=PP_ALIGN.CENTER)
C2_END = y + 0.8

# ======================= column 3: the counting (hero), then three detectors =======================
place(ph[24], TOP); place(ph[23], TOP + HB)
fill_ph(ph[23], [[N("LAYA on all 9,999 MMFakeBench test items, scored once. Every dot is one item.")]])
CX, CW = 24.75, 10.5
# the dot grid: 2 x 2 blocks, sizes from the exact counts
GROUPS = {("dec", "right"): 4070, ("dec", "wrong"): 2303, ("held", "right"): 2059, ("held", "wrong"): 1567}
PER_ROW, SP, DPI = 80, 0.0625, 200
BW = PER_ROW * SP                                # 5.0 in per block
def block_png(n, filled, color):
    rows = -(-n // PER_ROW); w, h = int(BW * DPI), int(rows * SP * DPI)
    im = Image.new("RGBA", (w, h), (255, 255, 255, 0)); d = ImageDraw.Draw(im)
    r = SP * DPI * 0.36; col = tuple(int(color[i:i + 2], 16) for i in (0, 2, 4)) + (255,)
    for i in range(n):
        cx = (i % PER_ROW + 0.5) * SP * DPI; cy = (i // PER_ROW + 0.5) * SP * DPI
        if filled: d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
        else: d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col, width=max(2, int(r * 0.45)))
    f = tempfile.NamedTemporaryFile(suffix=".png", delete=False); im.save(f.name); return f.name, rows * SP
DOT_Y = 8.4
text(CX, DOT_Y, BW, 0.55, [[("Decided: 6,373", 28, True, INK)]], align=PP_ALIGN.CENTER)
text(CX + BW + 0.5, DOT_Y, BW, 0.55, [[("Held back as 'uncertain': 3,626", 28, True, INK)]], align=PP_ALIGN.CENTER)
y0 = DOT_Y + 0.65
bottoms = []
for col, kind, xoff in [(0, "dec", 0), (1, "held", BW + 0.5)]:
    y = y0
    for lab, color in [("right", BLUE_DK), ("wrong", "8A8A8A")]:
        n = GROUPS[(kind, lab)]
        png, h = block_png(n, kind == "dec", color)
        slide.shapes.add_picture(png, Inches(CX + xoff), Inches(y), Inches(BW), Inches(h)); os.unlink(png)
        cap = {("dec", "right"): "right: 4,070", ("dec", "wrong"): "wrong: 2,303",
               ("held", "right"): "its label was right: 2,059", ("held", "wrong"): "its label was wrong: 1,567"}[(kind, lab)]
        text(CX + xoff, y + h + 0.05, BW, 0.45, [[(cap, 26, True, BLUE_DK if lab == "right" else GREY)]], align=PP_ALIGN.CENTER)
        y += h + 0.6
    bottoms.append(y)
y = max(bottoms) - 0.05
text(CX, y, CW, 0.45, [[("Filled dot: decided. Ring: held back. Blue: its label was right. Grey: wrong.", 24, False, GREY)]], align=PP_ALIGN.CENTER)
y += 0.6
cw3 = CW / 3
for k, (v, cap) in enumerate([("63.7%", "decided (6,373 of 9,999)"), ("2,059", "of 6,129 right answers held back"), ("0.361", "error on decided\n[0.350, 0.373]")]):
    text(CX + k * cw3, y, cw3 - 0.1, 1.0, [[(v, 60, True, BLUE_DK)]], align=PP_ALIGN.CENTER)
    text(CX + k * cw3, y + 1.0, cw3 - 0.1, 0.8, [[(c_, 24, False, INK)] for c_ in cap.split("\n")], align=PP_ALIGN.CENTER)
y += 1.95
text(CX, y, CW, 1.0, [
    [("Count 'uncertain' as wrong: accuracy 0.407. Count it by its label: 0.613.", 26, False, INK)]], align=PP_ALIGN.CENTER)
y += 1.1
# three failure-first cards
def card_head(y, title, chips, acc_i):
    text(CX, y, CW, 0.5, [[(title, 28, True, INK)]])
    cwid = (CW - 3 * 0.1) / 4
    for j, c in enumerate(chips):
        x = CX + j * (cwid + 0.1)
        b = box(x, y + 0.55, cwid, 0.75, fill=ACC_T if j == acc_i else WHITE, line=ACC if j == acc_i else LINE, lw=4 if j == acc_i else 1.2, radius=0.12)
        text(x + 0.04, y + 0.55, cwid - 0.08, 0.75, [[(("▲ " if j == acc_i else "") + c, 22, j == acc_i, INK)]], align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    return y + 1.4
# Text card
y = card_head(y, "Text, Harika Etikela: confidence did not travel", ["Article words", "Score, cut at 0.5", "Home accuracy", "New source"], 2)
cd = CategoryChartData(); cd.categories = ["LIAR", "FakeNewsNet", "WELFake"]
cd.add_series("Majority line (%)", (55.9, 57.5, 54.6)); cd.add_series("Ensemble accuracy (%)", (51.0, 56.1, 99.5))
gf = slide.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, Inches(CX), Inches(y), Inches(6.2), Inches(3.5), cd)
ch = gf.chart; style_chart(ch); pl = ch.plots[0]; pl.gap_width = 40; pl.overlap = -5
pl.has_data_labels = True; dl = pl.data_labels; dl.number_format = '0.0'; dl.number_format_is_linked = False; dl.position = XL_LABEL_POSITION.OUTSIDE_END; dl.font.size = Pt(22)
sj, sm = pl.series; sj.format.fill.solid(); sj.format.fill.fore_color.rgb = rgb("CFCFCF")
sm.format.fill.solid(); sm.format.fill.fore_color.rgb = rgb(BLUE_DK)
for i, col in enumerate([ACC, BLUE_DK, BLUE_DK]):
    pt = sm.points[i]; pt.format.fill.solid(); pt.format.fill.fore_color.rgb = rgb(col)
ch.value_axis.minimum_scale = 0; ch.value_axis.maximum_scale = 118; ch.value_axis.visible = False; ch.value_axis.has_major_gridlines = False
ch.category_axis.tick_labels.font.size = Pt(22); ch.legend.font.size = Pt(22)
text(CX + 6.35, y + 0.1, CW - 6.35, 3.3, [[("99.5% at home, 51.0% on LIAR, where the majority line is 55.9%.", 24, False, INK)],
     [("Calibration error 0.005 to 0.018 at home, 0.23 to 0.43 outside.", 24, True, ACC)]], anchor=MSO_ANCHOR.MIDDLE)
y += 4.2
# Image card
y = card_head(y, "Image, Ananya Ganni: the best size reverses", ["Pixels only", "Score, threshold", "Ranking (AUC)", "Outside source"], 3)
cd = CategoryChartData(); cd.categories = ["32 px", "224 px"]
cd.add_series("Held-out generators", (0.693, 0.886)); cd.add_series("CIFAKE test (outside)", (0.818, 0.427)); cd.add_series("Chance", (0.5, 0.5))
gf = slide.shapes.add_chart(XL_CHART_TYPE.LINE_MARKERS, Inches(CX), Inches(y), Inches(6.2), Inches(3.6), cd)
ch = gf.chart; style_chart(ch); ch.legend.font.size = Pt(20)
for s, col, show in zip(ch.plots[0].series, [BLUE, ACC, "8C8C8C"], [True, True, False]):
    s.smooth = False; s.format.line.color.rgb = rgb(col); s.format.line.width = Pt(4.5 if show else 2)
    if show:
        s.marker.style = XL_MARKER_STYLE.CIRCLE; s.marker.size = 12
        s.marker.format.fill.solid(); s.marker.format.fill.fore_color.rgb = rgb(col); s.marker.format.line.color.rgb = rgb(col)
        s.data_labels.show_value = True; s.data_labels.number_format = '0.000'; s.data_labels.number_format_is_linked = False
        s.data_labels.font.size = Pt(22); s.data_labels.font.color.rgb = rgb(col)
        pos = [XL_LABEL_POSITION.BELOW, XL_LABEL_POSITION.ABOVE] if col == BLUE else [XL_LABEL_POSITION.ABOVE, XL_LABEL_POSITION.BELOW]
        for i in range(2): d = s.points[i].data_label; d.position = pos[i]; d.font.size = Pt(22); d.font.color.rgb = rgb(col)
    else:
        s.marker.style = XL_MARKER_STYLE.NONE; s.format.line.dash_style = MSO_LINE_DASH_STYLE.DASH
va = ch.value_axis; va.minimum_scale = 0.0; va.maximum_scale = 1.0; va.major_unit = 0.25; va.has_major_gridlines = False
va.tick_labels.font.size = Pt(20); va.tick_labels.number_format = '0.00'; va.tick_labels.number_format_is_linked = False
va.has_title = True; va.axis_title.text_frame.text = "AUC"; va.axis_title.text_frame.paragraphs[0].runs[0].font.size = Pt(20)
ch.category_axis.tick_labels.font.size = Pt(22)
text(CX + 6.35, y + 0.1, CW - 6.35, 3.4, [[("224 px: 0.886 on held-out generators, 0.427 on CIFAKE test, below chance.", 24, False, INK)],
     [("32 px: 0.818 on CIFAKE test.", 24, True, ACC)]], anchor=MSO_ANCHOR.MIDDLE)
y += 4.3
# LAYA card
y = card_head(y, "LAYA, Rafiul Haider: the signal is on one benchmark", ["Image + caption", "Two questions", "Macro-F1, risk", "New source"], 0)
text(CX, y, CW / 2, 1.0, [[("0.84", 54, True, BLUE_DK)]], align=PP_ALIGN.CENTER)
text(CX + CW / 2, y, CW / 2, 1.0, [[("0.47 to 0.54", 54, True, ACC)]], align=PP_ALIGN.CENTER)
text(CX, y + 1.0, CW / 2, 0.8, [[("ranking AUC on MMFakeBench, 300 clean items [0.80, 0.87]", 22, False, INK)]], align=PP_ALIGN.CENTER)
text(CX + CW / 2, y + 1.0, CW / 2, 0.8, [[("ranking AUC on NewsCLIPpings and VERITE", 22, False, INK)]], align=PP_ALIGN.CENTER)
C3_END = y + 1.8

# ======================= column 4: conclusions, limits, references, try it =======================
fill_ph(ph[26], [
    [B("Print the row beside the number: evidence kind, decision form, claim form, transfer kind.", 34, BLUE_DK)],
    [N("Each detector failed on a different axis, so no single fix repairs all three.")],
    [N("Our best-looking LAYA gain (+0.2467) was flat once 'uncertain' answers were counted (0.5133 vs 0.5167).")],
    [B("Next: "), N("the ranking fix and a frozen-feature probe are registered, not yet run.")],
])
LY = 13.1
box(36.75, LY, 10.5, 3.8, fill=PANEL, radius=0.2, name="Limits box")
text(37.0, LY + 0.1, 10.0, 3.6, [
    [("Limits", 30, True, INK)],
    [("• MMD-Agent scores 0.615, above LAYA's 0.6020.", 26, False, INK)],
    [("• Test set scored once, now closed. Single training seed.", 26, False, INK)],
    [("• Two outside image sources only.", 26, False, INK)],
    [("• The 0.361 error is arithmetic; no target was registered.", 26, False, INK)],
    [("• The review's second human check is not yet done.", 26, False, INK)],
], anchor=MSO_ANCHOR.MIDDLE, name="Limits text")
C4_REF = 17.55
place(ph[27], C4_REF); place(ph[28], C4_REF + HB)
fill_ph(ph[28], [[N(t, 20)] for t in [
    "[1] C. K. Chow. On optimum recognition error and reject tradeoff. IEEE Trans. Inf. Theory, 1970.",
    "[2] Y. Geifman, R. El-Yaniv. Selective classification for deep neural networks. NeurIPS, 2017.",
    "[3] X. Liu et al. MMFakeBench: a mixed-source multimodal misinformation detection benchmark for LVLMs. 2024.",
    "[4] G. Luo et al. NewsCLIPpings: automatic generation of out-of-context multimodal media. EMNLP, 2021.",
    "[5] S.-I. Papadopoulos et al. VERITE: a robust benchmark for multimodal misinformation detection. IJMIR, 2024.",
    "[6] P. K. Verma et al. WELFake: word embedding over linguistic features for fake news detection. IEEE TCSS, 2021.",
    "[7] K. Shu et al. FakeNewsNet: a data repository for fake news research. Big Data, 2020.",
    "[8] W. Y. Wang. LIAR: a benchmark dataset for fake news detection. ACL, 2017.",
    "[9] V. Sanh et al. DistilBERT, a distilled version of BERT. arXiv:1910.01108, 2019.",
    "[10] J. J. Bird, A. Lotfi. CIFAKE: image classification and explainable identification of AI-generated synthetic images. IEEE Access, 2024.",
    "[11] M. Zhu et al. GenImage: a million-scale benchmark for detecting AI-generated images. NeurIPS D&B, 2023.",
    "[12] K. He et al. Deep residual learning for image recognition. CVPR, 2016.  [13] A. Radford et al. CLIP. ICML, 2021.",
    "[14] S. Singhal et al. SpotFake. BigMM, 2019.  [15] Y. Wang et al. EANN. KDD, 2018."]])
for p_ in ph[28].text_frame.paragraphs:
    p_.space_before = Pt(0); p_.space_after = Pt(5); p_.line_spacing = 1.0
C4_ACK = 27.75
place(ph[29], C4_ACK); place(ph[30], C4_ACK + HB)
fill_ph(ph[30], [[N("Faculty Advisor: Dr. Krishna Bathula.")], [N("[AI-use disclosure: owner's wording.]", 24)]])
QY = C4_ACK + HB + 1.35
import qrcode
REPO_URL = "https://github.com/RafiulPaceProjects/PPT-MIDTERM"
qimg = qrcode.make(REPO_URL, border=2, box_size=20)
qf = tempfile.NamedTemporaryFile(suffix=".png", delete=False); qimg.save(qf.name)
QS = 3.7; qx = 36.75 + (10.5 - QS) / 2
slide.shapes.add_picture(qf.name, Inches(qx), Inches(QY), Inches(QS), Inches(QS)); os.unlink(qf.name)
text(36.75, QY + QS + 0.05, 10.5, 0.5, [[("Paper, code and demo", 26, True, INK)]], align=PP_ALIGN.CENTER)
text(36.75, QY + QS + 0.55, 10.5, 0.45, [[("github.com/RafiulPaceProjects/PPT-MIDTERM", 22, False, GREY)]], align=PP_ALIGN.CENTER)
print("col 2 ends", round(C2_END, 2), "| col 3 ends", round(C3_END, 2), "| QR labels end", round(QY + QS + 1.0, 2))
prs.save(OUT)
print("saved", OUT)
