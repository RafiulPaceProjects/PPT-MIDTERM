# Extraction — Confidence Is Not a Promise: A Reference Audit of Typed Decision Models (protocol v1.1)

1. Study ID: Carvalho2026promise
2. Report ID: Preprint dated December 3, 2026, at borowiecki.dev/pdf/2610.36311 (arXiv-style identifier 2610.36311 as printed in the PDF path). No linked reports found in this pass.
3. Authors: Pedro Carvalho Brom, Li Weigang.
4. Year: 2026.
5. Title: Confidence Is Not a Promise: A Reference Audit of Typed Decision Models
6. Venue: Preprint, posted before peer review.
7. Link: https://borowiecki.dev/pdf/2610.36311
8. Extractor: swarm chair, 2026-12-06 (single extraction, LLM-assisted; dual-extraction fallback declared).
9. Form version: protocol v1.1 (2026-11-24)
10. Status: Partial. Abstract, introduction, claim-status table (Table 1) and related-work section read in full; full method detail, per-domain tables and limitations not read in this pass.
11. Eligibility: I1 original audit with its own results, I2 RQ1 typed decisions, RQ3 selective prediction, RQ4 calibration, I3 background only (no LAYA benchmark result), I4 2026 preprint, I5 English, I6 full text retrievable, read in part and declared.
12. Role: Background. No result on NewsCLIPpings, VERITE or MMFakeBench. Note on identity: the paper's "Laya" is the open-weight typed-decision model it cites as NandhaKishorM 2026, compared with Jev 1.13; it is not a read of Rafiul Haider's LAYA misinformation benchmarks, and no number from it is a LAYA comparator.
13. Aim: To measure what a typed decision model's returned probability licenses: a statement about groups of decisions, not about one decision, and what a selective-accuracy promise from a gate is worth across calibration provenance, noise, locale, domain and drift.
14. Method: Paired comparison of five Laya checkpoints and Jev 1.13, including 2,000 MASSIVE utterances per language in Portuguese and English, fine-tuning label-count grids in four further domains, typing-noise and adversarial-typo runs, 52-locale promise travel, a preregistered drift experiment, and exact coalition-game analysis of single-decision explanations through an API that rounds to two decimals.
15. System: Typed decision models returning a probability distribution over caller-supplied options in a single pass; gates studied include point-estimate thresholds, Learn then Test, and a Beta lower-bound rule.
16. Datasets: MASSIVE (Portuguese and English, plus 52 locales for the travel test), LIAR2 and three other domains in the label-count study, and the monthly M3 series for the drift/time test. No LAYA benchmark.
17. Construction: Established public sets as named; construction detail not read in this pass.
18. Split: Exchangeable evaluations stated for the promise test (190 evaluations, 2,000 to 10,000 draws per Table 1); full split detail not read in this pass.
19. Metrics: Selective-accuracy promise kept or broken, coverage decided, AUROC of confidence for separating right from wrong answers, paired accuracy under noise, non-inferiority over label-count grids.
20. Decision rule: A gate promises an accuracy among the cases it decides alone; the paper's rule is that the promise holds only with a lower bound checked on data like its traffic, not a point estimate.
21. Headline results (as reported in the abstract and Table 1): A threshold chosen by point estimate breaks the promise in 147 of 190 exchangeable evaluations; Learn then Test keeps it in all of them; the Beta lower-bound rule decides more items on average than Learn then Test in 128 of 190 and fewer in none, without its guarantee. Calibrated in English, Jev keeps a promise of 95% in 8 of 51 locales. Typing noise breaks a promise calibrated on clean text; in exploratory runs, training with noise raises noisy accuracy with no loss on clean text. A fine-tuned Laya needs 250 to 8,000 labels to be non-inferior to Jev in four domains and does not get there on LIAR2. The preregistered claim for a Bayesian retraining loop under drift is not supported. On M3, neither decider predicts the next value's direction better than a constant answer. Confidence separates right from wrong with AUROC 0.80 to 0.96 but does not select faithful explanations (Spearman at most 0.38 in absolute value, Table 1).
22. Source: Abstract, introduction and Table 1 of the preprint, read 2026-12-06.
23. Calibration: Central topic. A probability licenses a group statement, not a single-decision guarantee; promise keeping depends on the bound used and on calibration provenance (locale, noise, drift).
24. Abstention: Selective prediction with a promised accuracy among accepted decisions is the core object; point-estimate gates are shown to break that promise at high rate.
25. Evidence retrieval: Not a retrieval study in the sections read.
26. Relevance to LAYA: (Shown, in its own setting) A selective gate's stated accuracy is only as good as the lower bound and the likeness of the check data to its traffic. (Inference, labelled) For LAYA, any gate or abstention accuracy quoted for a split should state the bound rule used and the population it was checked on, on validation or tune splits only; a point-estimate threshold alone does not carry the promise.
27. Notable non-relevant: Exact coalition games can state what a single-decision explanation can say even through a rounding API, and confidence does not select faithful explanations.
28. Authors' conclusions: Confidence is not a promise for one decision; a gate's promise survives only under a checked lower bound on like data, and it does not travel unchanged across locales, noise or drift (abstract and Table 1).
29. Limitations stated by authors: Claim statuses are mixed by the authors' own Table 1 (exploratory, registered, confirmatory, descriptive); the point-estimate and Beta-rule headline results are labelled exploratory there. Full limitations section not read in this pass.
30. Extractor limitations: Partial read (abstract, introduction, Table 1, related work). Identity note in field 12 applies: this is background for typed-decision gate discipline, not evidence about LAYA benchmark scores.
31. Funding and conflicts: Not reported in the sections read.
32. Availability: Authors state they release the frozen answers with a datasheet, a promise check and the code (abstract).
33. Risk of bias: (a) Selection, some concerns: domains and locales are the authors' choice. (b) Missing data, cannot tell from a partial read. (c) Measurement, some concerns: the closed decider is accessed through an API that rounds to two decimals, which the authors themselves study as a limit. (d) Leakage, cannot tell from a partial read. (e) Deviations, the authors label exploratory versus registered versus confirmatory claims in Table 1, which lowers this concern for the labelled items.
34. Overall: Some concerns, mainly from the partial read and the exploratory status of the headline gate results in the authors' own table.
35. Comparability verdict: No, not comparable.
36. Scoping note: No number may sit beside a LAYA benchmark number: different task and datasets (MASSIVE, LIAR2, M3 and others), a typed-decision audit, not an image-text veracity read on NewsCLIPpings, VERITE or MMFakeBench.
37. Discrepancies: None found in the sections read. Board pass (chair, 2026-12-06): proponent (the lower-bound promise test is directly the discipline a selective gate claim needs, and it is dated December 3, 2026, after the last READ pass) against skeptic (partial read, headline gate results labelled exploratory by the authors, and its Laya is a different named model, not this study's benchmarks). Outcome: Background confirmed; the bound-and-population reporting point is recorded; no Carvalho number is recorded as a LAYA comparator, and no claim is settled from it.
