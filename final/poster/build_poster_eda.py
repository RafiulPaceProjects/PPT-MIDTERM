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
REG = "/System/Library/Fonts/Supplemental/Arial.ttf"
def wrap_para(text, size, width=9.95):
    f = ImageFont.truetype(REG, size * 10); lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if f.getlength(t) / 10 / 72 <= width: cur = t
        else: lines.append(cur); cur = w
    return lines + [cur]
BODY_PITCH = 25.74 / 72
def body_h(n): return n * BODY_PITCH + 0.02
def set_lines(shape, lines, size=None):
    body = shape._element.find('.//' + qn('p:txBody'))
    paras = body.findall(qn('a:p'))
    while len(paras) < len(lines):
        c = copy.deepcopy(paras[0]); paras[-1].addnext(c); paras = body.findall(qn('a:p'))
    for extra in paras[len(lines):]: body.remove(extra)
    for para, text in zip(body.findall(qn('a:p')), lines):
        runs = para.findall(qn('a:r'))
        for extra in runs[1:]: para.remove(extra)
        runs[0].find(qn('a:t')).text = text
        if size: runs[0].find(qn('a:rPr')).set('sz', str(int(size * 100)))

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

ABS_TEXT = ("We tested how a publisher cue, the set of training generators, and access to images affected three "
 "misinformation benchmarks. Removing \u201cReuters\u201d had a small effect (0.33 points), broader training sources "
 "improved held-out image AUC (by 0.420 at 224 px), and adding images lowered frozen LAYA-Vision accuracy on "
 "MMFakeBench (27.93% to 26.42%). Fine-tuning raised its macro-F1 from 0.204 to 0.602. Text accuracy of 99.48% inside "
 "WELFake fell to 56.10% on FakeNewsNet and 50.95% on LIAR.")
ABS_LINES = wrap_para(ABS_TEXT, 22)
ABS_H = body_h(len(ABS_LINES))
# ---------- column 1 budget -> choose the largest table font that leaves comfortable gaps ----------
COL_TOP, COL_END = 5.9, 30.35      # key-findings panel starts at 30.73
fixed = 0.7 + ABS_H + 1.8 + 1.8    # abstract, introduction, literature blocks (heading + text)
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
put(117, y); put(118, y + 0.7); set_lines(by[118], ABS_LINES); by[118].height = Inches(ABS_H); y += 0.7 + ABS_H + GAP   # abstract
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

def para(src, text, name, size=22, width=9.95):
    lines = wrap_para(text, size, width)
    sh = clone_text(by[src], lines[:1], name); set_lines(sh, lines); sh.height = Inches(body_h(len(lines))); return sh
def section(items):
    y, out = 0.0, []
    for i, (sh, gap) in enumerate(items):
        y += gap; out.append((sh, y)); y += IN(sh.height)
    return out, y
def stack(sections, top, end, label):
    heights = [h for _, h in sections]; g = (end - top - sum(heights)) / (len(sections) - 1)
    print(f"{label}: section heights {[round(h,2) for h in heights]}, gap {g:.2f} in"); assert 0.3 <= g <= 0.9, g
    y = top
    for placed, h in sections:
        for sh, dy in placed: sh.top = Inches(y + dy)
        y += h + g
E3 = {
 154: "Logistic regression scored 95.24%, random forest 93.84% and naive Bayes 87.60%. Without \u201cReuters\u201d, the cleaned SVM lost 0.33 points, so the cue helps a little but does not explain the score.",
 158: "Alone, the SVM scored 62.21% on FakeNewsNet and 46.57% on LIAR; DistilBERT scored 55.87% and 51.42%. ISOT\u2019s 99.97% is not a fair test, since its articles also appear in WELFake.",
 162: "Trained on CIFAKE alone, AUC fell from 0.619 (32 px) to 0.467 (224 px). Trained on the other GenImage generators it rose from 0.693 to 0.886; the ResNet18 comparator scored 0.649 to 0.696.",
}
for pid in (152, 156, 160):
    pc = by[pid]; r = pc.height / pc.width; pc.width = Inches(9.6); pc.height = int(Inches(9.6) * r); pc.left = Inches(24.9 + 0.3)
secs3 = []
for sub, txt, pic, cap, key, nm in ((150, 151, 152, 153, 154, "Text baseline note"), (154, 155, 156, 157, 158, "Text transfer note"), (158, 159, 160, 161, 162, "Image transfer note")):
    ex = para(151, E3[key], nm)
    secs3.append(section([(by[sub], 0), (by[txt], 0.11), (by[pic], 0.21), (by[cap], 0.14), (ex, 0.2)]))
stack(secs3, 6.57, 34.4, "column 3")
LIM = ("The three tasks use different data and scores, so they cannot be compared with each other. WELFake was viewed during "
 "development, and FakeNewsNet has only 426 articles from a third-party text copy. The MMFakeBench test split was inspected "
 "before the fine-tuned model was scored, and the model was chosen on 105 tuning items, so we read its gain as descriptive.")
CON = ("Do not trust a detector on its test score alone. Text accuracy fell below the guess-real reference on both new sources, "
 "broader image training improved held-out AUC, and fine-tuning improved MMFakeBench macro-F1 but not NewsCLIPpings or VERITE "
 "accuracy. Next, we plan to retest on fresh data, compare image effects within source groups, test more news sources and image "
 "generators, and build a demo that says \u201cuncertain\u201d when unsure.")
limH = clone_text(by[171], ["LIMITATIONS"], "Limitations heading")
limT = para(172, LIM, "Limitations text")
set_lines(by[172], wrap_para(CON, 22)); by[172].height = Inches(body_h(len(wrap_para(CON, 22))))
refs_txt = " ".join(l.strip() for l in by[174].text_frame.text.split("\n"))
import re as _re
ref_items = [x.strip() for x in _re.split(r"(?=\[\d\])", refs_txt) if x.strip()]
ref_lines = [ln for r in ref_items for ln in wrap_para(r, 18)]
set_lines(by[174], ref_lines, size=18)
REF_PITCH = 22.0 / 72                      # 18 pt text on a 22 pt line
for para_el in by[174]._element.findall('.//' + qn('a:p')):
    pPr = para_el.find(qn('a:pPr'))
    if pPr is None:
        pPr = etree.SubElement(para_el, qn('a:pPr')); para_el.insert(0, pPr)
    for old in pPr.findall(qn('a:lnSpc')): pPr.remove(old)
    ln = etree.Element(qn('a:lnSpc')); etree.SubElement(ln, qn('a:spcPts'), val="2200"); pPr.insert(0, ln)
by[174].height = Inches(len(ref_lines) * REF_PITCH + 0.05)
secs4 = [
 section([(by[163], 0), (by[164], 0.11)]),
 section([(by[165], 0), (by[166], 0.11), (by[167], 0.21), (by[168], 0.14)]),
 section([(by[169], 0), (by[170], 0.11)]),
 section([(limH, 0), (limT, 0.2)]),
 section([(by[171], 0), (by[172], 0.2)]),
 section([(by[173], 0), (by[174], 0.2)]),
 section([(by[175], 0), (by[176], 0.2)]),
]
stack(secs4, 6.57, 30.75, "column 4")
p.save(DST)
print(f"table top {TOP:.2f}, bottom {TABLE_BOTTOM:.2f}, caption bottom ~{TABLE_BOTTOM + 0.2 + 0.35:.2f} (key findings at 30.73)")
