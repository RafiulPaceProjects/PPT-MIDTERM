# Poster spec and research review, 2026-12-02
# Answer to swarm/integration_2026-12-01/DEEP_PROMPT_POSTER_AND_REVIEW.md.
# Built on that prompt and on the files in swarm/integration_2026-12-01/.
# Numbers checked against the record in this pass:
#   lost-correct 2,059 = 6,129 correct-including-uncertain minus 4,070 headline
#   correct, n = 9,999 (swarm/math_audits/mmfb_resim_out.json);
#   delivered risk 0.3614 = 1 minus decided-only accuracy 0.6386 (same file);
#   image external numbers (CIFAKE test 0.818 at 32 px, 0.427 at 224 px) from
#   lane1_ontology_map.md.
# Wireframe: wireframe_48x36.png and .svg in this folder (to scale, 1 in = 20 px;
# labels are placeholders, the exact text is in Part A5 below).
# No em dashes in this file. Paired resampling is called paired resampling.

---

## 0. Settle these four things before you print today

I did not stop to ask questions, because the print deadline is today. I took
a default for each and marked it. Each one changes the printed board.

1. **Author line. Confirm before anything else.** Your prompt lists four team
   members, including Harshitha Bathula. The poster frame and the integration
   files name three authors (Ganni, Etikela, Haider), and the record names
   Dr. Krishna Bathula as the course instructor. I cannot tell from the record
   whether Harshitha is a fourth author or the two names got crossed. A wrong
   author line is the one error that cannot be fixed after printing and that
   hurts a real person. Default in this spec: a placeholder author line.
2. **Board size.** Still an assumption (48 x 36 in landscape). Send the drafted
   email now. Every size in this spec is given as a percent of the board, and
   Part A3 gives the scaling rule.
3. **Headline layout.** I recommend a change to how the agreed sentence is
   split across the board (Part A1, item 1). Every word of the agreed sentence
   stays on the board. Default in this spec: my recommended split (Option B).
   If you keep the sentence whole (Option A), use the Option A sizes in A3.
4. **Where LAYA's accent cell sits.** I recommend moving it from Claim form to
   Evidence kind (Part A1, item 2). Without that move, the grid contradicts
   the headline. Default in this spec: Evidence kind.

---

# PART A. THE POSTER

## A1. Critique of the agreed plan, ranked by damage

**1. The headline is 21 words. The walk-past budget is about 13.**
The agreed sentence: "Three detectors, three different ways to fail: a
misinformation score is only as strong as the axis it does not report."
A reader walking past at 10 seconds gets about 13 words. Reading from the
top-left, they get "Three detectors, three different ways to fail: a
misinformation score is only as..." and walk on. The first half is a teaser.
The claim is in the second half, and the walker misses it.

- Option A (keep as is): three lines at 112 pt. Works, but the claim lands
  only for people who stop.
- **Option B (recommended):** the band carries the claim alone, 14 words:
  "A misinformation score is only as strong as the axis it does not report."
  The first half, "Three detectors, three different ways to fail.", becomes
  the heading sentence directly above the grid, where the grid proves it.
  Same words, same order of ideas, just split by depth: the walker gets the
  claim; the stopper gets the three failures and their proof in one look.

**2. Two of the three accent cells sit in the same column.**
The frame marks Text at Claim form and LAYA at Claim form (ranking read), and
Image at Transfer kind. That puts two accents in one column. The headline says
"three different ways to fail", and the picture would show two. A reader sees
the column match before reading any cell. This is the visual's whole job, so
it is the second most damaging issue.

Recommended fix: mark LAYA's **Evidence kind** cell. Your own prompt places
LAYA's failure "on evidence and ranking", and the record's reading of the
failure is about evidence: the recipe learns how fakes were made, which the
pair shows on MMFakeBench, and does not learn whether this caption belongs to
this image, which is what NewsCLIPpings and VERITE test. Tag: "Signal on 1 of
3 benchmarks". The three accents then fall in three different columns, and
the empty column (Decision form) is exactly where LAYA's proposal lives.

Honesty note you must carry when presenting: the "learns how fakes were made"
part is the record's reading, not a tested result. The tag itself ("signal on
1 of 3 benchmarks") is a fact: ranking AUC 0.84 on MMFakeBench against 0.47 to
0.54 elsewhere, and no gain over baseline on NewsCLIPpings or VERITE. If you
reject the move, keep Claim form, but then change the grid heading to
something like "Three detectors, three failures" and drop "different ways".

**3. The text numbers in the frame mix two models.** The frame prints 99.5%
at home (the ensemble) beside 46.6% on LIAR (the SVM, the worst of the
three). That pairs the best at home with the worst abroad. A sharp reader will
catch it, and on a poster about honest claims it would hurt. Use one model.
I use the ensemble throughout: WELFake 99.5%, FakeNewsNet 56.1%, LIAR 51.0%,
against majority lines of 54.6%, 57.5%, 55.9%. The story is the same and
cleaner: abroad, the ensemble is at or below the majority line on both sets.

**4. LAYA's 0.6020 printed alone breaks the poster's own rule.** The bottom
band says "print the row beside the number". If 0.6020 appears without its
decided fraction, the poster commits the error it warns about. Print 0.6020
only inside the LAYA panel, next to the abstention triple.

**5. The abstention triple was missing its middle number.** The frame says
"lost-correct counted" with no count. The standard is three numbers printed
together or not at all. The count is in the record: **2,059** of 9,999 items
were labelled correctly but held back as "uncertain" (6,129 correct when
uncertain items are scored by their label, 4,070 when they count as wrong).

**6. Body text under 24 pt.** The frame puts limits lines and QR labels at
18 to 20 pt. Your rule says never below 24. This spec sets everything at 24
pt or more, and cuts words where they would not fit.

**7. "Second overall" on MMFakeBench.** Say "below MMD-Agent (0.615)", not
"second overall", unless you have a table of every published result on the
same test split. "Second" is a ranking claim the record does not carry.

**8. Make the poster obey its own rule.** Under each big number, print its
ontology row as a small grey tag (24 pt): for example "text only · score, then
cut · transfer read · short claims". It costs one line per panel and turns the
whole board into a demonstration of the claim. A reviewer will notice.

## A2. Geometry, in percent of the board

W = board width, H = board height. At 48 x 36 in: 1% W = 0.48 in, 1% H = 0.36 in.
Outer margin 2.5% W and 3.3% H (both 1.2 in). Gutters 1.7% W and 2.2% H
(both 0.8 in). Corner radius on all panels and cells: 0.3 in.

| Zone | Left edge | Width | Top edge | Height | Holds |
|---|---|---|---|---|---|
| Z1 Title band | 2.5% W | 95% W | 3.3% H | 9.2% H | title, authors, one logo |
| Z2 Headline band | 2.5% W | 95% W | 13.9% H | 16.7% H | the claim, nothing else |
| Z4 Left bar | 2.5% W | 18% W | 32.8% H | 51.2% H | silent presenter |
| Z3 Centre | 22.2% W | 55.6% W | 32.8% H | 51.2% H | grid heading and grid |
| Z5 Right bar | 79.5% W | 18% W | 32.8% H | 51.2% H | three panels, one per track |
| Z6 Bottom band | 2.5% W | 95% W | 86.2% H | 10.5% H | rule, limits, QR codes |

Inside Z1: logo box at 92% W, 5.5% W wide, 7.8% H tall (one logo only).
Inside Z3, the grid: row-label column 9% W, then four axis columns of 11.65%
W each (5.6 in). Header row 6% H, three track rows 9.4% H each (3.4 in), one
faint literature row 5.6% H. Grid starts 8.6% H below the top of Z3.
Inside Z5: three equal panels, each (51.2% H minus two 2.2% gutters) / 3 =
15.6% H tall (5.6 in), 18% W wide (8.6 in).
Inside Z6: rule box 2.5% to 47.5% W; limits 50.5% to 81% W; two QR codes
at 83% and 90.5% W, each 5.2% W square (2.5 in, 6.4 cm), labels under them.

Option A only: Z2 grows to 19.4% H; take the 2.7% H from Z4, Z3, Z5 (body
becomes 48.5% H; shrink track rows to 8.7% H).

## A3. Type sizes at 48 x 36 in, and how they scale

One family throughout: Inter (free, wide range of weights, very even
spacing). Second choice: Source Sans 3. Line spacing 1.2 for headings, 1.35
for body. Never fake bold by stroking; use the real weight.

| Element | Size | Weight | Lands at |
|---|---|---|---|
| Headline (Option B, two lines) | 140 pt | SemiBold | 5 m and more |
| Headline (Option A, three lines) | 112 pt | SemiBold | 4 m |
| Formal title | 72 pt | Bold | 2.7 m |
| Authors | 40 pt | Regular | |
| Affiliation line | 32 pt | Regular | |
| Grid heading sentence | 54 pt | SemiBold | 2 m |
| Grid sub-line | 28 pt | Regular | |
| Column and row labels | 36 pt | Bold | |
| Column questions, row model names | 24 pt | Regular | |
| Grid cell text | 28 pt | Regular | 1 m |
| Accent tags | 28 pt | Bold, two lines max | 1 m |
| Bar headings (sentences) | 32 pt | SemiBold | |
| Bar body bullets | 26 pt | Regular | 1 m |
| Big numbers in right bar | 72 pt | SemiBold | 2.7 m |
| Number captions, row tags | 24 pt | Regular | |
| Rule sentence (bottom) | 44 pt | SemiBold | 1.7 m |
| Limits, QR labels | 24 pt | Regular | |

Fit check: an axis column is 5.6 in, about 360 pt of text after padding. At
28 pt that is about 22 characters per line. Every cell text in A5 is split to
fit. Accent tags break to two lines ("Confidence did / not travel").

**Scaling rule.** Multiply every size by s = the smaller of (new width / 48)
and (new height / 36). Examples: 42 x 36 gives s = 0.875; 40 x 30 gives
0.833; 36 x 24 gives 0.667. If any body size falls under 24 pt after scaling
(it does from about s = 0.92 for 26 pt body), keep it at 24 pt and cut words.
Never shrink type to save content. On a portrait board this layout does not
work as is; tell me and I will re-cut it.

## A4. Colour, with measured contrast

Five colours, one accent. Okabe-Ito hues only.

| Role | Hex | Used for | Contrast |
|---|---|---|---|
| Page | #FAFAF7 | board background (warm off-white) | |
| Ink | #1A1A1A | all main text | 16.6 to 1 on page |
| Secondary ink | #595959 | sub-lines, captions, row tags | 6.7 to 1 on page |
| Faint row | #767676 | literature row text | 4.54 to 1 on white |
| Panel | #EEF1F4 | left and right bar backgrounds | ink 15.4 to 1, secondary 6.2 to 1 |
| Primary | #005A8C (Okabe-Ito blue, darkened) | headline band; "home" marks in figures | white text 7.4 to 1 |
| Accent | #D55E00 (Okabe-Ito vermillion) | the three failure cells and the one failing mark per figure, nothing else | 3.7 to 1 as a border (passes the 3 to 1 rule for graphics; never used for text) |
| Accent tint | #F9E7D9 | fill of the three failure cells | ink 14.5 to 1 |
| Cell border | #8C8C8C, 1.5 pt | grid cell outlines | 3.2 to 1 on page |

Rules: the accent means "where the claim broke", on the grid and in every
figure, and nowhere else. Every accent mark also carries a ▲ and words, so
colour is never the only signal. No red and green anywhere. Print a
greyscale proof: the three failure cells must still stand out (they will,
because of the thick border and the ▲).

## A5. Exact text, zone by zone

Text in quotes is final copy. Square brackets are placeholders you fill.

**Z1 Title band**
- Title, 72 pt Bold, left: "Multimodal Misinformation Detection: What Does Each Kind of Evidence Tell Us?"
- Authors, 40 pt: "[Author line: confirm, see Part 0]"
- Affiliation, 32 pt, Secondary ink: "Seidenberg School of CSIS, Pace University · CS 668 Analytics Capstone, Team 3"
- Logo: Pace mark, top right, in the logo box. No other logos.

**Z2 Headline band** (fill #005A8C, white text, centred, nothing else)
- Option B, 140 pt, two lines:
  "A misinformation score is only as strong"
  "as the axis it does not report."
- Option A, 112 pt, three lines:
  "Three detectors, three different ways to fail:"
  "a misinformation score is only as strong as"
  "the axis it does not report."

**Z3 Centre**
- Heading, 54 pt SemiBold, centred (Option B): "Three detectors, three different ways to fail."
  (Option A: "Every system in this review is one row of this table.")
- Sub-line, 28 pt, Secondary: "Each row is one detector. Each column is one thing a claim can leave out. The marked cell is where the claim broke."
- Column labels (36 pt Bold) with questions (24 pt): "Evidence kind" / "What may it look at?"; "Decision form" / "How does it decide?"; "Claim form" / "What does the number claim?"; "Transfer kind" / "How far from home was it tested?"
- Grid cells, 28 pt (a slash marks a line break; ACCENT marks the failure cell):

| Row (36 pt) / model (24 pt) | Evidence kind | Decision form | Claim form | Transfer kind |
|---|---|---|---|---|
| "Text" / "SVM + DistilBERT" | "The article's / words" | "Score, then / cut at 0.5" | ACCENT: "Accuracy at home, / read abroad" + tag "▲ Confidence did / not travel" | "New source; / short claims (LIAR)" |
| "Image" / "CLIP + DINOv2 fusion" | "Pixels only" | "Score, then / threshold" | "Ranking (AUC)" | ACCENT: "Held-out generator; / outside source" + tag "▲ Best image size / reverses" |
| "Combined" / "LAYA" | ACCENT: "Image + caption, / plus retrieved text" + tag "▲ Signal on 1 of / 3 benchmarks" | "Typed questions; / may say 'uncertain'" | "Macro-F1; risk / on decided items" | "New source, / same task" |
| faint: "Typical reviewed system" / "e.g. SpotFake, EANN" | "Image + caption" | "Direct label" | "Accuracy at home" | "None tested" |

- Legend under the grid, 24 pt, Secondary: "▲ marks where each detector's claim broke. The empty column is where our proposal works: count the 'uncertain'."

**Z4 Left bar** (Panel fill)
- Heading, 32 pt SemiBold: "We reviewed the field, then tested three detectors against it."
- Bullets, 26 pt:
  - "Review: [N] studies, each extracted on a 37-field form." (Print N only if it is settled as studies, not files. The record shows 161 extraction files. If unsure, print "Review: studies extracted on a 37-field form.")
  - "Each system is placed on four axes: evidence, decision, claim, transfer."
  - "Text: SVM and DistilBERT trained on WELFake only, then tested on ISOT, FakeNewsNet, and LIAR."
  - "Image: trained on CIFAKE and six image generators, with one generator held out each time."
  - "Combined (LAYA): a small vision-language model answers typed questions, and may answer 'uncertain'. Tested on MMFakeBench, NewsCLIPpings, and VERITE."
  - "Our proposal: report abstention as three numbers printed together: decided fraction, correct answers held back, and error on what was decided."
- Optional closing line, 26 pt SemiBold, only if you have the field-24 tally: "In our review, [k] of [N] studies report what abstention did to their score." No tally, no line.

**Z5 Right bar**, three panels (Panel fill). Each: heading sentence 32 pt,
figure, big numbers 72 pt, caption 24 pt, row tag 24 pt Secondary.

Panel 1, Text.
- Heading: "Text: near perfect at home, at or below the majority line abroad."
- Figure: dot plot, three rows (WELFake, FakeNewsNet, LIAR). Dot = ensemble
  accuracy (99.5, 56.1, 51.0). Short vertical tick = majority line (54.6,
  57.5, 55.9). x axis 40% to 100%. Home dot in Primary blue, LIAR dot in
  Accent, FakeNewsNet dot in Secondary grey. Direct labels, no legend box.
- Big numbers: "99.5%" (caption "WELFake, its own test set, n = 9,552") and
  "51.0%" (caption "LIAR short claims; majority line 55.9%").
- One line, 24 pt: "Calibration error: 0.005 to 0.018 at home, 0.23 to 0.43 abroad."
- Row tag: "text only · score, then cut · transfer read · new source and new task shape"

Panel 2, Image.
- Heading: "Image: the best image size inside the benchmark is the worst outside it."
- Figure: slope chart, two points per line, x = 32 px and 224 px.
  Line 1, Primary blue: "held-out generators" 0.693 to 0.886.
  Line 2, Accent: "CIFAKE test" 0.818 to 0.427.
  Dashed grey line at 0.5 labelled "chance". y axis 0.4 to 0.9.
  Two points only, because the record I checked has the external CIFAKE
  values at 32 and 224 px only. If Ananya's table has 64 and 128 px for
  CIFAKE test, use all four sizes on both lines; do not draw in-between
  values that are not in her table.
- Big numbers: "0.886" (caption "held-out generators, 224 px") and "0.427"
  (caption "CIFAKE test, same model, same size").
- Row tag: "image only · score, then threshold · ranking (AUC) · held-out generator vs outside source"

Panel 3, Combined (LAYA).
- Heading: "LAYA: counting 'uncertain' changes the story."
- Three big numbers side by side, 72 pt, each with a 24 pt caption:
  "63.7%" / "decided (6,373 of 9,999)"
  "2,059" / "correct answers held back as 'uncertain'"
  "0.361" / "error on decided items [0.350, 0.373]"
- Line, 24 pt: "Forced to choose: macro-F1 0.6020 (baseline 0.2037). With 'uncertain' counted as wrong: accuracy 0.4070."
- Line, 24 pt: "Ranking AUC: 0.84 on MMFakeBench; 0.47 to 0.54 on NewsCLIPpings and VERITE."
- Line, 24 pt, Secondary: "The 0.361 is arithmetic, not a passed test: no target was registered."
- Row tag: "image + caption (+ retrieved text) · typed questions + 'uncertain' · risk on decided items · new source, same task"

This panel has more numbers than the other two. That is deliberate: it is
the novel part, and the triple is one unit. If it feels crowded in the
3-second test, cut the ranking line first (the grid tag already carries it).

**Z6 Bottom band**
- Rule box (thin #8C8C8C outline), 44 pt SemiBold, two lines:
  "Print the row beside the number:"
  "evidence kind, decision form, claim form, transfer kind."
- Limits, 24 pt, heading "Limits" in Bold:
  - "MMD-Agent scores 0.615 on MMFakeBench, above our 0.6020."
  - "MMFakeBench test set scored once (n = 9,999), now closed."
  - "Image track: two outside sources only."
  - "Review: the second human check of extracted fields is not yet done."
  - "Ranking fix: registered, not yet run."
- QR codes, 2.5 in square, error correction level Q, black on white, a quiet
  zone of 4 modules. Labels, 24 pt: "Live demo" and "Paper and code". Point
  the code QR to one landing page (a README with the paper PDF link), not the
  repository root. The repository is public, so the link will work.

## A6. Figure rules

- Rebuild every figure at print size. Axis labels 24 pt, tick labels 24 pt
  (your floor), lines 4 pt, dots 0.4 in.
- Direct labels on lines and dots. No legend boxes.
- No gridlines except the one chance line. No titles inside the plot area
  (the panel heading is the title).
- Same colour, same meaning on every panel: blue = home read, vermillion =
  the failing read, grey = everything else.

## A7. How I will judge your drafts (send them in this order)

First three seconds, before reading any word:
1. Is there one obvious first place to look (the blue band), and one second
   (the grid)? If the eye bounces between two equal things, fix sizes.
2. Can you count the chunks at a glance? Target: title, band, left bar,
   grid, right bar, bottom band. Six. More than eight is too many.
3. Do all edges line up on the grid in A2? Anything "almost aligned" reads
   as a mistake. Snap it.
4. Is there clear empty space around every chunk (at least one gutter, 0.8 in)?
5. Is the accent used only three times on the grid plus one mark per figure?

Then the words:
6. Read only the band. Do you have the claim? (Option B: yes.)
7. Read only the band and the grid. Do you have three different failures?
8. Is every big number next to its row tag?
9. Does any forbidden claim appear (list in B5)? Search the PDF for "0.7389",
   "0.9302", "0.4725", "transfer", "improves", "passed", "second".

Print checks: print one tile at 100% (a letter page cut from the real PDF)
and read it at 1 m. Scan both QR codes from that test print at 0.6 m.
Export PDF with fonts embedded, images at 300 dpi at final size.

---

# PART B. RESEARCH REVIEW

## B1. Verdict

This is a strong student research programme whose main result is not a model
score. It is a way of catching inflated claims, demonstrated by catching its
own. Three tracks, built by different people, hit the same wall
(home numbers do not predict away numbers), and the four-axis frame shows that
each one hit it on a different side. LAYA's own best intermediate result was
overturned by the instrument LAYA built. That is rare and it is the right
thing to lead with. The weak points are real: one benchmark carries all of
LAYA's signal, several key experiments are unrun, a selection number failed
re-execution, and the review's second human check is owed. None of them
touches the central claim, which is about reporting, as long as the paper
does not reach past what was run.

## B2. Proven, suggested, untested

**What the record proves**
- LAYA on MMFakeBench test: macro-F1 0.6020 against a 0.2037 baseline, delta
  +0.3983 with paired resampling interval [0.3853, 0.4108], test scored once.
- The abstention restatement of that read: decided 6,373 of 9,999 (0.6374),
  2,059 correct answers held back, accuracy 0.4070 with uncertain counted as
  wrong, error on decided items 0.3614 [0.3498, 0.3734]. Recomputed from the
  stored files.
- The +0.2467 evidence headline is flat once abstained items are counted
  (0.5133 against 0.5167).
- Ranking: clean held-out AUC 0.8387 [0.8044, 0.8731] on MMFakeBench; near
  chance on the other two, with one VERITE class significantly below 0.5.
- Adaptation did not beat baseline on NewsCLIPpings (0.5104 vs 0.5141) or
  VERITE (0.3506 vs 0.3467).
- E1 re-judge: macro-F1 0.5013, which fails both recorded numbers (0.7389 and
  0.6261) while accuracy 0.6381 matches the ledger exactly. D0: AUC 0.5857
  against 0.5160 baseline, below the registered 0.70 line. (Both are
  pod-reported until the Session 1 capture is pulled; see B6.)
- Text: near ceiling at home, at or below majority abroad; calibration error
  grows by more than ten times outside; agreement predicts correctness on
  articles but not on LIAR short claims.
- Image: a ResNet18 at 0.993 AUC at home sits at or below chance on unseen
  generators; the fusion beats a same-size ResNet18 by 0.16 to 0.19 AUC at
  every size; the best size inside the benchmark family (224 px) is below
  chance on CIFAKE test (0.427), where 32 px does best (0.818).

**What the record suggests (readings, not tested)**
- That LAYA learned how fakes were made rather than whether a caption fits
  its image. Consistent with where the signal lives; no direct test yet.
- That text calibration failure and image resolution reversal are the same
  phenomenon (a home-fitted operating point) seen on different axes. This is
  the paper's synthesis claim. It is an argument from three cases.
- That the field rarely reports abstention. Backed by extraction field 24,
  but the extraction has had one human pass, not two.

**What is untested**
- The ranking fix (E4 arms R1, C1, R2) and the frozen-feature probe (E3).
- Seed variance for LAYA (registered Route B, after December 11) and for the
  text track (reported from the final run only).
- Any registered risk target (none exists, so 0.3614 cannot pass or fail).
- Whether the abstention instrument detects inflation it was not built on
  (the M7 constructed controls are the start of this).

## B3. Strengths, at full size

1. **The programme overturned its own best result, with its own tool, and
   kept the record.** The +0.2467 evidence gain looked like the headline.
   Counted honestly, it is flat. Most published work would have shipped the
   gain. This is the single best thing in the programme, and the paper should
   say so plainly.
2. **A real reporting standard, demonstrated on real data.** Decided
   fraction, correct answers held back, and error on decided items, printed
   together with a paired interval. On LAYA's own headline it turns 0.6020
   into a fuller picture: 36% of items undecided and 2,059 correct answers
   held back. Lane 2's corpus check backs the gap: abstention handling is
   unreported in system after system.
3. **Test discipline most student work does not have.** One test read, then
   closed. A leakage ceiling measured and banned (a metadata-only rule scores
   0.9150 on the tune split). A contaminated VERITE read (0.4725) retired for
   the clean 0.330. The 0.9302 AUC retired for a clean 0.8387. Every
   correction kept beside the original.
4. **Three independent detectors converge on one lesson.** Text, image, and
   combined tracks were built by different people with different data. All
   three show home numbers failing to predict away numbers, and each fails
   on a different axis. Convergence from independent builds is stronger
   evidence than any one track.
5. **Two findings worth stating on their own.** The text track's agreement
   signal works on articles and fails on short claims (a clean exception
   with a mechanism to explore). The image track's resolution trade-off (no
   single size is good on both kinds of outside data) is a specific,
   checkable, and useful result for anyone building image detectors.
6. **A vocabulary fix.** Lane 1 found that "confidence", "transfer", and
   "evidence" each meant three different things across the tracks. The four
   axes resolve that. This is the kind of contribution review papers exist
   to make.

## B4. Weaknesses, plainly, and what each makes possible

1. **LAYA's signal lives on one benchmark.** Plainly: on two of three
   benchmarks, adaptation did not help and ranking is near chance. What it
   makes possible: a clean, falsifiable question for the next session (E3:
   is the signal in the frozen features at all?), and the best worked
   example in the paper of why a single-benchmark score needs its transfer
   axis printed.
2. **The winner's selection story has a hole.** The tune macro-F1 that chose
   the winner (0.7389) does not reproduce (0.5013 on re-judge). The test
   result stands, because the test was scored once and independently, but
   the "why this configuration" story does not. What it makes possible: an
   honest case study of a selection number failing re-execution, printed
   beside the test number, which is itself an argument for the standard.
3. **Key experiments are unrun.** E3 and E4 never ran (the membership file
   never reached the pod). What it makes possible: the paper can report
   them as registered and frozen before running, which is a stronger
   position than running them in a hurry this week.
4. **The review's second human check is owed.** Plainly: the protocol
   requires two readers, and only one has read. Until then the review cannot
   say "extracted twice, independently". What it makes possible: the
   narrowed check (8 census systems, fields 16 to 25 and 33 to 36, one
   teammate session) gives a declared, checked subset, which is honest and
   cheap.
5. **Single seeds.** LAYA's seed variance is unrun; the text track reports
   its seed swing from the final run only. What it makes possible: Route B
   (validation only) after December 11 settles it without touching the
   closed test set.
6. **Novelty of the text track is low (rated 4).** Standard models, standard
   data. In the review frame this stops mattering: the track is a case
   study, and its contribution is the calibration and LIAR findings, not
   the models.
7. **Image track has two outside sources only.** The reversal is real on
   those two; whether it holds on a third is open.

## B5. Overclaim watch

Never on the poster or in the paper: evidence improves accuracy; the recipe
transfers; 0.7389 as a result; 0.9302 as a held-out AUC; VERITE 0.4725; any
registered risk target passed; any ranking-fix result; LAYA leads
MMFakeBench.

Risky phrasings I found or expect, with the fix:
- "99.5% at home, 46.6% on LIAR" mixes models. Use 99.5% and 51.0% (both
  ensemble).
- "Second overall on MMFakeBench." Use "below MMD-Agent (0.615)".
- "LAYA's ranking signal is strong" without "on MMFakeBench". Always name the
  benchmark beside 0.84.
- "The field does not report abstention." Say "the studies we reviewed"
  and, until the second check, "in a single-reader extraction".
- "Delivered risk 0.3614 meets the target." There is no registered target.
  Say "error on decided items was 0.3614".
- "The image model generalises at 224 px." Only inside the benchmark family.
- E1 and D0 values printed as records. Until the Session 1 capture lands in
  durable storage with per-item files, cite them as pod-reported receipts.

## B6. What to do next, ranked by damage if left undone

| Rank | Item | Damage if left undone | Cheapest fix | When |
|---|---|---|---|---|
| 1 | Confirm the author line | Wrong or missing name on a printed poster; cannot be fixed | One message to the team | Today, before print |
| 2 | Confirm board size | Poster does not fit, or type too small | Send the drafted email; if no reply, print 48 x 36 | Today |
| 3 | Fix the grid accents and the text model mix (A1 items 2 and 3) | The centre visual contradicts the headline; a reader catches cherry-picked numbers | Edits in this spec | Today |
| 4 | Pull the Session 1 outputs off the pod volume | E1, D0, and the W1 checkpoint stay unverifiable receipts; one volume loss erases them | JupyterLab download at the next session, hash read-back | Next session |
| 5 | The narrowed second human check (F10) | The review's method claim is false as written; one referee question collapses it | One teammate session, 8 systems, $0 | Before December 11 |
| 6 | Print E1 beside the winner selection in the paper | A referee finds 0.7389 in the record and reads it as hidden | One paragraph and one table row | Before December 11 |
| 7 | AI-use disclosure wording | Paper cannot be submitted with a placeholder | Your wording, one paragraph | Before December 11 |
| 8 | E3, then E4 | LAYA completeness stays at 5; ranking question stays open | Rebuild the membership file on the pod, check sha256, run E3 then E4 | After the paper, unless a session is free |
| 9 | Seed variance, Route B | Single-seed results stay single-seed | Validation-only runs | After December 11 |

## B7. The one-paragraph version for a judge at the poster

"We built three detectors: one for text, one for images, and one that reads
both. Each looked great on its own data and broke somewhere else, and each
broke in a different place. So we built a four-part label for any detection
claim: what it looked at, how it decided, what the number claims, and how
far from home it was tested. Our combined model can say 'uncertain', and
when we counted those answers honestly, our own best-looking result went
flat. We propose that every detector print that label beside its number."
