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
WRAPPED, PARA_END = set(), set()
def wrap_para(text, size, width=9.95):
    out = _wrap_para(text, size, width)
    WRAPPED.update(out[:-1]); PARA_END.add(out[-1]); return out
def _wrap_para(text, size, width=9.95):
    """Same line count as greedy wrapping, but breaks chosen to minimise squared slack (even right edge)."""
    f = ImageFont.truetype(REG, size * 10); words = text.split()
    W = lambda s: f.getlength(s) / 10 / 72
    greedy, cur = [], ""
    for w in words:
        t_ = (cur + " " + w).strip()
        if W(t_) <= width: cur = t_
        else: greedy.append(cur); cur = w
    greedy.append(cur); n = len(greedy)
    if n < 3: return greedy
    N = len(words); INF = float("inf")
    cost = lambda i, j, last: (INF if W(" ".join(words[i:j])) > width else (0 if last else (width - W(" ".join(words[i:j]))) ** 2))
    dp = [[INF] * (N + 1) for _ in range(n + 1)]; bk = [[0] * (N + 1) for _ in range(n + 1)]; dp[0][0] = 0
    for k in range(1, n + 1):
        for j in range(k, N + 1):
            for i in range(k - 1, j):
                if dp[k - 1][i] == INF: continue
                c = dp[k - 1][i] + cost(i, j, k == n and j == N)
                if c < dp[k][j]: dp[k][j] = c; bk[k][j] = i
    if dp[n][N] == INF: return greedy
    out, j = [], N
    for k in range(n, 0, -1):
        i = bk[k][j]; out.append(" ".join(words[i:j])); j = i
    return out[::-1]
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

# ---------- trim blank top/bottom margins inside the column 2 figure images (PNG and SVG copies) ----------
import io as _io, re as _re2
from PIL import Image as _Img, ImageChops as _Chops
def trim_fig(pid, pad_in=0.08):
    pic = by[pid]; blip = pic._element.find('.//' + qn('a:blip'))
    ppart = sl.part.related_part(blip.get(qn('r:embed')))
    im = _Img.open(_io.BytesIO(ppart.blob)).convert('RGB'); W, H = im.size
    bb = _Chops.difference(im, _Img.new('RGB', im.size, (255, 255, 255))).point(lambda v: 255 if v > 12 else 0).getbbox()
    pad = int(pad_in * W / IN(pic.width) * 1.0)
    y0, y1 = max(0, bb[1] - pad), min(H, bb[3] + pad)
    buf = _io.BytesIO(); im.crop((0, y0, W, y1)).save(buf, 'PNG'); ppart._blob = buf.getvalue()
    sv = blip.find('.//{http://schemas.microsoft.com/office/drawing/2016/SVG/main}svgBlip')
    spart = sl.part.related_part(sv.get(qn('r:embed'))); t = spart.blob.decode('utf8')
    head = _re2.search(r'<svg[^>]*>', t).group(0)
    vb = [float(v) for v in _re2.search(r'viewBox="([^"]+)"', head).group(1).split()]
    k = vb[3] / H; nvb = f'{vb[0]} {vb[1] + y0 * k:.3f} {vb[2]} {(y1 - y0) * k:.3f}'
    hm = _re2.search(r'height="([\d.]+)([a-z]*)"', head)
    nh = f'height="{float(hm.group(1)) * (y1 - y0) / H:.3f}{hm.group(2)}"'
    nhead = _re2.sub(r'viewBox="[^"]+"', f'viewBox="{nvb}"', head).replace(hm.group(0), nh)
    spart._blob = t.replace(head, nhead, 1).encode('utf8')
    old_h = IN(pic.height); pic.height = int(pic.width * (y1 - y0) / W)
    print(f"  trimmed figure {pid}: {old_h:.2f} in -> {IN(pic.height):.2f} in tall")
for _pid, _cap in ((129, 130), (137, 138), (143, 144), (147, 148)):
    _gap = by[_cap].top - (by[_pid].top + by[_pid].height)
    trim_fig(_pid)
    by[_cap].top = by[_pid].top + by[_pid].height + Inches(0.14)
ABS_TEXT = ("We tested how a publisher cue, the set of training generators, and access to images affected three "
 "misinformation benchmarks. Removing \u201cReuters\u201d had a small effect, broader training sources improved held-out "
 "image AUC, and adding images lowered frozen LAYA-Vision accuracy on MMFakeBench.")   # two sentences (professor revision 1)
ABS_LINES = wrap_para(ABS_TEXT, 22)
ABS_H = body_h(len(ABS_LINES))
INTRO_TEXT = ("Detectors can score well on familiar data by using cues such as a publisher name or a generator\u2019s visual "
 "signature. We ask whether a text detector relies on one publisher word, whether more training generators help on "
 "unseen ones, and whether adding the image helps an image\u2013caption model.")
INTRO_LINES = wrap_para(INTRO_TEXT, 22)
INTRO_H = body_h(len(INTRO_LINES))
# ---------- column 1 budget -> choose the largest table font that leaves comfortable gaps ----------
COL_TOP, COL_END = 5.9, 30.35      # key-findings panel starts at 30.73
fixed = 0.7 + ABS_H + 0.7 + INTRO_H + 1.8    # abstract, introduction, literature blocks (heading + text)
choice = None
for fs in (22, 21, 20, 19, 18):
    lines, heights, head_h = table_geometry(fs)
    H = head_h + sum(heights)
    data_block = 1.3 + H + 0.2 + 0.4
    gap = (COL_END - COL_TOP - fixed - data_block) / 3
    print(f"font {fs} pt: table {H:.2f} in, lines {lines}, section gap {gap:.2f} in")
    if gap >= 0.35 and choice is None: choice = (fs, lines, heights, head_h, H, gap)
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
put(119, y); put(120, y + 0.7); set_lines(by[120], INTRO_LINES); by[120].height = Inches(INTRO_H); y += 0.7 + INTRO_H + GAP   # introduction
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
FIG_W = 10.2
ratio = pic.height / pic.width
pic.width, pic.height = Inches(FIG_W), int(Inches(FIG_W) * ratio)
COL2_X = 12.9
pic.left = Inches(COL2_X + (10.2 - FIG_W) / 2)
cap.left = Inches(COL2_X)
blockB = IN(pic.height) + 0.14 + IN(cap.height)             # figure + caption
M_TXT = ("Each task uses its own split and metric: accuracy for text, held-out ROC AUC for images, and four-class "
 "macro-F1 for MMFakeBench. Figure 1 shows how the three detectors fit into the proposed shared interface.")
_ml = wrap_para(M_TXT, 22); _old = IN(by[136].height); set_lines(by[136], _ml); by[136].height = Inches(body_h(len(_ml)))
_dh = IN(by[136].height) - _old
for _k in (137, 138): by[_k].top = by[_k].top + Inches(_dh)
DET = {
 140: ("The ensemble averages fake-class probabilities from a calibrated linear SVM on TF-IDF features and a fine-tuned "
       "DistilBERT, trained on a 70/15/15 split (Figure 2). The Reuters test uses a separate cleaned-text SVM.", ()),
 142: ("A small MLP head combines frozen CLIP ViT-B/16 and DINOv2-small embeddings with 42 radial frequency features. Each "
       "GenImage generator is held out in turn at 32, 64, 128 and 224 px, with CIFAKE-only training as the comparison "
       "(Figure 3). The decision threshold is set on a 15% validation split of the training data, and ranges are 95% "
       "bootstrap intervals.", (143, 144)),
 146: ("We vary the input to a frozen LAYA-Vision checkpoint, then compare frozen and fine-tuned checkpoints with image and "
       "text fixed (Figure 4). The fine-tuned model was chosen on a 105-item tuning split, and the test split was scored once.", (147, 148)),
}
for _tid, (_txt, _below) in DET.items():
    _ln = wrap_para(_txt, 22); _o = IN(by[_tid].height); set_lines(by[_tid], _ln); by[_tid].height = Inches(body_h(len(_ln)))
    for _k in _below: by[_k].top = by[_k].top + Inches(IN(by[_tid].height) - _o)
c2 = {k: (IN(by[k].top), IN(by[k].top + by[k].height)) for k in range(135, 149)}
blocks = {"A": (135, 138), "C": (139, 140), "D": (141, 144), "E": (145, 148)}
span = {k: c2[b][1] - c2[a][0] for k, (a, b) in blocks.items()}
span["A"] = c2[138][1] - c2[135][0]
COL2_END = 34.45
free = COL2_END - COL_TOP + 0.04 - (span["A"] + blockB + span["C"] + span["D"] + span["E"])
G2 = free / 4
print(f"column 2: blocks {span} figure block {blockB:.2f}, gap {G2:.2f} in")
assert G2 >= 0.3, G2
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
def rewrite(sid, text, size=22, pitch=None):
    lines = wrap_para(text, size); set_lines(by[sid], lines)
    by[sid].height = Inches(len(lines) * pitch + 0.03 if pitch else body_h(len(lines)))
def section(items):
    y, out = 0.0, []
    for sh, gap in items:
        y += gap; out.append((sh, y)); y += IN(sh.height)
    return out, y
def stack(sections, top, end, label):
    heights = [h for _, h in sections]; g = (end - top - sum(heights)) / (len(sections) - 1)
    print(f"{label}: section heights {[round(h,2) for h in heights]}, gap {g:.2f} in"); assert 0.2 <= g <= 0.9, g
    y = top
    for placed, h in sections:
        for sh, dy in placed: sh.top = Inches(y + dy)
        y += h + g
def fit(pics, x0, build, top, end, target):
    """Largest figure width (<= 10.2 in) that keeps the section gap >= target."""
    for w10 in range(102, 54, -1):
        W = w10 / 10
        for pid, ratio in pics:
            by[pid].width = Inches(W); by[pid].height = Inches(W * ratio); by[pid].left = Inches(x0 + (10.2 - W) / 2)
        secs = build(); g = (end - top - sum(h for _, h in secs)) / (len(secs) - 1)
        if g >= target: print(f"  figure width {W:.1f} in"); return secs
    raise SystemExit(f"column does not fit: gap at smallest figure {g:.2f} in, section heights {[round(h,2) for _, h in secs]}")
CAP_PITCH = 0.29

# ---- column 3: text and image results ----
E3 = {
 "base": "Logistic regression, random forest and naive Bayes all scored lower. Removing \u201cReuters\u201d cost the cleaned SVM only 0.33 points, so the cue does not explain the high score.",
 "transfer": "Disagreement between the SVM and DistilBERT is a warning sign. Ensemble accuracy was 99.88% when they agreed and 87.13% on the 303 WELFake articles where they disagreed (63.51% vs 41.13% on FakeNewsNet). On LIAR they disagreed on 6,641 of 12,810 claims and the signal failed. Expected calibration error rose from 0.018 on WELFake to 0.255 on FakeNewsNet.",
 "image": "Removing CLIP lowered 224 px held-out AUC by 0.052 and removing DINOv2 by 0.029; removing frequency features raised it by 0.013. ADM (0.775) and VQDM (0.800) were the hardest held-out generators. Retrained on all seven, the detector reached 0.818 AUC on CIFAKE at 32 px but 0.427 at 224 px, and 0.592 to 0.665 on StyleGAN faces.",
}
n_base = para(151, E3["base"], "Text baseline note")
n_tr = para(151, E3["transfer"], "Text transfer note")
n_im = para(151, E3["image"], "Image transfer note")
R3 = 1683 / 3060
def build3():
    return [section([(by[150], 0), (by[151], 0.11), (by[152], 0.21), (by[153], 0.14), (n_base, 0.2)]),
            section([(by[154], 0), (by[155], 0.11), (by[156], 0.21), (by[157], 0.14), (n_tr, 0.2)]),
            section([(by[158], 0), (by[159], 0.11), (by[160], 0.21), (by[161], 0.14), (n_im, 0.2)])]
secs3 = fit([(152, R3), (156, R3), (160, R3)], 24.9, build3, 6.57, 34.4, 0.36)
stack(secs3, 6.57, 34.4, "column 3")

# ---- column 4: image + caption results ----
FIG8 = "figures/fig8_mmfakebench_per_category_f1.png"
blip = by[167]._element.find('.//' + qn('a:blip'))
sl.part.related_part(blip.get(qn('r:embed')))._blob = open(FIG8, 'rb').read()
svgb = blip.find('.//{http://schemas.microsoft.com/office/drawing/2016/SVG/main}svgBlip')
assert svgb is not None
sl.part.related_part(svgb.get(qn('r:embed')))._blob = open(FIG8.replace('.png', '.svg'), 'rb').read()
R8 = 1080 / 3060
rewrite(164, "Frozen, four-class accuracy on 9,999 common pairs was 27.93% with text alone and 26.42% with image and text, below the 30.0% majority-label reference. Edited images had 2.6% recall.")
rewrite(166, "With input fixed, fine-tuning raised macro-F1 from 0.204 to 0.602 and accuracy to 61.30% (Figure 8). Text edits were easiest to spot (F1 0.829); most errors confused original with mismatched pairs.")
rewrite(168, "Figure 8. F1 per MMFakeBench category and macro-F1 (the mean of the four F1 scores) for frozen and fine-tuned LAYA-Vision on 9,999 matched test pairs. Paired macro-F1 gain: 0.398 (95% interval 0.385\u20130.411).", size=18, pitch=CAP_PITCH)
oth_h = clone_text(by[169], ["Other image\u2013caption tests"], "Other tests heading")
oth_t = para(170, "The NewsCLIPpings specialist scored 51.04% vs 51.41% zero-shot. On VERITE, the MMFakeBench-tuned model reached 35.06% vs 34.67% zero-shot. Adding images changed frozen VERITE accuracy by −0.2 pp (95% interval: −3.6 to +3.1).", "Other tests text")
LIM = ("Tasks use different data and metrics, so scores are not comparable. WELFake was viewed during development, FakeNewsNet has only 426 articles, and the MMFakeBench model was chosen on 105 tuning items after the test split was inspected, so its gain is descriptive.")
CON_PARAS = [
 "A high benchmark score did not show that a detector had learned what makes content false. All three detectors lost accuracy when the evidence changed, and better training helped only partly. Misinformation detectors therefore need varied training data and testing outside the benchmark they were trained on.",
 "In future: retest on fresh data, and train without source cues on more varied sources. Add retrieved evidence, such as fact-check articles, and let each detector answer \u201cUncertain\u201d instead of guessing.",
 "The demo app could become a screening tool that explains its verdicts to fact-checkers and newsrooms, and extend to social media, other languages and video.",
]
limH = clone_text(by[171], ["LIMITATIONS"], "Limitations heading")
limT = para(172, LIM, "Limitations text")
_cl, _starts = [], []
for _p in CON_PARAS:
    _starts.append(len(_cl)); _cl += wrap_para(_p, 22)
set_lines(by[172], _cl)
for _k, _pe in enumerate(by[172]._element.findall('.//' + qn('a:p'))):
    if _k in _starts[1:]:
        _pp = _pe.find(qn('a:pPr'))
        if _pp is None:
            _pp = etree.Element(qn('a:pPr')); _pe.insert(0, _pp)
        for _o in _pp.findall(qn('a:spcBef')): _pp.remove(_o)
        _sb = etree.Element(qn('a:spcBef')); etree.SubElement(_sb, qn('a:spcPts'), val="900")
        _ln = _pp.find(qn('a:lnSpc')); (_ln.addnext(_sb) if _ln is not None else _pp.insert(0, _sb))
by[172].height = Inches(body_h(len(_cl)) + 0.125 * (len(_starts) - 1))
refs_txt = " ".join(l.strip() for l in by[174].text_frame.text.split("\n"))
import re as _re
ref_items = [x.strip() for x in _re.split(r"(?=\[\d\])", refs_txt) if x.strip()]
ref_lines = [ln for r in ref_items for ln in wrap_para(r, 18)]
set_lines(by[174], ref_lines, size=18)
for para_el in by[174]._element.findall('.//' + qn('a:p')):
    pPr = para_el.find(qn('a:pPr'))
    if pPr is None:
        pPr = etree.Element(qn('a:pPr')); para_el.insert(0, pPr)
    for old in pPr.findall(qn('a:lnSpc')): pPr.remove(old)
    ln = etree.Element(qn('a:lnSpc')); etree.SubElement(ln, qn('a:spcPts'), val="2200"); pPr.insert(0, ln)
by[174].height = Inches(len(ref_lines) * 22.0 / 72 + 0.05)
def build4():
    return [section([(by[163], 0), (by[164], 0.11)]),
            section([(by[165], 0), (by[166], 0.11), (by[167], 0.21), (by[168], 0.14)]),
            section([(oth_h, 0), (oth_t, 0.11)]),
            section([(by[169], 0), (by[170], 0.11)]),
            section([(limH, 0), (limT, 0.2)]),
            section([(by[171], 0), (by[172], 0.2)]),
            section([(by[173], 0), (by[174], 0.2)]),
            section([(by[175], 0), (by[176], 0.2)])]
secs4 = fit([(167, R8)], 36.9, build4, 6.57, 30.75, 0.26)
stack(secs4, 6.57, 30.75, "column 4")
# ---------- justify: distribute every wrapped line (all but the last line of each paragraph) ----------
def justify_columns():
    n_shapes = n_lines = 0
    for sh in sl.shapes:
        if not sh.has_text_frame or IN(sh.width) < 9.5: continue
        ps = sh._element.findall('.//' + qn('a:p'))
        if len(ps) < 2: continue
        info = []
        for pe in ps:
            rs = pe.findall(qn('a:r'))
            if len(rs) != 1: info = None; break
            rp = rs[0].find(qn('a:rPr'))
            if rp is None or rp.get('sz') is None or rp.get('b') == '1': info = None; break
            info.append((pe, rs[0].find(qn('a:t')).text or "", int(rp.get('sz')) / 100))
        if not info: continue
        n_shapes += 1
        for k in range(len(info) - 1):
            pe, txt, size = info[k]; nxt = info[k + 1][1].split()
            if not nxt or not txt.strip(): continue
            f = ImageFont.truetype(REG, size * 10)
            is_wrapped = txt in WRAPPED or (txt not in PARA_END and f.getlength(txt + " " + nxt[0]) / 10 / 72 > 9.95)
            if is_wrapped:
                slack_pt = (9.95 - f.getlength(txt) / 10 / 72) * 72
                spc = int(slack_pt * 100 / len(txt) * 1.02)               # extra tracking in 1/100 pt per character
                if 0 < spc <= 160:
                    pe.findall(qn('a:r'))[0].find(qn('a:rPr')).set('spc', str(spc)); n_lines += 1
    print(f"justified {n_lines} wrapped lines in {n_shapes} text blocks")
justify_columns()
p.save(DST)
print(f"table top {TOP:.2f}, bottom {TABLE_BOTTOM:.2f}, caption bottom ~{TABLE_BOTTOM + 0.2 + 0.35:.2f} (key findings at 30.73)")
