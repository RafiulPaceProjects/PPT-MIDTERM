# Extraction — Abstention Spends Its Budget on Local Label Variance (protocol v1.1, §4.2)

1. **Study ID:** Srivastava2026abstention
2. **Report ID and linked reports:** arXiv:2611.01512v1 (abstract page and HTML copy read 2026-11-28). v1 is the main source.
3. **Authors:** Arnav Srivastava, Krishna Kassetty.
4. **Year:** 2026 (v1, submitted 1 Nov 2026).
5. **Title:** Abstention Spends Its Budget on Local Label Variance More Than on Novelty: Auditing Conformal Calibration and Selective Prediction under Molecular Scaffold Shift
6. **Venue and publication type:** arXiv preprint, v1.
7. **DOI or arXiv ID and link:** arXiv:2611.01512; https://arxiv.org/abs/2611.01512
8. **Extractor and date:** swarm chair, 2026-11-28 (single extraction, dual extraction fallback declared per protocol §3.3/§4.1).
9. **Form version:** protocol v1.1 (2026-11-24)
10. **Extraction status:** Partial. Fields rest on the abstract and HTML passages read; detailed tables not read line by line.
11. **Eligibility confirmation:** Meets I1 (original audit with its own results), I2 (RQ3 abstention and selective prediction, RQ4 calibration), I3 as background (no LAYA benchmark), I4 (arXiv, 2026), I5 (English), I6 (full text retrieved in part; partial status declared).
12. **Paper role:** Background. Basis: molecular property prediction (lipophilicity, BBBP); no NewsCLIPpings, VERITE, or MMFakeBench result, so no number may sit beside a LAYA number.
13. **Research question or stated aim:** Whether split conformal calibration makes selective prediction trustworthy under distribution shift, and what the abstention score actually selects on (Abstract).
14. **Method and design:** Audit of one fitted gradient-boosted fingerprint model, held fixed with evaluation molecules fixed, while only the calibration fold varies (18 replicates) under a Bemis-Murcko scaffold split. Split conformalized quantile regression for regression; ensemble variance for classification; exact conformal selection with Benjamini-Hochberg in an exploratory arm.
15. **System or model described:** Gradient-boosted fingerprint model with split conformal calibration; no new model proposed.
16. **Dataset(s) used:** Lipophilicity (regression) and BBBP (classification), scaffold split. No LAYA dataset.
17. **Dataset construction and labelling:** Existing benchmarks used as released; scaffold split is the shift construction.
18. **Evaluation split:** Bemis-Murcko scaffold split; calibration fold provenance varied across 18 replicates (held-out training-scaffold versus novel-scaffold).
19. **Metrics and metric definitions:** PICP coverage against nominal target; partial Spearman association of the abstention score with novelty, controlling for local label variance; hit precision at a fixed assay budget; false discovery rate for conformal selection.
20. **Threshold, abstention and decision rule:** Abstain on the widest CQR intervals (regression) or highest ensemble variance (classification). Key structural result: for split CQR the conformal correction is a constant, so conformalization does not change what is abstained on; the ranking is the base model ranking.
21. **Headline results (as reported):** Lipophilicity coverage 0.841 at a 0.90 target when calibrated on training-scaffold molecules, 0.904 when calibrated on novel-scaffold molecules; BBBP coverage above nominal in every regime. Abstention score tracks local label variance more than novelty (partial Spearman 0.067 and 0.047 after control). Gating on interval width or variance never improves hit precision over ranking by point prediction, at the pre-specified point or across 20 exploratory settings. Conformal selection FDR 0.303 at q=0.2 under training-scaffold calibration, consistent with target under novel-scaffold calibration.
22. **Source of each headline result:** Abstract, with the same counts in the HTML copy read.
23. **Calibration results and method:** Split conformal; coverage validity hinges on calibration provenance, as in field 21. That provenance dependence is the calibration result.
24. **Abstention and selective prediction results:** Fields 20 and 21. No coverage curve for a verdict task is reported.
25. **Evidence retrieval: method and results:** None. Not a retrieval paper.
26. **Key points relevant to LAYA:** (Shown, in its own domain) An abstention score can spend its budget on local label variance rather than on the shift or novelty it was assumed to catch, and conformal guarantees can fail when the calibration set comes from the wrong side of a split. (Inference, labelled) For RQ3 and RQ4, any LAYA abstention read should state what the abstention score correlates with on the frozen predictions and which side of the split supplied the calibration items, before coverage is quoted. That is an audit rule to test on frozen validation predictions, never an imported result.
27. **Key points non-relevant but notable:** Conformal selection contributed a data-driven batch size with an error guarantee rather than a better ranking; a plain novelty gate showed small, uncorrected gains only at the smallest budgets.
28. **Authors' stated conclusions:** Conformalization earns its keep through guarantees whose validity hinges on calibration provenance, not by choosing what to abstain on (Abstract).
29. **Limitations stated by the authors:** The FDR and novelty-gate analyses are labelled exploratory in the abstract; 20 exploratory budget settings are reported as a sweep, not as confirmatory results.
30. **Limitations identified by the extractor:** Single preprint, one fitted model, chemistry domain far from image-text verification; local label variance has no direct LAYA analogue and any proxy must be defined before use; field 21 counts rest on the abstract and HTML copy, not a line-by-line table read.
31. **Funding and conflicts of interest:** Not stated in the text read.
32. **Code, data and materials availability:** Not stated in the text read.
33. **Risk of bias and quality appraisal, by domain:** (a) Selection — Low concerns: model and evaluation set held fixed, only the calibration fold varies, 18 replicates. (b) Missing data — Not assessable from the text read. (c) Measurement — Some concerns: exploratory arms are mixed with pre-specified ones, though the authors label them. (d) Leakage — Low concerns by design: scaffold split separates calibration provenance cleanly. (e) Deviations — Not assessable from the text read.
34. **Overall quality judgement:** Some concerns. A clean single-variable audit design; supports use as an RQ3/RQ4 audit prior only.
35. **Comparability verdict:** No, not comparable.
36. **Comparability scoping note:** No dataset, split, metric, or decision rule is shared with any LAYA result. Nothing from this paper may sit beside a LAYA number.
37. **Discrepancies and unresolved disagreements:** None in the text read. Board pass (chair, 2026-11-28): proponent case (fixed model, calibration provenance isolated across 18 replicates, constant-correction proof for split CQR) against the skeptic case (chemistry domain, one model, exploratory arms, no verdict task). Outcome: Background only, partial extraction declared. One scoped rule recorded: before quoting any LAYA coverage or abstention figure, state what the abstention score tracks and which side of the split supplied the calibration items.
