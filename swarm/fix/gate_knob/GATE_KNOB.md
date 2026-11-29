# EvidenceGate knob sensitivity sweep (FIX C, avenue 055be768, dream 5 survivor Y4)

Desk work, 2026-11-29. Stored outputs only, no GPU, $0. This is a
sensitivity price on the EvidenceGate margin knob, the gate's one
named choice. The registered read at the 0.20 knob stands untouched;
nothing here re-registers the knob, the thresholds, or any stored
read. Stage B reads use the fitted thresholds THR_B (pair_only
0.5456, evidence 0.52, from stageb_calib_fit.json, a fitted
artifact) and are labelled fitted wherever they appear. Stage A
reads use thresholds 0.5 / 0.5.

## Method and verification

The gated mode was rebuilt item by item with the same code path as
the stratified reads (gate rebuild copied from score_stageb.py,
verdicts through v2_probe/audit_scorer.py): an item fires when its
P0 top-2 margin is under the knob or its P0 choice and noul forms
disagree; fired items route to the evidence arm; the S2.3 flip
policy can block a routed flip back to uncertain. Delivered
selective risk is the share of wrong labels among the items the
mode finally decides.

Before any sweep value was read, the rebuild was run at the
registered 0.20 knob and checked against the stored
evidencegate_modes in stageb_results.json and stagea_results.json.
Fire rate, triggered accuracy, gated accuracy, flips blocked, flips
allowed, and flip precision match the stored values field by field,
exactly, in both stages (Stage B: fire rate 1.0, flips blocked 122,
flips allowed 29; Stage A: fire rate 1.0, flips blocked 50, flips
allowed 3). The sweep below is read from that verified rebuild.

## Why the stated grid cannot move: the margins themselves

The trigger's margin leg compares the knob against the P0 top-2
margin. On this probe those margins are compressed far under the
knob's whole stated grid:

| Stage | Smallest margin | Median margin | Largest margin | Items with margin under 0.05 |
|---|---|---|---|---|
| Stage A | 0.0000 | 0.0018 | 0.0064 | 300 of 300 |
| Stage B (fitted) | 0.0000 | 0.0032 | 0.0128 | 300 of 300 |

Every margin on the probe sits under 0.013. Any knob at or above
0.013 therefore fires on every item through the margin leg alone,
before the disagreement leg is even counted.

## The stated grid: 0.05 to 0.50 in 0.05 steps

### Stage B gated mode (fitted thresholds THR_B)

| Knob | Fire rate | Fired (n) | Not fired (n) | Decided (n) | Delivered selective risk |
|---|---|---|---|---|---|
| 0.05 | 1.0000 | 300 | 0 | 173 | 0.4798 |
| 0.10 | 1.0000 | 300 | 0 | 173 | 0.4798 |
| 0.15 | 1.0000 | 300 | 0 | 173 | 0.4798 |
| 0.20 | 1.0000 | 300 | 0 | 173 | 0.4798 |
| 0.25 | 1.0000 | 300 | 0 | 173 | 0.4798 |
| 0.30 | 1.0000 | 300 | 0 | 173 | 0.4798 |
| 0.35 | 1.0000 | 300 | 0 | 173 | 0.4798 |
| 0.40 | 1.0000 | 300 | 0 | 173 | 0.4798 |
| 0.45 | 1.0000 | 300 | 0 | 173 | 0.4798 |
| 0.50 | 1.0000 | 300 | 0 | 173 | 0.4798 |

### Stage A gated mode (thresholds 0.5 / 0.5)

| Knob | Fire rate | Fired (n) | Not fired (n) | Decided (n) | Delivered selective risk |
|---|---|---|---|---|---|
| 0.05 | 1.0000 | 300 | 0 | 204 | 0.4559 |
| 0.10 | 1.0000 | 300 | 0 | 204 | 0.4559 |
| 0.15 | 1.0000 | 300 | 0 | 204 | 0.4559 |
| 0.20 | 1.0000 | 300 | 0 | 204 | 0.4559 |
| 0.25 | 1.0000 | 300 | 0 | 204 | 0.4559 |
| 0.30 | 1.0000 | 300 | 0 | 204 | 0.4559 |
| 0.35 | 1.0000 | 300 | 0 | 204 | 0.4559 |
| 0.40 | 1.0000 | 300 | 0 | 204 | 0.4559 |
| 0.45 | 1.0000 | 300 | 0 | 204 | 0.4559 |
| 0.50 | 1.0000 | 300 | 0 | 204 | 0.4559 |

On the stated grid the knob is inert. The gated mode is the same
mode at every grid point: same items routed, same flips blocked,
same decided count, same delivered risk. The registered 0.20 knob
has no measurable cost against any other value on the grid, because
there is nothing for it to differ from. No knob on the grid fires
on a proper subset, so the both-cells question does not arise
there: the not-fired cell is 0 at all ten points in both stages.

## Supplementary fine grid: where the knob starts to bite

Because the stated grid's smallest value (0.05) sits about four
times above the largest margin on the probe, a fine grid under the
margin ceiling was run to locate where the knob has any effect at
all. This grid is supplementary. It prices the knob's working
range; it is not a candidate operating range, and no value in it is
proposed for anything.

### Stage B gated mode (fitted thresholds THR_B), fine grid

| Knob | Fire rate | Fired (n) | Not fired (n) | Decided (n) | Delivered selective risk |
|---|---|---|---|---|---|
| 0.000 | 0.5167 | 155 | 145 | 174 | 0.4828 |
| 0.001 | 0.6200 | 186 | 114 | 173 | 0.4798 |
| 0.002 | 0.6867 | 206 | 94 | 173 | 0.4798 |
| 0.004 | 0.8033 | 241 | 59 | 173 | 0.4798 |
| 0.006 | 0.8900 | 267 | 33 | 173 | 0.4798 |
| 0.008 | 0.9500 | 285 | 15 | 173 | 0.4798 |
| 0.010 | 0.9767 | 293 | 7 | 173 | 0.4798 |
| 0.013 | 1.0000 | 300 | 0 | 173 | 0.4798 |
| 0.020 | 1.0000 | 300 | 0 | 173 | 0.4798 |
| 0.030 | 1.0000 | 300 | 0 | 173 | 0.4798 |

### Stage A gated mode (thresholds 0.5 / 0.5), fine grid

| Knob | Fire rate | Fired (n) | Not fired (n) | Decided (n) | Delivered selective risk |
|---|---|---|---|---|---|
| 0.000 | 0.1467 | 44 | 256 | 262 | 0.4924 |
| 0.001 | 0.3367 | 101 | 199 | 246 | 0.4878 |
| 0.002 | 0.5333 | 160 | 140 | 231 | 0.4719 |
| 0.004 | 0.9067 | 272 | 28 | 209 | 0.4593 |
| 0.006 | 0.9933 | 298 | 2 | 204 | 0.4559 |
| 0.008 | 1.0000 | 300 | 0 | 204 | 0.4559 |
| 0.010 | 1.0000 | 300 | 0 | 204 | 0.4559 |
| 0.013 | 1.0000 | 300 | 0 | 204 | 0.4559 |
| 0.020 | 1.0000 | 300 | 0 | 204 | 0.4559 |
| 0.030 | 1.0000 | 300 | 0 | 204 | 0.4559 |

Cells under 30 items are descriptive only and carry no claim: the
Stage B not-fired cells at knobs 0.008 (15 items) and 0.010 (7
items), and the Stage A not-fired cells at knobs 0.004 (28 items)
and 0.006 (2 items). Per-cell risks for the fine grid are in
gate_knob_results.json; two of them also rest on decided bases
under 30 and are descriptive only on that ground too (Stage B knob
0.000 fired cell: 29 decided of 155 fired items; Stage A knob
0.000 fired cell: 6 decided of 44 fired items).

## The priced questions, answered

**At what knob does the gate fire on a proper subset with both
cells at or above 30 items?** On the stated grid, at no knob, in
either stage: the fire rate is 1.0 at all ten points and the
not-fired cell is empty. On the supplementary fine grid, both
cells reach 30 items only at knobs of 0.006 and below in Stage B
(not-fired 145, 114, 94, 59, 33 at knobs 0.000 to 0.006) and at
knobs of 0.002 and below in Stage A (not-fired 256, 199, 140 at
knobs 0.000 to 0.002). Those values sit far outside the knob's
stated range, in a band whose width is set by the checkpoint's
margin compression (largest margin 0.0128 and 0.0064), not by the
knob. Even there, most firing is not the knob's doing: at knob
0.000, where the margin leg never fires, the disagreement leg
alone still fires on 155 of 300 items in Stage B and 44 of 300 in
Stage A.

**What does the delivered risk do as the knob moves?** On the
stated grid, nothing: the delivered selective risk is flat at
0.4798 in Stage B and 0.4559 in Stage A at every point, a range of
zero width, with the decided count flat at 173 and 204. Across
both grids the full range is 0.4798 to 0.4828 in Stage B and
0.4559 to 0.4924 in Stage A. No swept knob in either stage
delivers a lower risk than the registered 0.20 read. In Stage A
the smallest knobs deliver slightly worse risk (0.4924 at knob
0.000) with more items decided (262 against 204), because fewer
routed flips are arbitrated; in Stage B the risk is the registered
value at every knob from 0.001 up.

**What the sweep prices, in one line.** On this probe the margin
knob has no working range anywhere near its registered value: the
route step routes everything at every plausible knob because the
checkpoint's margins are compressed an order of magnitude below
the knob, and where a much smaller knob does start to route
selectively, delivery is the same or worse. This is dream 5's
stated kill condition for the avenue in substance (fire rate 1.0
across the knob's range with delivery flat), so the avenue closes
into the compression index (avenue 8215ac59) as evidence: on
compressed checkpoints the route step is decorative, and the
property to measure is the compression, not the knob.

## Files

- gate_knob.py: the computation, one code path through
  audit_scorer.py, gate rebuild copied from the stratified reads,
  verification at the registered knob before the sweep.
- gate_knob_results.json: every count behind both grids,
  including the verification fields and the per-cell risks.
