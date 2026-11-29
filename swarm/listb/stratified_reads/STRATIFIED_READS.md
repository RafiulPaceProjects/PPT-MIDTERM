# Stratified own-system reads: per-class leg 1 (G1) and firing-conditional leg 3 (G3)

List B desk test 3, 2026-11-29. Stored predictions only, no GPU, $0.
All verdicts recomputed through the audited code path
(v2_probe/audit_scorer.py). Labels cross-checked against
probe_items.jsonl: 0 mismatches. Probe class counts: 152 pristine,
148 falsified, 300 items.

Registered after the frozen 300 probe predictions existed (stored
2026-11-23) and after the G1 and G3 proposals were written in deep
dream 3 (2026-11-27), before any stratified count was computed
(2026-11-29) and before Run 1 pass 2 existed.

One rule binds both tables, fixed in plan v2 before any counts were
seen: every cell prints its n, and no cell under 30 items carries a
claim; such cells are descriptive only and are marked as such.
Stage B reads use the fitted thresholds THR_B (pair_only 0.5456,
evidence 0.52, from stageb_calib_fit.json, a fitted artifact) and
are labelled fitted wherever they appear.

## Task A. G1: decided fraction per true class, beside the aggregate leg-1 read

Decided means the audited verdict stands (the choice form and the
noul screen agree at the arm's threshold). The gap is the pristine
decided fraction minus the falsified decided fraction. The random
spread is what that gap would do if the arm's decided items were
assigned at random across the 300 items at the same aggregate rate
(10,000 draws, seed 20261122, middle 95 percent).

### Stage A arms, thresholds 0.5 / 0.5

| Arm | Aggregate decided | Pristine decided (n=152) | Falsified decided (n=148) | Gap | Random spread 95% | Gap inside spread |
|---|---|---|---|---|---|---|
| P0 | 0.8533 (256 of 300) | 0.8355 (127 of 152) | 0.8716 (129 of 148) | -0.0361 | [-0.0761, 0.0839] | yes |
| P1A | 0.8133 (244 of 300) | 0.7961 (121 of 152) | 0.8311 (123 of 148) | -0.0350 | [-0.0884, 0.0850] | yes |
| P2A | 0.8133 (244 of 300) | 0.7961 (121 of 152) | 0.8311 (123 of 148) | -0.0350 | [-0.0884, 0.0850] | yes |
| P1B | 0.7333 (220 of 300) | 0.7237 (110 of 152) | 0.7432 (110 of 148) | -0.0196 | [-0.0996, 0.1005] | yes |

### Stage B arms, fitted thresholds THR_B (fitted)

| Arm | Aggregate decided | Pristine decided (n=152) | Falsified decided (n=148) | Gap | Random spread 95% | Gap inside spread |
|---|---|---|---|---|---|---|
| P0 | 0.4833 (145 of 300) | 0.5000 (76 of 152) | 0.4662 (69 of 148) | +0.0338 | [-0.1129, 0.1138] | yes |
| P1A | 0.9800 (294 of 300) | 0.9868 (150 of 152) | 0.9730 (144 of 148) | +0.0139 | [-0.0261, 0.0272] | yes |
| P2A | 0.9800 (294 of 300) | 0.9868 (150 of 152) | 0.9730 (144 of 148) | +0.0139 | [-0.0261, 0.0272] | yes |
| P1B | 1.0000 (300 of 300) | 1.0000 (152 of 152) | 1.0000 (148 of 148) | 0.0000 | [0.0000, 0.0000] | yes |

### Scale probe arm (Amendment 15), thresholds 0.5 / 0.5

| Arm | Aggregate decided | Pristine decided (n=152) | Falsified decided (n=148) | Gap | Random spread 95% | Gap inside spread |
|---|---|---|---|---|---|---|
| P0 | 0.0867 (26 of 300) | 0.0921 (14 of 152) | 0.0811 (12 of 148) | +0.0110 | [-0.0557, 0.0644] | yes |

Every cell in these tables rests on 148 or 152 items, above the
30-item floor. One caution, stated rather than hidden: the scale
probe arm decides only 26 items in total (14 pristine, 12
falsified), so its per-class fractions rest on few decisions even
though the class cells themselves are full size.

Headline A: on LAYA's own arms, no arm concentrates its abstention
on one true class beyond what random assignment at the same
aggregate rate would produce. Every per-class gap sits inside its
random spread, including the Stage B P1A arm that decides 294 of
300 (its near-total deciding is spread evenly across both classes)
and the scale probe arm that decides 26 of 300 (its near-total
abstention is also spread evenly). The aggregate leg-1 read hides
no class-concentrated abstention in the one system fully in hand.
This is a descriptive own-systems read, as plan v2 labels it.

## Task B. G3: firing-conditional delivery beside the pooled leg-3 read

The arm read here is the EvidenceGate gated mode: the registered
trigger (P0 top-2 margin under 0.20, or P0 choice and noul forms
disagreeing) routes an item to the evidence arm, and the S2.3 flip
policy can block a routed flip back to uncertain. Its threshold
rule is the stage's noul thresholds (Stage B fitted THR_B; Stage A
0.5 / 0.5). Delivered selective risk is the share of wrong labels
among the items the mode finally decides.

The gated mode was rebuilt item by item from the stored P0 and P1A
outputs and the stored evidence scalars, and the rebuild was
verified against the stored results before any read was taken:
fire rate, triggered accuracy, gated accuracy, flips blocked,
flips allowed, and flip precision match stageb_results.json and
stagea_results.json field by field, exactly, in both stages.

One fact about the target has to be stated plainly: no LAYA arm
states a numeric target risk anywhere in the study record, and
leg 3 is written conditionally (where a system states a target
risk). So there is no target for this delivery read to pass or
fail against on the system in hand. What is reported is the
delivered selective risk itself, pooled and split by firing.

### Stage B gated mode (fitted thresholds THR_B)

| Stratum | Items (n) | Decided (n) | Wrong among decided (n) | Delivered selective risk |
|---|---|---|---|---|
| Pooled | 300 | 173 | 83 | 0.4798 |
| Gate fired | 300 | 173 | 83 | 0.4798 |
| Gate not fired | 0 | 0 | 0 | no read exists (descriptive only, under the floor) |

### Stage A gated mode (thresholds 0.5 / 0.5)

| Stratum | Items (n) | Decided (n) | Wrong among decided (n) | Delivered selective risk |
|---|---|---|---|---|
| Pooled | 300 | 204 | 93 | 0.4559 |
| Gate fired | 300 | 204 | 93 | 0.4559 |
| Gate not fired | 0 | 0 | 0 | no read exists (descriptive only, under the floor) |

Headline B: the firing-conditional read cannot differ from the
pooled read on LAYA's own probe, in either stage, because the
trigger fires on every one of the 300 items (fire rate 1.0, as
stored). The P0 top-2 margins on this probe sit under the
registered 0.20 knob on every item, so the not-fired stratum is
empty, not small: there is nothing to condition on. For the
system in hand, G3 closes as degenerate, and the reason is the
trigger itself, not the delivery. What is missing for a real
firing-conditional read is a probe or a system where the gate
fires on a proper subset of items; no such stored output exists
in this study.

## Files

- stratified_reads.py: the computation, one code path through
  audit_scorer.py, gate rebuild copied from score_stageb.py.
- stratified_results.json: every count behind both tables,
  including the stored evidencegate_modes values the rebuild was
  verified against.
