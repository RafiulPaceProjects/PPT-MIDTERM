# Internal review findings, 2026-11-29

Hostile-but-fair programme-committee review of the whole record,
written at the owner's request. Desk work, $0. Every finding names
its file. Recorded values elsewhere are not edited; where a finding
is a disagreement with a recorded value, its dated errata is
appended to the file that carries the value, and the
corresponding entry is added to `swarm/mistakes.md`.

Scope limit, stated first: the repository clone carries none of
the 53 per-item prediction files (README, data terms). Twenty-four
of the analysis scripts read `~/workspace/misinfo_run/` and cannot
run from the repository; one (`swarm/exp_a_tolerance_audit.py`)
can. Recomputations below are therefore (a) that script re-run,
(b) arithmetic on stored JSON outputs, (c) cross-document checks.
Everything else is a receipt from the repository's point of view.

## 1. Recomputations

| # | Quantity | Recomputed from | Result |
|---|---|---|---|
| 1 | Tolerance audit (17 bars; 1 sub-quantum; 7 non-integer; 10 inside floor; 14 flagged) | re-run of `swarm/exp_a_tolerance_audit.py` | exact; output identical to `swarm/exp_a_tolerance_audit_out.json` |
| 2 | MMFakeBench test macro-F1 0.6020 vs 0.2037, delta +0.3983 | per-class F1 in `swarm/math_audits/mmfb_resim_out.json` | exact (0.602026, 0.203742) |
| 3 | Delta interval [0.3853, 0.4108] | `swarm/math_audits/MMFB_RESIMULATION_2026-11-29.md` Task 1 | upper bound moves to 0.4109 (draw stream); receipt here |
| 4 | Winner validation macro OvR AUC | per-class values in `swarm/math_audits/auc_recompute_out.txt` | rounded-first mean 0.93025, exact 16279/17500 = 0.930229; errata confirmed. Test 0.837225 exact |
| 5 | Raw-equivalent thresholds 0.5015 / 0.5006 / 0.8483 / 0.0134 | sigmoid(T * logit(tau)) from stored T and tau | exact |
| 6 | Stage A P0 lost-correct 25; band edges 12.00 and 15.67; Stage B gap 49.67 | uncertain counts in `swarm/listb/l0_restatement/L0_RESTATEMENT.md` | exact (25; 36/3; 47/3; 149/3) |
| 7 | CAL-1 held-out raw ECE 0.1056 | `swarm/exp_b_computation_order_out.json`; fix ledger 5.4 | moves: stored file gives 0.1060 under both binnings; record, paper v0.5.0 line 321 and short paper still print 0.1056 |
| 8 | Winner tune macro-F1 0.7389 | `MMFB_RESIMULATION` tune note | moves: same checkpoint, same 105 items, paired pass reads 0.6261 (78 vs 67 correct, 11 items); receipt-only selection |
| 9 | NCP Phase 3 point delta +0.0067 | fix ledger 5.3 | moves to 0.0033 (one item) |
| 10 | E-E temperature "factor of 167" | `swarm/exp_e_fitted_numbers_out.json` | both half-fits map to raw cut 0.50150 and 0.50151; stored THR_B maps to 0.50150. The factor is parameter non-identifiability, not a half-life |

New quantity from stored outputs: the MMFakeBench winner's closed
test read, scored under the study's own arbitration rule at 0.5,
decides 6,373 of 9,999 items against the baseline's 8,387: a
decided-fraction gap of 2,014 items (20.14 points, Amendment 1
zone D) and 2,059 lost-correct labels (20.59 percent; leg 2 bar
under 1 percent). Headline under convention 2: 0.4070.

## 2. Instrument repairs (Amendment 1)

- Band: calibrated on the applied-rule table, which the standing
  rules forbid citing. On the specified-rule table
  (`TEMPERED_RESCORING_2026-11-29.md`) the named Stage B collapse
  grades zone B (7.33), P1B and Arm W P1A grade zone C (14.33,
  15.33); only the scale probe grades D. The 21 Stage B P1A items
  at exactly 0.5006 (7.00 points) make the zone rounding-dependent.
- Design-pass: with six of eight frozen systems design-pass and no
  stated target risk anywhere, at most two systems (SCPO, MERIT),
  both on one benchmark, can ever fail a leg; the coverage floor
  needs three across two. Kill condition K2 is met by construction
  under Amendment 1, independent of the acquisition window. No
  file records this.
- Control rule: the successor control's lost-correct is zero by
  definition; it detects code faults, not false alarms on benign
  abstention. Constructed controls (oracle and random abstention
  on stored Stage A rows) are the missing test.

## 3. Deep idea

The six desk passes were near-certain at registration (instances
known in advance; M3's two surviving fits excluded by bookkeeping).
The record's central failure, NewsCLIPpings choice AUC 0.5160 to
0.5437, is correctly named and exactly reproduced, so it is a
failure the idea does not cover. Falsifiable form: blind dual-rater
classification of the 57 map failures and `swarm/mistakes.md`
entries against a share fixed in advance.

## 4. Ranking registration

- Gate 1 clause 3 is defective as written ("the paired interval
  for AUC(R1) minus 0.5 excludes 0.5" tests AUC != 1.0, and an
  interval against a constant is not paired).
- Pass and kill leave an undefined middle (R1 above C1 but under
  0.70; R1 at or above 0.70 but tied with C1).
- Signal is not matched: at batch 4 records, about 0.5 cross-class
  choice pairs per step, against a classification gradient on every
  record in C1.
- Gate 2 reads a shift-invariant score at a fixed 0.5 cut.
- The study's October frozen-feature linear probe already reached
  NewsCLIPpings test AUC 0.598 on 7,264 items (trained on 71,072)
  (`finals/paper/LAYA_Baseline_Paper_Draft_2026-11-22.tex` line
  123), above every trained choice read; the kill's routing ("the
  absence is in the representation") is pre-contradicted and the
  registration does not cite it.
- VERITE out-of-context AUC is inverted, not absent: approximate
  z of -2.65 (TRANSFER 0.3920) and -2.95 (ADAPTED 0.3810), from
  Hanley-McNeil standard errors at 70 against 130 (receipt-grade).

## 5. Claims as stated by the owner, against the files

- C1 "solved": not supported as worded (MMD-Agent 0.615 on the
  same protocol, undecidable without paired outputs; metadata-only
  ceiling 0.9150; one seed).
- C2: range holds for choice-score macro OvR AUC only; screen AUCs
  reach 0.5917 on NCP; the frozen probe reaches 0.598; the causal
  clause conflicts with the teardown's own proper-scoring-rule
  clause (`LAYA_VISION_MATH_AND_RANKING_STAGE_2026-11-29.md` 1.6).
- C3: leg 3 was computed on 0 of 13 own reads and 0 of 8 systems;
  the claim has been two numbers in every read.
- C4: paper v0.5.0 still prints applied-rule fitted rows.
- C5: "every failure" is contradicted by the central result.
- C6: "carry no per-item outputs" is absence of documentation in
  model-drafted extractions with the dual human check still owed
  (physics map 8.7); the acquisition window never opened; data
  licences may forbid release (this repository's own README).

## 6. Standing-rule breach

`swarm/math_audits/DEEP_MATH_REVIEW_BOARD_2026-11-29.md`, errata
list items 1 to 6: "Corrected in place in the original text",
against the rule that recorded values are never edited.

## 7. Grades

- Paper one (v0.5.0): 6 of 10 at an evaluation workshop. Single
  change: registered multi-seed validation of the winner recipe
  (Route B), writing per-item tune predictions.
- Paper two (no manuscript yet): 4 of 10 at a methods venue. Single
  change: run the instrument on the study's own MMFakeBench
  headline and publish the result either way.

The execution route that follows from these findings is
`swarm/consult/RESEARCH_COMPLETION_ROUTE_2026-11-29.md`.
