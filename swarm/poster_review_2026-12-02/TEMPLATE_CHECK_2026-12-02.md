# Check of the five uploaded poster templates, 2026-12-02
# Inspected with python-pptx (sizes, shapes, fonts) and rendered with LibreOffice.
# Wireframe fitted to the recommended template: wireframe_v3_template02_48x36.png.

## Findings

| File | Slide size | What it is | Verdict |
|---|---|---|---|
| Poster_Template_01 | 48 x 36 in, landscape | Blue header band, two Pace logos, 4 light-blue columns | Usable. Second choice |
| Poster_Template_02 | 48 x 36 in, landscape | White header, two Pace logos, 4 outlined columns, thin pale-blue bars top and bottom | **Use this one** |
| Poster_Template_03 | 48 x 36 in, landscape | Pink-to-orange gradient header and footer | Do not use: the orange fights the vermillion accent and breaks the one-accent rule |
| Poster_Template1_1 | 48 x 36 in, landscape | A filled poster from an earlier capstone team (arXiv, SciBERT); header text names "Faculty Advisor Dr. Krishna Bathula" and "Analytics Capstone Project" | Do not build on it; use its header wording as the model for ours |
| Poster_Template_05 | 22 x 12.4 in (16:9) | A past student's finished poster, not a print template | Do not use: wrong size and shape. It shows the house norm: dense text in 4 columns |

## What this settles

1. **Board size.** All four print templates are 48 x 36 in landscape (the
   file names say "36x48"). The size assumption now has the department's own
   templates behind it. Still worth one line to the organiser to confirm the
   physical board, but it is no longer a guess.
2. **Author line format.** Template1_1 shows the department pattern:
   "Author1, Author2 ... and Faculty Advisor Dr. Krishna Bathula". So Dr.
   Bathula belongs in the author line as Faculty Advisor. The open question
   from the earlier review narrows to: is "Harshitha Bathula" a team member,
   or a mix-up with the advisor's name?
3. **Header is fixed.** Every template has the same header: Pace logo at both
   top corners, centred title (72 pt), authors (54 pt), school line (48 pt),
   all Arial. Keep it. It replaces the left-aligned title strip and single
   logo in my earlier spec. Header depth in Template 02: 14.4% of the height.

## Problems found in the templates

- **Logo resolution is low.** The Pace logo is a 539 x 327 px image shown at
  6.1 x 3.7 in, about 88 dpi. It will look soft at print size. Get a vector
  or 300 dpi version of the Pace logo from the university brand pages before
  printing.
- **Fonts.** Templates 01 and 03 use Arial; Template 02's body uses the
  theme font Calibri. If you build in PowerPoint, use Arial throughout (it is
  on every machine, including the print shop's). Use Inter only if you export
  a PDF with fonts embedded and print from that PDF.
- **Typo in two templates:** "DATASET PREPERATION" (Templates 02 and 03).
  It disappears with our layout, but fix it if you keep any template heading.
- **The four-column body is the classic wall-of-text format.** Keep the
  header; replace the body with the table layout (architecture v2).

## Our layout on Template 02

Header kept as given (0 to 14.4% H). Below it, architecture v2 moves down and
tightens slightly:

| Block | Top | Height |
|---|---|---|
| Claim band | 15.8% H | 12.2% H (headline at 120 pt, two lines) |
| Table header | 29.4% H | 5.2% H |
| Row 1 Text | 34.6% H | 13.0% H |
| Row 2 Image | 48.2% H | 13.0% H |
| Row 3 LAYA | 61.8% H | 15.2% H |
| Literature row | 77.6% H | 5.4% H |
| Bottom band | 86.2% H | 10.5% H |

Columns are unchanged from ARCHITECTURE_V2_2026-12-02.md.

## If the judges expect the template's sections

The templates name Introduction, Literature Review, Dataset, Methodology,
Results, Conclusions, References. Our layout carries every one, in a
different shape. Know where each is, so you can point:

| Template section | Where it is on our poster |
|---|---|
| Introduction | The claim band |
| Literature review | The literature row (dashed) |
| Dataset | Row labels and the proof panels (WELFake, CIFAKE, MMFakeBench, and the rest) |
| Methodology | The four axis columns and the row labels |
| Results and analysis | The proof column |
| Conclusions | The rule sentence in the bottom band |
| References | Missing: add one 24 pt line in the bottom band (3 or 4 names) and the full list behind the QR code |

## Correction, 2026-12-02 (owner direction)

The owner chose Template 02 and directed that the template is not to be
changed. The earlier starter file, which removed the column outlines from the
master and replaced the four-column body, is withdrawn and deleted.
SARD_poster_template02.pptx replaces it: master, layout, theme, header, logos,
column outlines, and every section heading and its position are kept as given
(master and layout XML checked identical in content to the template). Content
fills the template's own body placeholders in the template's text style; the
grid sits at the top of column 2 and the claim at the top of column 3, in the
space the template leaves above METHODOLOGY and RESULTS & ANALYSIS. The
template's heading "DATASET PREPERATION / EDA" is left as given.

## Update, 2026-12-02: the row table is back, inside the template

The owner asked for the v2 row-table architecture. It now lives inside
Template 02's RESULTS & ANALYSIS column: one header row with the four axis
names, then one row per detector (its four axis cells, one marked orange),
with that detector's proof directly under its row. The typical reviewed
system appears as the same kind of row (dashed) under BACKGROUND / LITERATURE
REVIEW. The reporting standard takes the open space at the top of column 2.
Template master, layout, and theme are still unchanged in content.
