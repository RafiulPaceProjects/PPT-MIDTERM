# Verification of the external review's two receipt-grade numbers, 2026-11-29 (evening)

Ordered in chat 2026-11-29 18:35 ET: verify, from stored files, the two
numbers the external review (swarm/consult/REVIEW_FINDINGS_2026-11-29.md)
and its completion route rest on, which the review itself could only
carry as receipts. Desk work, $0. Script:
math_audits/verite_inversion_check.py, output beside it.

## 1. VERITE inversion: VERIFIED, exact

Computed from the stored per-item files (v2_probe/uplift/
preds_verite_full_{base,transfer,adapted}.jsonl), held-out 200 ids from
verite_sidearm_split.json, rank AUC with average ranks for ties, DeLong
variance, Hanley-McNeil standard error for comparability with the
review's approximation.

Out-of-context one-vs-rest AUC, held-out 200 (70 positives, 130 negatives):

| Arm | AUC | Review claimed | Hanley-McNeil z | Review claimed | DeLong z | DeLong 95% interval |
|---|---|---|---|---|---|---|
| BASE | 0.4351 | not stated | -1.55 | not stated | -1.48 | [0.349, 0.521] |
| TRANSFER | 0.3920 | 0.3920 | -2.65 | -2.65 | -2.84 | [0.317, 0.467] |
| ADAPTED | 0.3810 | 0.3810 | -2.94 | -2.95 | -2.80 | [0.298, 0.464] |

The review's two AUCs reproduce to all four decimals; its z values
reproduce under its own stated approximation (ADAPTED differs by 0.01,
rounding). Under DeLong both transferred arms' intervals exclude 0.5.
The base arm does not invert significantly: the inversion is a property
the transfer and adaptation arms acquire, not one the base carries.
The route's framing stands verified: on VERITE the out-of-context
ranking is inverted, so the question there is alignment, not creation.
Any sign flip remains a diagnostic, never a claimed result.

Cross-checks against the autopsy, same files: held-out macro AUC BASE
0.4723 and ADAPTED 0.4762 reproduce the autopsy's printed values
exactly, so the autopsy range (no VERITE read leaves 0.4723 to 0.5437)
and this check read the same files the same way.

## 2. The October frozen-feature probe, AUC 0.598: NOT RECOMPUTABLE here

The claim (baseline draft, finals/paper/
LAYA_Baseline_Paper_Draft_2026-11-22.tex lines 121 to 134): a linear
logistic probe on the frozen 576-dimensional pooled state, featurizing
78,336 NewsCLIPpings rows (71,072 train, 7,264 test), regularisation
chosen on validation, test read once, accuracy 57.4 percent, AUC
0.598, gain over the zero-shot head +6.24 points [4.76, 7.70].

What verification found: the number is internally consistent across
the draft's text, its table, and its interval, and the method as
written is clean (selection on validation, one test read). But no
per-item probe scores and no feature files exist on this machine
(no .npy or .npz anywhere in the study trees), so the AUC cannot be
recomputed from stored files. On this machine the 0.598 is
receipt-grade: the same epistemic class as the winner tune read
0.7389, which the study already flags as receipt-only.

Consequence, stated plainly: the ranking registration's kill
condition routes to "the absence is in the representation", and the
review's counter rests on this probe. Neither side of that argument
currently rests on a recomputable number. The completion route's E3
(frozen-feature probe at matched items, registered before
featurizing, logistic and pairwise heads on identical features) is
therefore not an optional extra; it is the experiment that gives the
kill condition a verified prior. It should run before the ranking
arms, as the route orders it, and the registration's section 1
should cite the 0.598 as receipt-grade until E3 lands.
