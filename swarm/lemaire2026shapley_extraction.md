# Extraction — Localized Probabilistic Conformal Prediction in the Space of Shapley Profiles (protocol v1.1)

1. Study ID: Lemaire2026shapley
2. Report ID: arXiv:2612.28204v1 (submitted 17 Dec 2026).
3. Authors: Vincent Lemaire, Fabrice Clerot.
4. Year: 2026 (v1).
5. Title: Localized Probabilistic Conformal Prediction in the Space of Shapley Profiles
6. Venue: arXiv preprint (cs.LG).
7. Identifier: arXiv:2612.28204; https://arxiv.org/abs/2612.28204v1
8. Extractor: swarm chair, 2026-12-18 (single extraction, LLM-assisted; dual-extraction fallback declared per protocol sections 3.3 and 4.1).
9. Form version: protocol v1.1 (2026-11-24)
10. Status: Partial. Abstract and submission metadata read in full from the arXiv page on 2026-12-18; full text not read in this run, so fields beyond the abstract are marked as not stated in the sections read.
11. Eligibility: I1 original work with own results, I2 RQ4 (calibration), I3 background only (see field 35), I4 arXiv 2026, I5 English, I6 abstract retrieved; full text retrievable but not read this run.
12. Role: Background. Basis: the task is tabular classification on eighteen datasets, not misinformation detection, and no result is on NewsCLIPpings, VERITE, or MMFakeBench, so no number from it can sit beside a LAYA number.
13. Aim: Test whether localizing conformal calibration in the space of Shapley explanatory profiles, rather than in the raw covariate space, improves coverage behaviour over global calibration.
14. Method: The classifier probabilities define the nonconformity score. Shapley contributions measure proximity between observations and select or weight calibration data. Three localized procedures are evaluated: calibration over fixed K-medoids regions with a local guarantee conditional on the training data, an adaptive k-nearest-neighbour neighbourhood, and continuous weighting with an exponential kernel. Comparators are global calibration, class-conditional calibration, and an exponential kernel built on Khiops-prepared variables.
15. System: A classifier with estimated probabilities, plus the three localized calibration procedures named in field 14, as reported in the abstract. Model identity is not stated in the sections read.
16. Datasets: Eighteen datasets, unnamed in the sections read. No LAYA benchmark is used.
17. Construction: Not stated in the sections read.
18. Split: Not stated in the sections read beyond the calibration and training roles named in the abstract.
19. Metrics: Coverage against target, average prediction set size, singleton rate, singleton accuracy, coverage deficit, and empty set rate, as reported in the abstract.
20. Decision rule: Calibration data are selected or weighted by proximity in Shapley profile space under one of the three localized procedures; the global method calibrates on the full calibration pool.
21. Headline results (as reported in the abstract): Across the eighteen datasets, the global method is a robust and compact reference, with the smallest average set size, the highest singleton rate, and coverage close to target, and is particularly hard to outperform on already well-separated datasets. The localized approaches reduce the average coverage deficit and improve singleton accuracy, at the cost of generally larger prediction sets and a lower singleton rate. The Shapley-geometry kernel strengthens coverage and limits empty sets compared with supervised preprocessing of the variables alone, while the latter keeps a slight advantage in compactness.
22. Source: Abstract of arXiv:2612.28204v1, read 2026-12-18.
23. Calibration: Central. The paper is about where calibration should be localized: global calibration is hard to beat on compactness, and localization trades larger sets for a smaller coverage deficit.
24. Abstention and selective prediction: No abstention rule as such; prediction set size, singleton rate, and empty sets are the nearest analogues, and localization changes all three.
25. Evidence retrieval: None. Proximity is measured in explanation space, not retrieved evidence.
26. Relevance to LAYA: (Inference, labelled) For LAYA, a single global abstention or calibration threshold may hide local undercoverage in neighbourhoods defined by the model's own typed features, and checking coverage inside explanation-space neighbourhoods is a way to look for that without changing the headline read. No LAYA number is changed by this paper.
27. Notable non-relevant: The honest negative shape of the result matters: localization did not beat global calibration on set size or singleton rate, so local calibration is a diagnostic for coverage deficit, not a free improvement.
28. Authors' conclusions: Global calibration remains a robust and compact reference; localized calibration in Shapley space reduces coverage deficit and improves singleton accuracy at a compactness cost, as reported in the abstract.
29. Limitations stated by the authors: The study is described by the authors as exploratory in the abstract; other limitations are not stated in the sections read.
30. Limitations identified by the extractor: Abstract-only extraction this run; tabular classification does not map directly to LAYA image-text verification; dataset names, splits, and per-dataset numbers were not read.
31. Funding and conflicts: Not stated in the sections read.
32. Code and data: Not stated in the sections read.
33. Risk of bias: (a) Selection — Some concerns: abstract-only read. (b) Missing data — Some concerns: full text not read. (c) Measurement — Low concern on the reported multi-dataset comparisons as reported. (d) Leakage — Not assessable from the sections read. (e) Deviations — None stated in the sections read.
34. Overall quality: Some concerns, from the partial read. Supports background use on calibration localization only.
35. Comparability verdict: No, not comparable.
36. Scoping note: No dataset, split, or metric is shared with any LAYA read. No number from this paper enters numbers_registry.
37. Discrepancies and board pass: Board pass (chair, 2026-12-18): proponent case (a clean localization question, eighteen datasets, and an honest result that global calibration wins on compactness) against the skeptic case (different task, abstract-only extraction, exploratory by the authors' own description, no LAYA benchmark). Outcome: Background only, no registry entry, no settled claim. One scoped consequence is recorded: in a LAYA calibration read, coverage should be checked inside typed-feature neighbourhoods as well as globally, because a global figure can hide a local deficit.
