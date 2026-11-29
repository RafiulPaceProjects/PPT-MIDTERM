# Verification of the external review's two receipt-grade numbers, 2026-11-29

Desk work, $0, this VM. The external review
(`swarm/consult/REVIEW_FINDINGS_2026-11-29.md`) rested two load-bearing
claims on numbers it could not recompute from the repository. Both are
checked here against the stored files on this VM. Computation for
verdict A: `verite_auc.py` and `verite_auc_out.json` beside this file.

## Verdict A: the VERITE inversion

**Holds for the out-of-context class in two arms, stated precisely.
The review's numbers are per-class values, not macro values.**

Files: `v2_probe/verite_out/preds_{base,transfer,evidence,adapted}.jsonl`,
the registered held-out sidearm read, 200 items each, all rows status
ok, golds 70 out-of-context, 65 true, 65 miscaptioned. Stored choice
probabilities, one-vs-rest AUC per class, DeLong intervals, with a
10,000-draw paired resampling cross-check on the out-of-context class
(seed 20261129).

Every stored AUC from the autopsy reproduces exactly: macro 0.4723
BASE, 0.4818 TRANSFER, 0.5114 EVIDENCE, 0.4762 ADAPTED. The macro
reads sit at chance; nothing in the macro values is inverted. The
inversion lives in one class:

| Arm | Out-of-context AUC | DeLong 95% interval | DeLong z vs 0.5 | Resampling 95% interval | Resamples below 0.5 |
|---|---|---|---|---|---|
| BASE | 0.4351 | [0.3492, 0.5210] | -1.48 | [0.3486, 0.5204] | 92.78% |
| TRANSFER | 0.3920 | [0.3174, 0.4667] | -2.84 | [0.3213, 0.4678] | 99.78% |
| EVIDENCE | 0.4692 | [0.3836, 0.5549] | -0.70 | [0.3842, 0.5539] | 76.85% |
| ADAPTED | 0.3810 | [0.2978, 0.4643] | -2.80 | [0.2999, 0.4670] | 99.68% |

- TRANSFER and ADAPTED: the out-of-context ordering is significantly
  below 0.5 under both interval methods. Inverted, not merely absent.
  The review's Hanley-McNeil z values reproduce from the same files
  (TRANSFER -2.65 against the claimed -2.65; ADAPTED -2.94 against
  the claimed -2.95, a rounding difference in the last digit).
- BASE and EVIDENCE: the same class sits below 0.5 in point value but
  its intervals cover 0.5. At chance; inversion not shown.
- The other two classes are not inverted anywhere: true sits at
  chance in all four arms; miscaptioned sits at or above chance
  (TRANSFER 0.5932, DeLong z +2.29).

On the ADAPTED file's cleanliness: the 0.3810 comes from the held-out
200 file, whose items are the registered sidearm held-out set,
disjoint from the 701 items the ADAPTED arm trained on. The
contaminated ADAPTED read is a different file,
`v2_probe/uplift/preds_verite_full_adapted.jsonl` (1,001 rows,
including the arm's own training items; its full-set accuracy 0.4725
is the inflated read the record already flags). The inversion number
does not come from that file.

## Verdict B: the October frozen-feature probe at AUC 0.598

**Verified as recorded. Recomputation from per-item files is not
possible today, because no per-item file survives.**

What was probed, from the paper draft
(`finals/paper/LAYA_Baseline_Paper_Draft_2026-11-22.tex`, lines 77,
121 to 140), the full report
(`reports/transfer_probe/FULL_REPORT_ncp_transfer_probe_v1_2026-10-25.md`),
the pre-declared protocol
(`reports/transfer_probe/NCP_TRANSFER_PROBE_PROTOCOL_v1_2026-10-25.md`,
dated 2026-10-25, two amendments recorded before any test row was
read), and the study's experimental log (section 9):

- A logistic-regression probe on the frozen 576-dimensional pooled
  state of the pinned LAYA-Vision checkpoint, weights never changed.
- Featurized 78,336 NewsCLIPpings rows (71,072 train, 7,264 test),
  4.58 hours on Apple MPS, no missing images.
- Regularization selected on the 7,024 validation rows only
  (lambda 0.001); the selected probe was scored exactly once on the
  NewsCLIPpings test split.
- Test result: accuracy 57.4%, AUC 0.598, against the zero-shot head's
  51.1% and AUC 0.528 on the same rows; difference +6.24 points, 95%
  range [4.76, 7.70] from 2,000 cluster resamples over exact image
  bytes, seed 20261018.

The machine-readable record agrees with the prose: the repo's
`data_summaries/full_probe.json` stores the test AUC as
0.5983474566506239 on n = 7,264, with the full lambda grid and
intervals. Four records (data summary, full report, experimental log,
paper draft) carry the same value.

What does not survive: no per-item prediction file and no feature
array for the probe exists on this VM or in the repository (searched
2026-11-29; the probe notebook `notebooks/04_transfer_probe.ipynb`
and the aggregate summaries are what remain). So the 0.598 is a
verified recorded value from a pre-declared protocol with a stored
machine-readable summary, and it cannot be recomputed from raw rows
without re-featurizing. Any use of it as a prior should carry that
grade: stronger than a prose receipt, weaker than a recomputation.
