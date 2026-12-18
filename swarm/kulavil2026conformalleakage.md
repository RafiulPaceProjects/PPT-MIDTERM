# Extraction — Conformal Prediction Under Calibration Data Leakage in Language Models (protocol v1.1)

1. Study ID: Kulavil2026conformal-leakage
2. Report ID: arXiv:2612.27189v1 (submitted 16 Dec 2026). No linked reports found.
3. Authors: Renjitha Kulavil, Hari Prasad.
4. Year: 2026.
5. Title: Conformal Prediction Under Calibration Data Leakage in Language Models
6. Venue: arXiv preprint (cs.CL).
7. arXiv:2612.27189; code not read in this pass.
8. Extractor: swarm chair, 2026-12-17 (single extraction, LLM-assisted; dual-extraction fallback declared).
9. Form version: protocol v1.1 (2026-11-24)
10. Status: Partial. Abstract read in full via the arXiv listing; full method and limitations not read.
11. Eligibility: I1 original evaluation, I2 RQ on calibration and leakage discipline, I3 background only (no LAYA benchmark), I4 arXiv 2026, I5 English, I6 full text retrievable, read in part and declared.
12. Role: Background. No LAYA benchmark result.
13. Aim: Measure how exposure of calibration examples during fine-tuning degrades the empirical coverage of conformal prediction sets in language models.
14. Method: Controlled experiments across 48 fine-tuned checkpoints spanning eight model-benchmark settings; the calibration pool is varied (reserved, half-exposed, exposed) while the trained model and test questions are held fixed, isolating the exposure effect on coverage.
15. System: Qwen2.5-1.5B named for the headline MMLU result; other models across the eight settings not enumerated in the abstract.
16. Datasets: Three MMLU splits for the headline result; DBpedia-14 for an observational analysis; remaining benchmarks not enumerated in the abstract.
17. Construction: Established benchmarks; construction not read in this pass.
18. Split: Calibration pools constructed as reserved, half-exposed, or fully exposed relative to fine-tuning data; test questions held fixed.
19. Metrics: Empirical coverage against a nominal 90% target, mean prediction set size, empty-set rate.
20. Decision rule: Conformal prediction sets at nominal 90% coverage; nonconformity scores varied as an experimental factor.
21. Headline results (as read): Two epochs of answer-letter supervision cut coverage from 90.0% (reserved calibration) to 59.1% (exposed calibration) on three MMLU splits with Qwen2.5-1.5B; mean set size fell from 2.28 to 0.98 options and 8.2% of sets were empty under exposed calibration; half-exposed pools averaged 81.1% coverage; a cumulative score restored exposed coverage to 85.3% on the reference task at mean set size 2.54.
22. Source: Abstract as surfaced on the arXiv listing, read 2026-12-17.
23. Calibration: Core point: conformal coverage guarantees rest on calibration data the model has not trained on; exposure silently voids the guarantee while sets shrink, so the failure looks like confidence.
24. Abstention: Empty prediction sets under exposed calibration are an abstention-adjacent failure: the set-valued analogue of a selection rule whose accounting assumed a clean calibration split.
25. Evidence retrieval: None.
26. Relevance to LAYA: (Shown, in its own setting) Calibration-set provenance is load-bearing: a calibration or tune pool that overlaps training exposure loses its nominal coverage, and the loss is large (about 31 points at full exposure in the headline setting). (Inference, labelled) Any LAYA coverage or abstention claim should be able to state that its calibration or tune items were never in the model's training exposure; where that cannot be stated, the coverage number is a fitted read, not a registered one. Validation and tune splits only; no MMFakeBench test implication.
27. Notable non-relevant: Text-based membership scores can fail to detect the exposure effect; pre-exposure checkpoints may help estimate replacement thresholds.
28. Authors' conclusions: Calibration data provenance matters for reliable uncertainty quantification in language models; the prevalence and magnitude of incidental exposure in practice remain unresolved (abstract).
29. Limitations stated by authors: Prevalence and scale of incidental exposure unresolved; attribution of undercoverage to historical exposure is difficult (DBpedia-14 analysis).
30. Extractor limitations: Partial read, abstract only; per-setting numbers, nonconformity score details and full limitations not extracted.
31. Funding and conflicts: Not reported in the sections read.
32. Availability: Not read in this pass.
33. Risk of bias: (a) Selection, low concerns for the controlled design: exposure is the manipulated factor with model and test fixed. (b) Missing data, cannot tell from an abstract read. (c) Measurement, low concerns: coverage and set size are direct. (d) Leakage, this is the studied variable, manipulated deliberately. (e) Deviations, cannot tell.
34. Overall: Some concerns, mainly from the partial read.
35. Comparability verdict: No, not comparable.
36. Scoping note: No number may sit beside a LAYA number: language-model multiple-choice conformal sets, not multimodal veracity verdicts or selective-prediction coverage on the LAYA benchmarks.
37. Discrepancies: None found in the sections read. Board pass (chair, 2026-12-17): proponent (controlled design, exposure varied with model and test fixed, 48 checkpoints, effect large and monotone in exposure share: 90.0, 81.1, 59.1) against skeptic (abstract-only read, single preprint, headline setting is one model on MMLU answer letters, and the authors themselves leave incidental-exposure prevalence unresolved). Outcome: Background confirmed; the calibration-provenance point is recorded as the run note; no number is recorded as a LAYA comparator and nothing is settled against a live claim.
