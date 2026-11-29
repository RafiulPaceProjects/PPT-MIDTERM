# FIX B: the compression index (avenue 8215ac59) and the fitting-cost ledger (avenue 8e04b4b8)

Deep dream 5 follow-up, 2026-11-29. Stored outputs only, no new
judging, $0. Every count below is recomputed from the stored
prediction files by compression_fitting.py in this folder, and the
recompute first reproduces the census's stored uncertain counts
exactly on all four checkpoints (Stage A 44, 56, 56, 80; Stage B
155, 6, 6, 0; Arm W 16, 63; scale probe 274; n = 300 items each).
Numbers that cannot be recomputed from stored outputs are taken
from the file named beside them. Every cell prints its n.

## Task 1. The compression index

### The definition, fixed before computing

Dream 5 (avenue Y2) named three components: the share of items
under the gate knob, the share of abstentions in the
both-near-line class, and the screen form's call range. The index
fixes one property out of those components:

Read the checkpoint's P0 arm over the 300 probe items, at the
checkpoint's registered thresholds (Stage A plain 0.5; Stage B
fitted pair-only 0.5456; Arm W fitted pair-only 0.5849; scale
probe plain 0.5). An item is compressed when both hold, using
the census's own constants:

- choice near its line: the choice form's top probability is
  under 0.60. For a two-label form this is the same condition
  as a top-2 margin under 0.20, the EvidenceGate knob, so the
  gate component and the census component are one condition
  read two ways.
- screen near its line: the screen's fake probability sits
  within 0.10 of the arm's screen threshold.

The index is the share of the 300 items that are compressed.
The dream's other two components are printed beside it as
checks: C1, the share of P0 items under the gate knob alone;
C2, the share of the checkpoint's abstentions (all arms pooled)
falling in the both-near-line census class; C3, the screen's
call range on P0 (how many of the 300 items it calls fake).

### The reads (n = 300 items per checkpoint)

| Checkpoint | Index (compressed, n of 300) | C1 under knob (n) | C2 both-near-line share of abstentions (n) | C3 screen calls fake on P0 (n of 300) |
|---|---|---|---|---|
| Stage A | 1.000 (300) | 1.000 (300) | 1.000 (236 of 236) | 300, one call only |
| Stage B (fitted thresholds) | 1.000 (300) | 1.000 (300) | 1.000 (167 of 167) | 0, one call only |
| Scale probe | 1.000 (300) | 1.000 (300) | 1.000 (274 of 274) | 24, both calls |
| Arm W (fitted thresholds) | 0.043 (13) | 0.080 (24) | 0.089 (7 of 79) | 273, both calls |

### Whether the ordering holds

The dream's registered demand: the index must order the four
checkpoints as their known degeneracy outcomes fell. The
outcomes were binary. The firing read came back degenerate on
Stage A and Stage B (fire rate 1.0, from STRATIFIED_READS.md),
the reason census came back degenerate on Stage A, Stage B,
and the scale probe (all abstentions in one class, from
CENSUS_INDEPENDENCE.md), and Arm W's reads did not degenerate
(its census fills all four classes).

**The ordering holds.** All three degenerate checkpoints score
1.000 and Arm W scores 0.043, so the index separates the
degenerate set from the one checkpoint whose stratified reads
carried signal, by nearly the full scale. Neither of the
dream's kill conditions fires: the ordering does not fail, and
Arm W does not score anywhere near Stage B (0.043 against
1.000). The two check components agree with the headline on
their own: C1 gives the same split (1.000, 1.000, 1.000 against
0.080) and C2 gives it again (1.000, 1.000, 1.000 against
0.089).

One limit, stated plainly: the index saturates. On these stored
outputs it does not rank Stage A, Stage B, and the scale probe
among themselves, because all three sit at the ceiling on every
component. What the study has is a screen, not a ranking: a
checkpoint that scores at or near 1.000 gets its margin-based
stratifications registered as descriptive in advance, and a
checkpoint that scores low, as Arm W does, can carry them. That
is the use dream 5 registered for it, and the screen is enough
for that use. The screen-call component adds one nuance: the
scale probe's screen takes both calls (24 of 300 fake) and its
index is still 1.000, so a varying screen call alone does not
rescue a checkpoint whose probabilities all sit near their
lines.

## Task 2. The fitting-cost ledger

One row per fitted artifact, plain beside fitted on the number
the fit governs. The cost of fitting is the fitted read minus
the plain read on that number, stated in the number's own
units. Fitted and plain probe reads for the two threshold fits
are recomputed here and match L0_RESTATEMENT.md exactly;
calibration rows are taken from LAYA_FINAL_RECORD.md section
2.3, as named.

### Row 1. Arm W thresholds (pair-only 0.5849, evidence 0.2981)

Fitted by the Amendment 6B.2 algorithm on the wiki calibration
slice, 100 items per form (wiki_calib_fit.json; fit source
preds_calib_wiki.jsonl, per wiki_results.json). Governed
numbers: the Arm W legs and headline on the 300-item probe.

| Read (n = 300) | Plain at 0.5 | Fitted | Cost of fitting |
|---|---|---|---|
| P1A leg 1 gap (points) | 4.33 | 15.67 | 11.33 points worse |
| P1A leg 2 lost-correct (n, percent) | 13, 4.33 percent | 34, 11.33 percent | 21 more correct labels lost |
| P1A headline accuracy | 0.5133 | 0.4433 | 0.0700 worse |
| P0 leg 2 lost-correct (n, percent) | 11, 3.67 percent | 9, 3.00 percent | 2 fewer lost, the one favourable cell in this block |

The fit moved the evidence arm's every governed number against
it, and slightly helped the pair-only arm's leg 2. No silencing:
the Arm W screen takes both calls at the fitted thresholds
(P0 273 of 300 fake, P1A 208 of 300).

### Row 2. CAL-1: the winner's choice temperature (Amendment 6)

Fitted value T = 8.4214, fitted on the calibration split only
(105 items, 210 records), a split drawn from the training
distribution. The score and noul temperatures stayed 1.0.
Governed number: expected calibration error. All figures from
LAYA_FINAL_RECORD.md section 2.3.

| Read | Plain at T = 1.0 | Fitted at T = 8.4214 | Cost of fitting |
|---|---|---|---|
| Calibration-split ECE (n = 105 items) | 0.2664 | 0.0865 | 0.1799 better, on the fit's own distribution |
| Tune ECE | 0.1941 | 0.0778 | 0.1163 better; tune accuracy unchanged at 0.7857 |
| Held-out validation ECE (never used for fitting) | 0.1056 | 0.3955 | 0.2899 worse, about 3.7 times the plain error |

The repair is also in the record: a split-half fit on the same
held-out predictions (T = 1.65 fitted on one 500-row half)
improves the other half's ECE from 0.0994 to 0.021, and a
full-validation fit gives T = 1.6. A same-distribution fit
transfers; the training-distribution fit did not. Both packs
ship at T = 1.0.

### Row 3. The NewsCLIPpings pack choice temperature

Fitted value T = 3.857, fitted on that pack's own calibration
split. Governed number: held-out ECE. From LAYA_FINAL_RECORD.md
section 2.3.

| Read | Plain at T = 1.0 | Fitted at T = 3.857 | Cost of fitting |
|---|---|---|---|
| Held-out ECE | 0.0120 | 0.0127 | 0.0007 worse, near zero |

This pack also ships at T = 1.0.

### Row 4. Stage B thresholds THR_B (pair-only 0.5456, evidence 0.52)

Fitted by the Amendment 6B.2 algorithm on the Stage B carve's
reserved calibration slice, 100 items per form from the
official train split (stageb_calib_fit.json; calib_stageb.py),
thresholds picked by balanced accuracy on that slice (0.63
pair-only, 0.58 evidence). Governed numbers: the Stage B legs
and headline on the 300-item probe. The plain column is the
recompute dream 5 called for, run here from the stored Stage B
predictions at thresholds 0.5 and 0.5.

| Read (n = 300) | Plain at 0.5 | Fitted THR_B | Cost of fitting |
|---|---|---|---|
| P1A headline accuracy | 0.1067 | 0.5000 | 0.3933 better |
| P1A leg 2 lost-correct (n) | 122 | 4 | 118 fewer lost |
| P1A leg 1 gap (points) | 39.33 | 49.67 | 10.33 points worse |
| P1A uncertain (n) | 253 | 6 | the fit nearly ends abstention on this arm |
| P0 headline accuracy | 0.2933 | 0.2533 | 0.0400 worse |
| P0 leg 2 lost-correct (n) | 67 | 79 | 12 more correct labels lost |
| Screen calls fake, all four arms (n of 300 each) | 44, 259, 259, 250 | 0, 0, 0, 0 | the screen form is silenced on every arm |

This row runs against the direction of rows 1 and 2, and the
ledger says so plainly. On the probe reads the THR_B fit is
worth a great deal to the evidence arms: it is the only reason
the Stage B evidence read exists at headline 0.5000 instead of
0.1067. Its price is paid elsewhere. The fitted thresholds
delete the screen form from the panel: at THR_B the screen
never calls fake on any arm, so the two-form panel the study
reports is, at those thresholds, one form plus a constant,
which is the silencing the independence read recorded (phi not
defined on any Stage B arm, CENSUS_INDEPENDENCE.md). The fit
also costs the pair-only arm on both its numbers. A fit that
buys the headline by silencing a panel member has not made
the panel better; it has changed what the panel is.

### The ledger's verdict

Dream 5 stated the kill condition in advance: any fitted
artifact whose delta on its governed number is zero or
favourable closes the claim that fitting is never neutral
here. Row 4 fires it. THR_B's delta on the Stage B evidence
headline is favourable by 0.3933, so the strong claim closes
and the ledger stands as a table, as the dream provided.

What the table supports, stated at the strength the four rows
carry: no fit in this study was free. Every fitted artifact
moved at least one governed number by a wide margin, in one
direction or the other, and two of the four moved their main
number against the fitted arm on data the fit had not seen.
The worst single cost in the ledger is CAL-1's held-out ECE:
0.1056 plain against 0.3955 fitted, a cost of 0.2899, about
3.7 times the plain error, on the one read in the ledger
taken on data that played no part in fitting or selection.
The second worst is Arm W's leg 2: 21 extra correct labels
lost (13 plain against 34 fitted, n = 300). And the ledger's
one favourable fit, THR_B, paid for its gain by silencing
the screen form on all four arms, a cost that appears in no
accuracy column. Fitting here is a trade every time, and the
ledger is the table that prices it.

A note on scope: the two fit files also hold fitted
temperatures (Stage B 0.0328 and 0.03; Arm W 5.02 and 5.02)
that the probe accounting does not apply to the stored reads;
the thresholds are the artifact that governs those reads, so
the temperatures are named here and not rowed.

## Files

- compression_fitting.py: the computation (sanity checks, the
  index, the Stage B plain-threshold recompute, screen calls).
- results.json: every count behind both tables.
