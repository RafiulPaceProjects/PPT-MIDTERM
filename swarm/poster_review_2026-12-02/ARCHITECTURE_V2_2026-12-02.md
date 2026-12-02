# Poster architecture v2: the table is the poster
# 2026-12-02. Supersedes the zone layout in Part A2 of
# POSTER_SPEC_AND_RESEARCH_REVIEW_2026-12-02.md if adopted. Copy, colours,
# type floors, and the review in that file still apply.
# Wireframe: wireframe_v2_48x36.png (to scale, 48 x 36 in assumed).

## The idea in one line

The paper says "print the row beside the number". So the poster is one
table: each detector is one row, read left to right: what it is, its four
axes, where it broke, and the proof. Every number sits at the end of its own
row, so the poster obeys its own rule by construction.

## Why this beats the three-column layout

- Proximity. In the old layout the text failure sat in the centre grid and
  its proof sat in a separate right bar, across a gutter. The eye had to
  match row 1 to panel 1. Here they are on the same line.
- Fewer chunks. Four blocks (title, claim band, table, bottom band) instead
  of six. Calmer at a glance.
- Rhythm. Three rows with the same structure. Once the eye has read one row,
  it knows how to read the next two.
- The review joins the same picture. The literature row sits under the three
  tracks with dashed borders, so the review and the case studies read as one
  table.
- The row tags from the old spec are no longer needed. The row is the tag.

What it gives up: the silent-presenter bar. Its content moves into the
row-label cells (one line of setup per track) and the QR code.

## Geometry, percent of board

| Block | Left | Width | Top | Height |
|---|---|---|---|---|
| Title strip | 2.5% W | 95% W | 3.3% H | 7.7% H |
| Claim band | 2.5% W | 95% W | 12.4% H | 14.6% H |
| Table header | 2.5% W | 95% W | 29.2% H | 5.8% H |
| Row 1 Text | 2.5% W | 95% W | 35.0% H | 13.2% H |
| Row 2 Image | 2.5% W | 95% W | 48.8% H | 13.2% H |
| Row 3 LAYA | 2.5% W | 95% W | 62.6% H | 15.4% H |
| Literature row | 2.5% W | 95% W | 78.6% H | 5.4% H |
| Bottom band | 2.5% W | 95% W | 86.2% H | 10.5% H |

Columns: row label 2.5% to 13.5% W (5.3 in); four axis cells of 9.6% W
(4.6 in) from 14.0% W with 0.5% W gaps; proof panel 55.0% to 97.5% W
(20.4 in). Row gaps 0.6% H.

Type changes from the main spec: axis cell text 26 pt (cells are narrower);
proof heading sentences 32 pt; big numbers 72 pt; everything else as in A3.
Nothing below 24 pt.

## The LAYA proof: one bar of 9,999 items

A single bar, split into four parts, all from mmfb_resim_out.json:
decided and right 4,070; decided and wrong 2,303; held back as 'uncertain'
but right 2,059; held back and wrong 1,567. A black tick marks the decided
edge (6,373). Under it, the three standard numbers: 63.7% decided, 2,059
right answers held back, 0.361 error on decided items [0.350, 0.373]. The
bar is the standard drawn as a picture: you can see the held-back right
answers that a single accuracy number hides. Keep the line "0.361 is
arithmetic, not a passed test" in 24 pt under it, and the 0.6020 forced
choice line, if they fit; if not, they go to the paper behind the QR.

## Row order

Text, Image, LAYA: simple to complex, and it ends on the proposal right
above the bottom rule. (Putting LAYA first would make the three red cells a
neat staircase down and to the right, but would bury the proposal at the
top. Narrative wins.)
