# Visual poster concept, 2026-11-29

The visual companion to the text poster (poster_2026-11-29.pdf, kept
untouched as the record version). Print deadline December 2, 2026.
48 x 36 in, one page.

## The argument

The text poster argues in paragraphs. This one argues in pictures:
a headline number is three numbers, and the stages between a model's
choice and its headline are where correct answers are lost. Every
panel is a figure. Text is cut to the title, one-line captions, the
hypothesis verdict blocks, the pending slots, and one closing
sentence. If a visitor reads nothing else, the centre figure and the
closing sentence carry the study.

## Centre visual

The information ledger as a flow. Three hundred probe items enter
from the left as one wide band of correct choices. Stage by stage
the band narrows: at the verdict stage of the scale probe chain, 136
of 150 correct choices leave the band as abstentions and 14 walk
out decided. Below it, the same flow drawn thin for the Stage A
chain, where the verdict stage loses 25 of 300, the smallest loss in
the ledger and the one the audit was built around. A side branch
shows the fitting stage as a shaded overlay: read as applied, Stage
B P1A appeared to lose 4 labels; read as specified, it loses 58, so
54 lost labels were hidden by the mismatch. Source:
exp_c_information_ledger_out.json (deep-idea experiment E-C).

## Figure list

1. CENTRE, the ledger flow (above). Caption: where the correct
   answers went, stage by stage.
2. The margin contrast. Two histograms of the top-two choice
   margin, side by side on the same axis: the MMFakeBench winner on
   validation, mass piled at high margins, macro AUC 0.9302 beneath
   it; the NewsCLIPpings probe checkpoints (Stage A, Stage B, scale
   probe), every margin under 0.013, AUC 0.5160 to 0.5164 beneath.
   One picture of ranking present against ranking absent. Sources:
   the stored prediction files in PATH_MANIFEST.md.
3. Risk and coverage. Two curves, Stage A and Stage B on the probe:
   selective risk as the least confident items are withheld, ranked
   by choice margin, computed from the stored probe rows. The
   curves stay high because the margins carry almost no signal,
   which is the same fact as figure 2 read from the other side.
4. The control ladder. Bars of correct labels lost when each
   control abstains on the probe: the oracle loses 0 in both
   stages; random abstention loses about 75 on average (spread
   shown); the margin policy loses 72 on Stage A and 79 on Stage
   B, inside the random spread. The audit separates a perfect
   policy from chance, and cannot separate a sensible policy from
   chance on these checkpoints. Source: constructed_controls_out.json.
5. Three datasets, three verdicts. One bar pair per dataset,
   baseline against the study's read, each in its own headline
   metric: MMFakeBench test macro-F1 0.2037 to 0.6020;
   NewsCLIPpings validation accuracy 0.5141 to 0.5104; VERITE
   held-out accuracy 0.285 to 0.330. Recomputed from the stored
   prediction files where they exist; the values JSON records each
   source.
6. The hypothesis ledger as a verdict grid. One row per
   hypothesis, a coloured block and one line: H1 MET, H2 NOT MET,
   H3 NOT MET, H4 MET, H5 MET with its qualification, H-H NOT
   SUPPORTED, the sufficiency race INCOMPLETE, the final
   hypothesis UNDER TEST.
7. The pending panel. Five marked slots for Session 1, carried
   over from the text poster unchanged: E-F, E1, D0, E3, E4.
   Slots, never numbers, until the session capture lands.

No candidate figure was dropped: all six computable candidates
(a) to (f) in the charge recompute from stored files on this VM.
The verdict grid (f) is drawn from the verdicts recorded in
LAYA_FINAL_RECORD.md, the one figure whose source is the record
itself rather than a prediction file, and its caption says so.

## Reading path, from six feet

Title band first: the study name and the one-line claim. Then the
eye lands on the centre flow, the widest object on the page, in the
top third. Left column: the margin contrast and the risk-coverage
curves, the diagnosis. Right column: the control ladder and the
three-dataset strip, the audit and the results. Bottom band: the
verdict grid on the left, the pending slots on the right, and the
closing sentence across the footer in the largest type after the
title.

## Colour system

The study's own: navy #173059 for structure and titles, mid blue
#1F5AA6 for the decided and surviving flows, orange #D67600 for
losses, abstentions, alerts, and the pending slots, light blue-grey
#EEF2F8 panel grounds, ink #12161E. Orange never carries body text;
it marks what was lost. Verdict blocks: blue for MET, orange for
NOT MET and NOT SUPPORTED, grey for INCOMPLETE and UNDER TEST.

## Text that survives

The title. One-line captions under each figure, each naming its
source file. The verdict grid's one line per hypothesis. The five
slot labels. The closing sentence, verbatim: "Performance is
claimed only where it survived." Nothing else.
