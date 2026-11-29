# Path manifest: stored prediction files and their probability paths

Written 2026-11-29 under the owner's fix order of 17:52 ET, from the
E-D probability-path census (DEEP_IDEA_MATH_PHYSICS_2026-11-29.md;
research-brain finding 8dd39b68). The census classified every unique
stored prediction file by the computation that produced its
probabilities (the five paths of the vision teardown, finding
c6ccc90d). No prediction file was modified; this manifest is the
stamp. Hashes were recomputed for every stored copy of every file
at manifest time and all copies of a file agree.

Citation rule adopted with this manifest: no probability from this
study is quoted without its path (P1 to P5) and, where a threshold
is involved, its score variable. P4 (re-tempering a stored P1
probability for AUC and ECE reports) and P5 (the fit-space
threshold path) store no prediction rows; their artifacts are
v2_probe/noul_report.json (P4) and the two calib fit files (P5).

Files: 53 unique, 52135 rows in total.
By path: P1 (predict) 28 files, 19,913 rows; P2 (training-side
tempered) 11 files, 29,892 rows; P3 (captured gap) 13 files, 2,120
rows; unidentifiable 1 file, 210 rows (preds_pilot30.jsonl carries
no probability fields). Files naming their own path in their own
fields: 0 of 53.

| # | File (canonical copy) | Path | Rows | sha256 (first 16) |
|---|---|---|---|---|
| 1 | v2_probe/runs/noul_drilldown/mmf/preds_tune_B.jsonl | P1, the predict path | 105 | 013c40674fd94dfa |
| 2 | v2_probe/preds_stageB_300.jsonl | P1, the predict path | 1200 | 0305b3b0d77c1d7a |
| 3 | mainrun_artifacts/data/processed/midterm/baseline_verite_val_v1/paired.predictions.jsonl | P2, the training-side tempered path | 1001 | 044ec45311ddb307 |
| 4 | v2_probe/preds_calib_stageb.jsonl | P1, the predict path | 200 | 04a42ea1312ae668 |
| 5 | v2_probe/verite_out/preds_transfer.jsonl | P1, the predict path | 200 | 0519fd74263ea393 |
| 6 | v2_probe/runs/noul_drilldown/mmf/preds_tune_S.jsonl | P1, the predict path | 105 | 0dfab1a0c8fac820 |
| 7 | v2_probe/runs/noul_drilldown/mmf/capture_tune_base.jsonl | P3, the captured-gap path | 210 | 294d1feaccc448c6 |
| 8 | v2_probe/uplift/preds_verite_full_adapted.jsonl | P1, the predict path | 1001 | 30081681fbb2c700 |
| 9 | v2_probe/runs/noul_drilldown/ncp/preds_probe_B.jsonl | P1, the predict path | 300 | 301ea647273f0526 |
| 10 | mainrun_artifacts/data/processed/midterm/baseline_mmfakebench_val_v1/paired.predictions.jsonl | P2, the training-side tempered path | 1000 | 33d2e5306cd65fb6 |
| 11 | v2_probe/runs/noul_drilldown/ncp/capture_tune_S.jsonl | P3, the captured-gap path | 100 | 472658a17a63ceb2 |
| 12 | v2_probe/runs/noul_drilldown/ncp/capture_tune_base.jsonl | P3, the captured-gap path | 100 | 4bed4e6373062316 |
| 13 | v2_probe/preds_calib_wiki.jsonl | P1, the predict path | 200 | 5017c08fbd402eac |
| 14 | mainrun_artifacts/data/processed/midterm/trained_newsclippings_val_v1/paired.predictions.jsonl | P2, the training-side tempered path | 7024 | 54d9db8a2c6ca3f4 |
| 15 | mainrun_artifacts/data/processed/midterm/trained_verite_val_v1/paired.predictions.jsonl | P2, the training-side tempered path | 1001 | 55652f2af209a370 |
| 16 | v2_probe/runs/noul_drilldown/ncp/preds_tune_S.jsonl | P1, the predict path | 100 | 59690aca171a516d |
| 17 | v2_probe/uplift/preds_stageb_tune.jsonl | P1, the predict path | 200 | 5b4bb9572c5e9261 |
| 18 | v2_probe/runs/noul_drilldown/verite/capture_test_S.jsonl | P3, the captured-gap path | 200 | 5c82b2735ddf57e2 |
| 19 | v2_probe/runs/noul_drilldown/verite/capture_tune_B.jsonl | P3, the captured-gap path | 100 | 62d14689eba44d42 |
| 20 | v2_probe/runs/noul_drilldown/verite/preds_tune_S.jsonl | P1, the predict path | 100 | 6662e58afcbaecd2 |
| 21 | mainrun_artifacts/data/processed/midterm/trained_mmfakebench_test_v1/paired.predictions.jsonl | P2, the training-side tempered path | 10000 | 668b9ccd78a2c6a8 |
| 22 | v2_probe/verite_out/preds_base.jsonl | P1, the predict path | 200 | 6a89565f3c629405 |
| 23 | v2_probe/uplift/preds_verite_full_base.jsonl | P1, the predict path | 1001 | 6f8db68c80acf2e4 |
| 24 | v2_probe/runs/noul_drilldown/verite/capture_tune_base.jsonl | P3, the captured-gap path | 100 | 706bfa82d25bbfaa |
| 25 | v2_probe/runs/noul_drilldown/ncp/capture_tune_B.jsonl | P3, the captured-gap path | 100 | 7338213bfd0ef4fc |
| 26 | mainrun_artifacts/data/processed/midterm/pack_verite_val_v1/paired.predictions.jsonl | P2, the training-side tempered path | 1001 | 741063422cebcd19 |
| 27 | v2_probe/runs/noul_drilldown/ncp/preds_tune_B.jsonl | P1, the predict path | 100 | 7426930a6fc55799 |
| 28 | mainrun_artifacts/data/processed/midterm/trained_mmfakebench_val_v1/paired.predictions.jsonl | P2, the training-side tempered path | 1000 | 7f29e1c046c60b6d |
| 29 | mainrun_artifacts/data/processed/midterm/verite_winner_smoke_v1/paired.predictions.jsonl | P2, the training-side tempered path | 12 | 7ff01d804f549341 |
| 30 | v2_probe/verite_out/preds_adapted.jsonl | P1, the predict path | 200 | 8703189b5bf547d1 |
| 31 | v2_probe/uplift/preds_adapted_r200.jsonl | P1, the predict path | 200 | 8d50dcdb47769618 |
| 32 | v2_probe/uplift/preds_adapted245r_tune.jsonl | P1, the predict path | 100 | 8d626d23b37b58e6 |
| 33 | v2_probe/runs/noul_drilldown/mmf/capture_tune_S.jsonl | P3, the captured-gap path | 105 | 935ee6e9bb1765bd |
| 34 | hub_transfer/run1/inputs/preds_stageA_300.jsonl | P1, the predict path | 1500 | 9551933d206f0656 |
| 35 | v2_probe/verite_out/preds_evidence.jsonl | P1, the predict path | 200 | 99ba179d6ec8fd5b |
| 36 | hub_transfer/run1/inputs/preds_scale_probe_300.jsonl | P1, the predict path | 300 | 9a775cac5b8dc929 |
| 37 | v2_probe/preds_wiki_300.jsonl | P1, the predict path | 600 | 9ae4fdc5bf4eaa20 |
| 38 | v2_probe/preds_pilot30.jsonl | unidentifiable (no probability fields) | 210 | 9afa29bd316449b6 |
| 39 | v2_probe/uplift/preds_verite_full_transfer.jsonl | P1, the predict path | 1001 | a8ba77bab4e94d74 |
| 40 | v2_probe/runs/noul_drilldown/ncp/capture_probe_B.jsonl | P3, the captured-gap path | 300 | ad4c98af4108a903 |
| 41 | v2_probe/runs/noul_drilldown/verite/preds_test_S.jsonl | P1, the predict path | 200 | b03dbeafccd537af |
| 42 | v2_probe/verite_out/preds_adapted490_tune.jsonl | P1, the predict path | 100 | b30d773f0243e381 |
| 43 | mainrun_artifacts/data/reports/ablation_test_paired.predictions.jsonl | P1, the predict path | 10000 | be8de10ed938b16d |
| 44 | mainrun_artifacts/data/processed/midterm/pass2_equivalence_gate_v1/paired.predictions.jsonl | P2, the training-side tempered path | 120 | c61f538e6391bc37 |
| 45 | v2_probe/runs/noul_drilldown/mmf/capture_tune_B.jsonl | P3, the captured-gap path | 105 | c64fa6972d7614db |
| 46 | v2_probe/runs/noul_drilldown/verite/capture_tune_S.jsonl | P3, the captured-gap path | 100 | cb573d9f4a1d9e50 |
| 47 | v2_probe/runs/noul_drilldown/mmf/capture_val_S.jsonl | P3, the captured-gap path | 300 | d8e237e431a70fb9 |
| 48 | v2_probe/runs/noul_drilldown/verite/preds_tune_B.jsonl | P1, the predict path | 100 | df321a7b24f066e4 |
| 49 | v2_probe/verite_out/preds_adapted245_tune.jsonl | P1, the predict path | 100 | e0b64b8ddb6d2dc2 |
| 50 | v2_probe/runs/noul_drilldown/mmf/capture_val_base_G12.jsonl | P3, the captured-gap path | 300 | e2cfed77e67ffb6d |
| 51 | mainrun_artifacts/data/processed/midterm/trained_newsclippings_val_v1_serial_partial/paired.predictions.jsonl | P2, the training-side tempered path | 709 | e62d815732e0902b |
| 52 | mainrun_artifacts/data/processed/midterm/baseline_newsclippings_val_v1/paired.predictions.jsonl | P2, the training-side tempered path | 7024 | ef6a8905b69b5ed1 |
| 53 | v2_probe/runs/noul_drilldown/mmf/preds_val_S.jsonl | P1, the predict path | 300 | ff0c311dfa7cdea7 |

## Score variables by path

- **P1, the predict path**: choice probabilities: softmax over permutation-averaged logits at per-type temperatures forced to 1.0 (stored field: probabilities; argmax stored as predicted_label). fake_probability: the noul question's p[1], at T = 1 equal to sigmoid(z_true - z_false)
- **P2, the training-side tempered path**: p = softmax(logits / T_qtype) on label-order logits averaged over orders (collect_logits); T_qtype fitted on a calibration split by LBFGS minimizing soft cross-entropy, clamped to [0.1, 10] (metrics_from)
- **P3, the captured-gap path**: stored gap g = z[1] - z[0] on pre-temperature, permutation-averaged (k = 2) noul logits captured outside predict, with p_T1 = sigmoid(g); scored probability p = sigmoid(g / T), T fitted per variant by selection-set NLL (drill_score2)
- **unidentifiable (no probability fields)**: none: the file carries no probability fields

The full record, with every stored copy's path and the complete
hash of each file, is PATH_MANIFEST.json beside this file.
Generated by build_path_manifest.py beside this file; rerunning it
recomputes every hash and re-asserts the census counts.
