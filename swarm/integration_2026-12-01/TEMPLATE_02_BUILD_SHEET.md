# Build sheet: team poster on Pace Template 02
# Written 2026-12-01 for Rafiul Haider. He builds the poster; this sheet is
# the frame applied to the one template file he chose. No poster was built.

## The size question, settled by measurement

Template 02's slide size, read from the file itself (ppt/presentation.xml,
sldSz): cx 43891200 EMU by cy 32918400 EMU, which is exactly 48.0 by 36.0
inches, landscape. That is the same 48 by 36 the SARD posters were already
built at. The template he was given for SARD-sized boards agrees with the
assumption, so build at 48 by 36. The organiser confirmation email to Prof.
Cha is still unsent; this does not change the build, it only means the
print shop should be asked to confirm before the final print run.

## What Template 02 gives you, and what to change

The file is Poster_Template_02_-_size_36x48_4_oyzf.pptx. White ground, one
blue family, thin outline boxes, the calmest of the five templates. Keep
the title band, the Pace logos, the blue heading colour, and the thin
borders. Change only the structure:

- The four equal columns become three zones: a narrow left bar (about 15
  percent of the width), a wide centre (about 55 percent), and a narrow
  right bar (about 15 percent), with the remaining width as breathing
  room. In PowerPoint: select the two middle column boxes, merge them
  into one wide box for the centre. The left and right column boxes
  stay where they are and become the two side bars.
- Delete the DATASET PREPARATION / EDA heading. Its content folds into
  one line in the left bar. Delete ACKNOWLEDGEMENTS or shrink it to one
  small line at the very bottom right; it is not part of the argument.
- The METHODOLOGY and RESULTS AND ANALYSIS headings do not sit in the
  centre. They become the two small headings inside the right bar, one
  per figure panel.

## Zone by zone, with the exact text

Title band (the template's own title area, top 15 percent). Title, 72 to
90 points: "Multimodal Misinformation Detection: What Does Each Kind of
Evidence Tell Us?" Authors, 36 to 48 points: "Ananya Ganni, Harika
Etikela, Rafiul Haider, Harshitha Bathula". Affiliation line under it:
"Seidenberg School of Computer Science and Information Systems, Pace
University". The template already carries the Pace logos on both sides;
do not add more logos.

Headline band (next 20 percent, directly under the title). One sentence,
centred, 130 points or above, in Pace blue, nothing else in the band:
"Three detectors, three different ways to fail: a misinformation score
is only as strong as the axis it does not report."

Centre (middle 35 percent, the merged middle columns). Heading above the
grid, as a complete sentence, 42 to 54 points: "Every system in this
review is one row of this table." The grid itself: three rows (Text,
Image, Combined / LAYA), four columns (Evidence kind, Decision form,
Claim form, Transfer kind). Cell text in two to four words each:

- Text: words of the item / score, then threshold / accuracy at home,
  reads abroad / new source, new task shape. Mark the Claim form cell:
  "confidence did not travel".
- Image: pixels of the item / score, then threshold / ranking read /
  new source, outside the family. Mark the Transfer kind cell: "best
  setting reverses".
- Combined / LAYA: item plus retrieved material / typed questions and
  arbitration / transfer reads plus risk at coverage / new source
  across three benchmarks. Mark the Claim form cell: "ranking absent or
  inverted".

Mark each failure cell with the single accent colour and a short tag in
words, so colour is never the only channel. Keep the grid lines light
and the cells roomy; three rows a viewer can count in one look.

Left bar (the template's first column, running the height of the
centre). Heading: "The review, in brief". Bullets only, 24 to 28 points:
the review corpus and the 37-field extraction protocol in two bullets;
one bullet per track stating its setup in a single line (trained on
WELFake only; trained on CIFAKE, tested across generators; typed
questions on three benchmarks). If the extraction count is not settled
on the day of printing, print the protocol and drop the count. An
unsettled number never goes on a board.

Right bar (the template's fourth column). Three small panels, one per
track, each holding its one figure, axis labels 20 points or above:

- Text: home-versus-outside bars. 99.5% at home on WELFake, below the
  majority baseline on LIAR (46.6% against 55.9%).
- Image: AUC by resolution, showing the reversal. 0.886 held-out at
  224 px inside the family, 0.427 on the CIFAKE test at the same size.
- Combined / LAYA: the abstention triple as three big numbers, printed
  together or not at all. Decided 0.6374, delivered risk 0.3614, and
  the 0.6020 macro-F1 beside them.

Bottom band (bottom 15 percent, across the full width). Three things,
left to right. First, the closing sentence, 36 to 44 points: "Print the
row beside the number: evidence kind, decision form, claim form,
transfer kind." Second, limits in 18 to 20 point type, one line each:
the MMFakeBench test set is closed and was scored once; MMD-Agent's
0.615 stands above LAYA's 0.6020; the literature dual human check is
still owed; two external image sources only. Third, two QR codes, paper
and demo, each at least 5 cm square, each with a one-line label saying
where it goes.

## Brain-pleasant checks, in the order to run them

1. Three-second test: cover the words and look at the board. One focal
   point (the headline), one obvious path (headline, grid, bars, bottom
   line), nothing competing.
2. Alignment: every box edge sits on the same grid lines as the box
   above or beside it. Nothing almost-aligned.
3. Colour: one blue family plus the single accent, used only for the
   three marked failure cells. The pink and orange gradient of Template
   03 is the example of what not to do.
4. Empty space: if a column looks full, remove a bullet, do not shrink
   the type. Body text never below 24 points.
5. Numbers: about three per track, each tied to a marked cell. Anything
   else stays in the paper.

## Print checklist for December 2

- Build at 48 by 36 inches in this file. Export PDF, open it at full
  size, and read the headline, the grid tags, and the bottom band from
  three metres away on screen at 100 percent.
- Ask the print shop to confirm the board size before the final run;
  the Prof. Cha confirmation email is still unsent.
- The SARD posters already built (text and visual, 48 by 36) carry the
  E1 and D0 slots and the fallback wording for E3, E4, and E-F. This
  team poster is a separate board for the capstone; do not merge the
  two.
