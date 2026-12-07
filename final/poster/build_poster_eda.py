"""Rebuild poster column 1: one table covering the EDA of every dataset. Input = previous poster pptx, output = new pptx."""
import sys, copy
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
from lxml import etree

SRC, DST = sys.argv[1], sys.argv[2]

NAVY, INK, BAND = RGBColor(0x1F,0x3A,0x5F), RGBColor(0x1A,0x24,0x30), RGBColor(0xEE,0xF3,0xFB)
p = Presentation(SRC); sl = p.slides[0]
by = {s.shape_id: s for s in sl.shapes}

# 1) drop the thin dataset/EDA text blocks (their content moves into the table)
for sid in (124, 125, 126, 127, 128):
    el = by[sid]._element; el.getparent().remove(el)

# 2) tighten the first three sections upward (heading, text) keeping their internal spacing
def put(sid, top): by[sid].top = Inches(top)
put(117, 5.9);  put(118, 6.6)      # abstract (unchanged)
put(119, 8.91); put(120, 9.6)     # introduction
put(121, 11.2); put(122, 11.9)   # literature review
put(123, 13.5)                    # datasets + EDA heading
hd = by[123].text_frame.paragraphs[0].runs[0]; hd.text = "DATASETS AND EXPLORATORY DATA ANALYSIS"

# 3) the table
rows = [
 ("Dataset and size", "What exploring it showed"),
 ("Text: WELFake", "63,678 articles after 8,456 duplicates were removed; 44,574 train, 9,552 validation, 9,552 test",
  "Always guessing “real” scores 54.6%. “Reuters” is in 61.8% of real but 1.6% of fake training articles, a possible shortcut."),
 ("Text: ISOT", "10,000 articles sampled from 39,105",
  "Every article also appears in WELFake, so it is a familiar-source check, not an unseen test."),
 ("Text: FakeNewsNet", "426 articles (245 real, 181 fake) kept from 556 after cleaning",
  "Text comes from a third-party copy; no overlap with WELFake. Always guessing “real” scores 57.5%."),
 ("Text: LIAR", "12,810 short claims, 44.1% fake",
  "Claims, not articles. Always guessing “real” scores 55.9%."),
 ("Image: CIFAKE", "10,000 training and 4,000 test images; fakes from Stable Diffusion v1.4",
  "Close relatives of this generator are in GenImage training, so it tests a new dataset more than a new generator."),
 ("Image: GenImage", "Seven generators; 28,000 training and 7,000 evaluation images sampled",
  "Each generator is held out in turn. Real and generated images share the same crop, resize and JPEG steps."),
 ("Image: StyleGAN faces", "2,000 test images",
  "Both the generator and the content (faces) are new to the detector."),
 ("Image + caption: MMFakeBench", "10,000 test items in 4 classes: 3,000 original, 3,000 text altered, 1,000 image altered, 3,000 mismatched",
  "Source names reveal the label: a rule using only the source, fitted on validation data, scored 91.5%. 109 test rows repeat text, 28 image groups sit in both validation and test, 1 image fails to decode."),
 ("Image + caption: NewsCLIPpings", "7,024 validation pairs: 3,512 real, 3,512 falsified",
  "Balanced by construction. 5,943 unique images, so images are reused across pairs."),
 ("Image + caption: VERITE", "1,001 rows: 338 true, 338 miscaptioned, 325 out of context",
  "Its documentation lists 1,000 rows; the one-row difference is unresolved."),
]
hdr, body = rows[0], rows[1:]
LINES = [4, 2, 3, 2, 3, 3, 2, 5, 3, 3]   # tallest cell per row at 18 pt, read from the render
W1, W2 = Inches(4.5), Inches(5.7)
TOP = Inches(14.8)
gf = sl.shapes.add_table(len(rows), 2, Inches(0.9), TOP, W1 + W2, Inches(9.6))
gf.name = "EDA table"
tbl = gf.table
tbl.columns[0].width, tbl.columns[1].width = W1, W2
tblPr = tbl._tbl.tblPr
for a in ("firstRow", "bandRow"): tblPr.set(a, "0")
sid = tblPr.find(qn("a:tableStyleId"))
if sid is not None: sid.text = "{2D5ABB26-0587-4C30-8999-92F81FD0307C}"   # "No style, no grid"

def border(cell, color="B9C9E0", w=9525):
    tcPr = cell._tc.get_or_add_tcPr()
    for tag in ("a:lnL", "a:lnR", "a:lnT", "a:lnB"):
        for old in tcPr.findall(qn(tag)): tcPr.remove(old)
    for tag in ("a:lnL", "a:lnR", "a:lnT", "a:lnB"):
        ln = etree.SubElement(tcPr, qn(tag), w=str(w if tag in ("a:lnT", "a:lnB") else 0))
        if tag in ("a:lnT", "a:lnB"):
            sf = etree.SubElement(ln, qn("a:solidFill")); etree.SubElement(sf, qn("a:srgbClr"), val=color)
        else: etree.SubElement(ln, qn("a:noFill"))
    # a:ln* must precede fill in tcPr
    fills = [c for c in tcPr if c.tag in (qn("a:solidFill"), qn("a:noFill"))]
    for f in fills: tcPr.remove(f); tcPr.append(f)

def fill(cell, rgb):
    cell.fill.solid(); cell.fill.fore_color.rgb = rgb

def write(cell, runs, color=INK):
    tf = cell.text_frame; tf.word_wrap = True
    cell.margin_left = cell.margin_right = Inches(0.1); cell.margin_top = cell.margin_bottom = Inches(0.04)
    cell.vertical_anchor = MSO_ANCHOR.MIDDLE
    para = tf.paragraphs[0]; para.alignment = PP_ALIGN.LEFT; para.line_spacing = 1.0
    for text, bold, col in runs:
        r = para.add_run(); r.text = text; f = r.font
        f.size = Pt(18); f.bold = bold; f.name = "Arial"; f.color.rgb = col

# header
for j, t in enumerate(hdr):
    c = tbl.cell(0, j); fill(c, NAVY); write(c, [(t, True, RGBColor(255, 255, 255))]); border(c, "1F3A5F")
tbl.rows[0].height = Inches(0.5)
# body: bold dataset name, then size on a new line inside the first cell
for i, (name, size, finding) in enumerate(body, start=1):
    band = BAND if i % 2 == 0 else RGBColor(255, 255, 255)
    c0, c1 = tbl.cell(i, 0), tbl.cell(i, 1)
    for c in (c0, c1): fill(c, band); border(c)
    write(c0, [(name, True, NAVY)])
    para = c0.text_frame.add_paragraph(); para.line_spacing = 1.0
    r = para.add_run(); r.text = size; r.font.size = Pt(18); r.font.bold = False; r.font.name = "Arial"; r.font.color.rgb = INK
    write(c1, [(finding, False, INK)])
    tbl.rows[i].height = Inches(LINES[i - 1] * 0.305 + 0.08)

# 4) in-text reference (22 pt body, same paragraph style as the literature text), Table 1 caption, Figure 1
def clone_text(src_shape, lines, top_in, name):
    el = copy.deepcopy(src_shape._element); sl.shapes._spTree.append(el)
    sh = [x for x in sl.shapes if x._element is el][0]
    sh.name = name; sh.top = Inches(top_in)
    paras = el.findall('.//' + qn('a:p'))
    for extra in paras[len(lines):]: extra.getparent().remove(extra)
    for para, text in zip(paras, lines):
        runs = para.findall(qn('a:r'))
        for extra in runs[1:]: para.remove(extra)
        runs[0].find(qn('a:t')).text = text
    # unique shape id
    ids = [int(x.get('id')) for x in sl.shapes._spTree.iter(qn('p:cNvPr'))]
    el.find('.//' + qn('p:cNvPr')).set('id', str(max(ids) + 1))
    return sh
TABLE_BOTTOM = (TOP + sum(r.height for r in tbl.rows)) / 914400
clone_text(by[122], ["Table 1 summarizes every dataset; Figure 1 shows the WELFake pipeline."], 14.3, "Table 1 reference")
pic, cap = by[129], by[130]
tcap = clone_text(cap, ["Table 1. Dataset sizes and what exploring each dataset showed, by track."], TABLE_BOTTOM + 0.2, "Table 1 caption")
FIG_W = 8.6
ratio = pic.height / pic.width
pic.width, pic.height = Inches(FIG_W), int(Inches(FIG_W) * ratio)
pic.left = Inches(0.9 + (10.2 - FIG_W) / 2); pic.top = Inches(TABLE_BOTTOM + 0.78)
cap.top = pic.top + pic.height + Inches(0.1)
# 5) columns 2 and 3: spread sections so all four columns end at the same height
def shift(ids, dy):
    for i in ids: by[i].top = by[i].top + Inches(dy)
shift(range(139, 145), 0.5); shift(range(145, 149), 1.0)      # column 2
shift(range(154, 158), 0.5); shift(range(158, 162), 1.0)      # column 3
p.save(DST)
print("table bottom (given):", TABLE_BOTTOM, "| figure bottom:", round((pic.top + pic.height) / 914400, 2), "| fig caption bottom:", round((cap.top + cap.height) / 914400, 2), "| key-findings panel top: 30.7")
