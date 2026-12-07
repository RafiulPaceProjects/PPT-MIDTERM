"""Rebalance the three research tracks in an existing SARD poster PPTX.

This is a layout-and-copy pass only. It preserves the existing Pace template,
figures, model outputs, QR code, and editable PowerPoint shapes.
"""
import copy
import sys

from PIL import ImageFont
from pptx import Presentation
from pptx.util import Inches
from pptx.oxml.ns import qn


SRC, DST = sys.argv[1:3]
prs = Presentation(SRC)
slide = prs.slides[0]
by = {shape.shape_id: shape for shape in slide.shapes}
inch = lambda value: value / 914400
BODY_PITCH = 25.74 / 72
FONT = "/System/Library/Fonts/Supplemental/Arial.ttf"


def wrap(text, size, width=9.95):
    """Match the poster builder's balanced line breaks for a known font."""
    font = ImageFont.truetype(FONT, size * 10)
    words = text.split()
    width_in = lambda value: font.getlength(value) / 720
    greedy, current = [], ""
    for word in words:
        candidate = (current + " " + word).strip()
        if width_in(candidate) <= width:
            current = candidate
        else:
            greedy.append(current)
            current = word
    greedy.append(current)
    count, n = len(greedy), len(words)
    if count < 3:
        return greedy

    infinity = float("inf")
    cost = lambda i, j, last: infinity if width_in(" ".join(words[i:j])) > width else (
        0 if last else (width - width_in(" ".join(words[i:j]))) ** 2
    )
    dp = [[infinity] * (n + 1) for _ in range(count + 1)]
    back = [[0] * (n + 1) for _ in range(count + 1)]
    dp[0][0] = 0
    for k in range(1, count + 1):
        for j in range(k, n + 1):
            for i in range(k - 1, j):
                if dp[k - 1][i] == infinity:
                    continue
                value = dp[k - 1][i] + cost(i, j, k == count and j == n)
                if value < dp[k][j]:
                    dp[k][j], back[k][j] = value, i
    if dp[count][n] == infinity:
        return greedy
    lines, j = [], n
    for k in range(count, 0, -1):
        i = back[k][j]
        lines.append(" ".join(words[i:j]))
        j = i
    return lines[::-1]


def set_lines(shape, lines, size=None):
    body = shape._element.find(".//" + qn("p:txBody"))
    paragraphs = body.findall(qn("a:p"))
    while len(paragraphs) < len(lines):
        clone = copy.deepcopy(paragraphs[0])
        paragraphs[-1].addnext(clone)
        paragraphs = body.findall(qn("a:p"))
    for extra in paragraphs[len(lines):]:
        body.remove(extra)
    for para, text in zip(body.findall(qn("a:p")), lines):
        runs = para.findall(qn("a:r"))
        for extra in runs[1:]:
            para.remove(extra)
        run = runs[0]
        run.find(qn("a:t")).text = text
        props = run.find(qn("a:rPr"))
        props.attrib.pop("spc", None)
        if size:
            props.set("sz", str(size * 100))
        pprops = para.find(qn("a:pPr"))
        if pprops is not None:
            for before in pprops.findall(qn("a:spcBef")):
                pprops.remove(before)


def set_text(shape_id, text, size=22, width=9.95, pitch=None):
    shape = by[shape_id]
    lines = wrap(text, size, width)
    set_lines(shape, lines, size=size)
    shape.height = Inches(pitch * len(lines) + 0.03 if pitch else BODY_PITCH * len(lines) + 0.02)
    return len(lines)


def section(items):
    y, placed = 0.0, []
    for shape, gap in items:
        y += gap
        placed.append((shape, y))
        y += inch(shape.height)
    return placed, y


def stack(sections, top, end, minimum_gap, label):
    gap = (end - top - sum(height for _, height in sections)) / (len(sections) - 1)
    if gap < minimum_gap:
        raise ValueError(f"{label} does not fit: gap={gap:.2f} in")
    y = top
    for placed, height in sections:
        for shape, offset in placed:
            shape.top = Inches(y + offset)
        y += height + gap
    print(f"{label}: section gap {gap:.2f} in")


# One parallel, two-line takeaway per track: a main result and a qualification.
set_text(132, "Text. Cleaned SVM: 96.49%→96.16% without “Reuters” (−0.33 pp). External ensemble fell below both majority baselines.")
set_text(133, "Image. At 224 px, multi-generator training raised GenImage AUC 0.467→0.886; CIFAKE transfer AUC was 0.427.")
set_text(134, "Image + caption. Fine-tuning raised macro-F1 0.204→0.602; adding images lowered frozen accuracy 27.93%→26.42%.")

# Make the contents of the two results columns explicit at the same heading level.
by[149].text_frame.paragraphs[0].runs[0].text = "RESULTS: TEXT + IMAGE"
by[162].text_frame.paragraphs[0].runs[0].text = "RESULTS: IMAGE + CAPTION"

# Put the table title above the EDA table, at the existing title slot.
set_text(182, "Table 1. Dataset sizes and exploratory data findings by track.", size=18, pitch=0.29)
table_caption = by[184]
table_caption._element.getparent().remove(table_caption._element)

# Keep the text baseline figure; condense its prose to leave room around results.
set_text(155, "On FakeNewsNet and LIAR, ensemble accuracy fell below majority-class baselines (Figure 6).")
set_text(186, "The ensemble and SVM disagreed on 303 WELFake test items; on FakeNewsNet, ensemble calibration error rose to 0.255 from 0.018 on WELFake.")

# State the actual same-fold comparison and show the external result beside it.
set_text(159, "Multi-generator training raised mean held-out AUC from 0.619 to 0.693 at 32 px and from 0.467 to 0.886 at 224 px versus CIFAKE-only training (Figure 7).")
set_text(187, "Removing CLIP or DINOv2 lowered 224 px held-out AUC by 0.052 and 0.029; removing frequency features raised it by 0.013. External AUC was 0.427 on CIFAKE and 0.615 on StyleGAN faces at 224 px. CIFAKE’s SD v1.4 fakes are related to SD1.5/Wukong sources in GenImage training.")

# Preserve the three chart sources and enlarge them equally into freed space.
chart_ids = (152, 156, 160)
chart_ratios = {sid: inch(by[sid].height) / inch(by[sid].width) for sid in chart_ids}
def make_col3(width):
    for sid in chart_ids:
        by[sid].width = Inches(width)
        by[sid].height = Inches(width * chart_ratios[sid])
        by[sid].left = Inches(24.9 + (10.2 - width) / 2)
    return [
        section([(by[150], 0), (by[151], 0.11), (by[152], 0.21), (by[153], 0.14), (by[185], 0.20)]),
        section([(by[154], 0), (by[155], 0.11), (by[156], 0.21), (by[157], 0.14), (by[186], 0.20)]),
        section([(by[158], 0), (by[159], 0.11), (by[160], 0.21), (by[161], 0.14), (by[187], 0.20)]),
    ]

for tenths in range(102, 54, -1):
    sections = make_col3(tenths / 10)
    gap = (34.4 - 6.57 - sum(height for _, height in sections)) / 2
    if gap >= 0.36:
        break
else:
    raise ValueError("Text and image results do not fit in column 3")
stack(sections, 6.57, 34.4, 0.36, "text and image results")
print(f"Figures 5–7: {tenths / 10:.1f} in wide")

# Separate the three paired-input evaluation statements and retain their distinct metrics.
set_text(189, "The MMFakeBench-fine-tuned checkpoint scored 51.04% on NewsCLIPpings vs 51.41% for zero-shot LAYA-Vision. On VERITE, it scored 35.06% vs 34.67% zero-shot. Adding images changed frozen-model VERITE accuracy by −0.2 pp (95% interval: −3.6 to +3.1).")
set_text(168, "Figure 8. Category F1 and macro-F1 (mean of four class F1 scores) for frozen and fine-tuned LAYA-Vision on 9,999 matched pairs. Paired macro-F1 gain: 0.398 (95% interval: 0.385–0.411).", size=18, pitch=0.29, width=9.95)

# Give Figure 8 the full column width and put its shortened caption directly below.
figure8 = by[167]
figure8_ratio = inch(figure8.height) / inch(figure8.width)
figure8.width = Inches(10.2)
figure8.height = Inches(10.2 * figure8_ratio)
figure8.left = Inches(36.9)

set_text(172, "On text, the ensemble fell below majority baselines on both external datasets; on images, multi-generator training improved held-out GenImage AUC, but CIFAKE AUC was 0.427 at 224 px. On MMFakeBench, adding images reduced frozen accuracy by 1.51 pp while matched-input fine-tuning raised macro-F1 from 0.204 to 0.602; transferred accuracy was 0.37 pp lower on NewsCLIPpings and 0.39 pp higher on VERITE than zero-shot LAYA-Vision. Future work should test newly collected sources and allow the model to abstain when evidence is uncertain.")

def make_col4():
    figure8.top = Inches(0)  # assigned its position by the same section stack below
    by[168].top = Inches(figure8.height + 0.14)
    return [
        section([(by[163], 0), (by[164], 0.11)]),
        section([(by[165], 0), (by[166], 0.11), (by[167], 0.21), (by[168], 0.14)]),
        section([(by[188], 0), (by[189], 0.11)]),
        section([(by[169], 0), (by[170], 0.11)]),
        section([(by[190], 0), (by[191], 0.11)]),
        section([(by[171], 0), (by[172], 0.20)]),
        section([(by[173], 0), (by[174], 0.20)]),
        section([(by[175], 0), (by[176], 0.20)]),
    ]

sections = make_col4()
stack(sections, 6.57, 30.75, 0.26, "image and caption results")
print(f"Figure 8: {inch(figure8.width):.1f} × {inch(figure8.height):.2f} in")

prs.save(DST)
print(f"Wrote {DST}")
