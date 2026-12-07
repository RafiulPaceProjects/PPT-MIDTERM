"""Poster rebuild. Input: poster pptx that already carries the new QR. Output: pptx with
 - column 1: intro sections + one EDA table (Table 1) for every dataset, evenly spaced
 - column 2: WELFake pipeline figure placed above 'Text detector' (figures renumbered: architecture = Figure 1, WELFake = Figure 2)
 - columns 3 and 4 spread so every column ends at the same height."""
import sys, copy
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
from lxml import etree
from PIL import ImageFont

SRC, DST = sys.argv[1], sys.argv[2]
NAVY, INK, BAND = RGBColor(0x1F,0x3A,0x5F), RGBColor(0x1A,0x24,0x30), RGBColor(0xEE,0xF3,0xFB)
LINE_K = 1.22                      # rendered line height = 1.22 x font size (measured)
p = Presentation(SRC); sl = p.slides[0]
by = {s.shape_id: s for s in sl.shapes}
IN = lambda emu: emu / 914400

# ---------- table content ----------
rows = [
 ("Text: WELFake", "63,678 articles after 8,456 duplicates were removed; 44,574 train, 9,552 validation, 9,552 test",
  "Always guessing “real” scores 54.6%. “Reuters” is in 61.8% of real but 1.6% of fake training articles, a possible shortcut."),
 ("Text: ISOT", "10,000 articles sampled from 39,105",
  "Every article also appears in WELFake, so it is a familiar-source check, not an unseen test."),
 ("Text: FakeNewsNet", "426 articles (245 real, 181 fake) kept from 556 after cleaning",
  "Third-party copy of the text. A first-200-letter check found 1 of 426 articles in WELFake. Always guessing “real” scores 57.5%."),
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
HDR = ("Dataset and size", "What exploring it showed")
W1, W2 = 4.5, 5.7                  # inches; text width = column minus 0.1 in margins each side

def wrap_lines(text, font, width_in):
    n, cur = 1, ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if font.getlength(t) / 10 / 72 <= width_in: cur = t
        else: n, cur = n + 1, w
    return n
def row_lines(fs, name, size, finding):
    reg = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", fs * 10)
    bold = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", fs * 10)
    c1 = wrap_lines(name, bold, W1 - 0.2) + wrap_lines(size, reg, W1 - 0.2)
    c2 = wrap_lines(finding, reg, W2 - 0.2)
    return max(c1, c2)
def table_geometry(fs):
    lines = [row_lines(fs, *r) for r in rows]
    heights = [l * fs * LINE_K / 72 + 0.08 for l in lines]
    head_h = fs * LINE_K / 72 + 0.2
    return lines, heights, head_h

# ---------- column 1 budget -> choose the largest table font that leaves comfortable gaps ----------
COL_TOP, COL_END = 5.9, 30.35      # key-findings panel starts at 30.73
fixed = 2.51 + 1.8 + 1.8           # abstract, introduction, literature blocks (heading + text)
choice = None
for fs in (22, 21, 20, 19, 18):
    lines, heights, head_h = table_geometry(fs)
    H = head_h + sum(heights)
    data_block = 1.3 + H + 0.2 + 0.4
    gap = (COL_END - COL_TOP - fixed - data_block) / 3
    print(f"font {fs} pt: table {H:.2f} in, lines {lines}, section gap {gap:.2f} in")
    if gap >= 0.45 and choice is None: choice = (fs, lines, heights, head_h, H, gap)
FS, LINES, HEIGHTS, HEAD_H, H, GAP = choice
print("chosen table font:", FS, "pt")

# ---------- remove old dataset/EDA text blocks ----------
for sid in (124, 125, 126, 127, 128):
    el = by[sid]._element; el.getparent().remove(el)

# ---------- helpers ----------
def clone_text(src_shape, lines, name):
    el = copy.deepcopy(src_shape._element); sl.shapes._spTree.append(el)
    sh = [x for x in sl.shapes if x._element is el][0]; sh.name = name
    paras = el.findall('.//' + qn('a:p'))
    for extra in paras[len(lines):]: extra.getparent().remove(extra)
    for para, text in zip(paras, lines):
        runs = para.findall(qn('a:r'))
        for extra in runs[1:]: para.remove(extra)
        runs[0].find(qn('a:t')).text = text
    ids = [int(x.get('id')) for x in sl.shapes._spTree.iter(qn('p:cNvPr'))]
    el.find('.//' + qn('p:cNvPr')).set('id', str(max(ids) + 1))
    return sh
def retext(shape, old, new):
    done = 0
    for para in shape.text_frame.paragraphs:
        for r in para.runs:
            if old in r.text: r.text = r.text.replace(old, new); done += 1
    assert done == 1, (shape.shape_id, old, done)

# ---------- figure renumbering: architecture = Figure 1, WELFake pipeline = Figure 2 ----------
retext(by[136], "Figure 2 shows", "Figure 1 shows")      # methodology lead-in
retext(by[138], "Figure 2.", "Figure 1.")                 # architecture caption
retext(by[130], "Figure 1.", "Figure 2.")                 # WELFake caption
retext(by[140], "(Figure 1)", "(Figure 2)")               # text-detector paragraph

# ---------- column 1 ----------
def put(sid, top): by[sid].top = Inches(top)
y = COL_TOP
put(117, y); put(118, y + 0.7);            y += 2.51 + GAP     # abstract
put(119, y); put(120, y + 0.7);            y += 1.8 + GAP      # introduction
put(121, y); put(122, y + 0.7);            y += 1.8 + GAP      # literature
put(123, y)                                                     # datasets + EDA heading
hd = by[123].text_frame.paragraphs[0].runs[0]; hd.text = "DATASETS AND EXPLORATORY DATA ANALYSIS"
ref = clone_text(by[122], ["Table 1 summarizes every dataset; Figure 2 shows the WELFake pipeline."], "Table 1 reference")
ref.top = Inches(y + 0.75)
TOP = y + 1.3

gf = sl.shapes.add_table(len(rows) + 1, 2, Inches(0.9), Inches(TOP), Inches(W1 + W2), Inches(H))
gf.name = "EDA table"; tbl = gf.table
tbl.columns[0].width, tbl.columns[1].width = Inches(W1), Inches(W2)
tblPr = tbl._tbl.tblPr
for a in ("firstRow", "bandRow"): tblPr.set(a, "0")
sid_el = tblPr.find(qn("a:tableStyleId"))
if sid_el is not None: sid_el.text = "{2D5ABB26-0587-4C30-8999-92F81FD0307C}"   # no style, no grid

def border(cell, color="B9C9E0", w=9525):
    tcPr = cell._tc.get_or_add_tcPr()
    for tag in ("a:lnL", "a:lnR", "a:lnT", "a:lnB"):
        for old in tcPr.findall(qn(tag)): tcPr.remove(old)
    for tag in ("a:lnL", "a:lnR", "a:lnT", "a:lnB"):
        ln = etree.SubElement(tcPr, qn(tag), w=str(w if tag in ("a:lnT", "a:lnB") else 0))
        if tag in ("a:lnT", "a:lnB"):
            sf = etree.SubElement(ln, qn("a:solidFill")); etree.SubElement(sf, qn("a:srgbClr"), val=color)
        else: etree.SubElement(ln, qn("a:noFill"))
    for f in [c for c in tcPr if c.tag in (qn("a:solidFill"), qn("a:noFill"))]: tcPr.remove(f); tcPr.append(f)
def fill(cell, rgb): cell.fill.solid(); cell.fill.fore_color.rgb = rgb
def run(para, text, bold, color):
    r = para.add_run(); r.text = text; f = r.font; f.size = Pt(FS); f.bold = bold; f.name = "Arial"; f.color.rgb = color
def prep(cell):
    cell.text_frame.word_wrap = True
    cell.margin_left = cell.margin_right = Inches(0.1); cell.margin_top = cell.margin_bottom = Inches(0.04)
    cell.vertical_anchor = MSO_ANCHOR.MIDDLE
    para = cell.text_frame.paragraphs[0]; para.alignment = PP_ALIGN.LEFT; para.line_spacing = 1.0
    return para

for j, t in enumerate(HDR):
    c = tbl.cell(0, j); fill(c, NAVY); border(c, "1F3A5F"); run(prep(c), t, True, RGBColor(255, 255, 255))
tbl.rows[0].height = Inches(HEAD_H)
for i, (name, size, finding) in enumerate(rows, start=1):
    band = BAND if i % 2 == 0 else RGBColor(255, 255, 255)
    c0, c1 = tbl.cell(i, 0), tbl.cell(i, 1)
    for c in (c0, c1): fill(c, band); border(c)
    run(prep(c0), name, True, NAVY)
    para = c0.text_frame.add_paragraph(); para.line_spacing = 1.0; run(para, size, False, INK)
    run(prep(c1), finding, False, INK)
    tbl.rows[i].height = Inches(HEIGHTS[i - 1])
TABLE_BOTTOM = TOP + H
tcap = clone_text(by[130], ["Table 1. Dataset sizes and what exploring each dataset showed, by track."], "Table 1 caption")
tcap.top = Inches(TABLE_BOTTOM + 0.2)

# ---------- column 2: WELFake figure (now Figure 2) above 'Text detector' ----------
pic, cap = by[129], by[130]
FIG_W = 9.2
ratio = pic.height / pic.width
pic.width, pic.height = Inches(FIG_W), int(Inches(FIG_W) * ratio)
COL2_X = 12.9
pic.left = Inches(COL2_X + (10.2 - FIG_W) / 2)
cap.left = Inches(COL2_X)
blockB = IN(pic.height) + 0.14 + IN(cap.height)             # figure + caption
c2 = {k: (IN(by[k].top), IN(by[k].top + by[k].height)) for k in range(135, 149)}
blocks = {"A": (135, 138), "C": (139, 140), "D": (141, 144), "E": (145, 148)}
span = {k: c2[b][1] - c2[a][0] for k, (a, b) in blocks.items()}
span["A"] = c2[138][1] - c2[135][0]
COL2_END = 34.45
free = COL2_END - COL_TOP + 0.04 - (span["A"] + blockB + span["C"] + span["D"] + span["E"])
G2 = free / 4
print(f"column 2: blocks {span} figure block {blockB:.2f}, gap {G2:.2f} in")
assert G2 >= 0.4, G2
def move_block(ids, new_top):
    dy = new_top - IN(by[ids[0]].top)
    for i in ids: by[i].top = by[i].top + Inches(dy)
cursor = c2[135][1] + 0.0
endA = c2[138][1]
topB = endA + G2
pic.top = Inches(topB); cap.top = pic.top + pic.height + Inches(0.14)
endB = IN(cap.top + cap.height)
move_block(range(139, 141), endB + G2)
endC = endB + G2 + span["C"]
move_block(range(141, 145), endC + G2)
endD = endC + G2 + span["D"]
move_block(range(145, 149), endD + G2)

# ---------- column 3: spread sections so it ends with the others ----------
def shift(ids, dy):
    for i in ids: by[i].top = by[i].top + Inches(dy)
shift(range(154, 158), 0.5); shift(range(158, 162), 1.0)
p.save(DST)
print(f"table top {TOP:.2f}, bottom {TABLE_BOTTOM:.2f}, caption bottom ~{TABLE_BOTTOM + 0.2 + 0.35:.2f} (key findings at 30.73)")
