# Extraction — PRISM: A Post-Prediction Reliability Framework for Evidence-Guided Correction and Selective Abstention (protocol v1.1, §4.2)

1. **Study ID:** Swarup2026prism
2. **Report ID and linked reports:** arXiv:2611.18127 (abstract page read 2026-11-28; no other report linked). Not the PRISMA review guidelines, and not the PRISM benchmark used in Gangadharaiah2026pearl.
3. **Authors:** Omm Swarup, Shrishail M. Hiremath.
4. **Year:** 2026.
5. **Title:** PRISM: A Post-Prediction Reliability Framework for Evidence-Guided Correction and Selective Abstention.
6. **Venue and publication type:** arXiv preprint (cs.NI), submitted 13 Nov 2026.
7. **DOI or arXiv ID and link:** arXiv:2611.18127; https://arxiv.org/abs/2611.18127
8. **Extractor and date:** swarm chair, 2026-11-28 (single extraction, dual extraction fallback declared per protocol §3.3/§4.1).
9. **Form version:** protocol v1.1 (2026-11-24)
10. **Extraction status:** Partial. Abstract read in full; body not read line by line.
11. **Eligibility confirmation:** Meets I1 (original framework with its own results), I2 (RQ3 abstention and selective prediction, RQ4 calibration, RQ5 retrieved historical evidence used as a check), I3 as background (no LAYA benchmark), I4 (2026), I5 (English), I6 (full text retrievable).
12. **Paper role:** Background. Basis: IPL cricket match prediction; no NewsCLIPpings, VERITE, or MMFakeBench result, so no number may sit beside a LAYA number.
13. **Research question or stated aim:** After a model has predicted, can a post-prediction stage estimate error risk, verify a correction against retrieved similar cases, and abstain when evidence is insufficient, instead of trusting the first output?
14. **Method and design:** PRISM runs after the base prediction: it estimates error risk, flags unreliable predictions, retrieves similar historical situations, and checks whether an alternative prediction is supported. Outcomes: retain the original, apply a verified correction, or abstain. Chronological splits: earlier IPL seasons train, 2024 validation, 2025-2026 out-of-time test.
15. **System or model described:** PRISM (Prediction Reliability and Intelligent Self-Correction Mechanism) over Logistic Regression, Random Forest, and HistGradientBoosting base models.
16. **Dataset(s) used:** IPL ball-by-ball records converted to 8,665 over-level observations from 475 matches; test partition 2,568 observations from 142 matches.
17. **Dataset construction and labelling:** Over-level observations capturing changing match conditions, as reported in the abstract.
18. **Evaluation split:** Chronological, stated above; out-of-time testing is a strength for a drift claim.
19. **Metrics and metric definitions:** Accuracy, selective accuracy at coverage, Brier score, expected calibration error.
20. **Threshold, abstention and decision rule:** Abstain when retrieved evidence is insufficient to support either the original or a corrected prediction.
21. **Headline results (as reported):** Base accuracies 65.2%, 68.4%, and 70.2%. The corresponding PRISM evaluation reports selective accuracy 82.4% at 88.5% coverage, Brier 0.126, ECE 0.019 (Abstract).
22. **Source of each headline result:** Abstract, as read 2026-11-28. The abstract does not state which base model the PRISM figures attach to, so they are recorded as the corresponding evaluation, not attributed to a single base model.
23. **Calibration results and method:** Brier 0.126 and ECE 0.019 reported for the PRISM evaluation; the abstract does not state whether calibration was measured on all test samples or only on accepted predictions, so no accepted-subset calibration claim is recorded.
24. **Abstention and selective prediction results:** Selective accuracy 82.4% at 88.5% coverage (Abstract).
25. **Evidence retrieval: method and results:** Retrieval of similar historical situations is the verification step for a proposed correction; no separate retrieval-quality metric extracted.
26. **Key points relevant to LAYA:** (Shown, in its own domain) A post-prediction stage can do three distinct things, retain, correct with evidence, or abstain, and selective accuracy is meaningless without its coverage beside it. (Inference, labelled) For RQ3/RQ4, any LAYA post-hoc correction stage must report calibration separately on all items and on the accepted subset, and a correction without retrieved support defaults to abstention, not to the correction.
27. **Key points non-relevant but notable:** The chronological out-of-time test split is the right design shape for a sequential drift claim, unlike a shuffled split.
28. **Authors' stated conclusions:** Post-prediction reliability evaluation with evidence-guided correction and selective abstention addresses confident-but-wrong predictions under deployment drift (Abstract).
29. **Limitations stated by the authors:** None extracted from the partial read.
30. **Limitations identified by the extractor:** Partial (abstract-only) read; sports prediction, not verification; PRISM figures not tied to a named base model in the abstract; accepted-subset calibration not stated; name collides with a benchmark in Gangadharaiah2026pearl and with the PRISMA guidelines.
31. **Funding and conflicts of interest:** Not stated in the text read.
32. **Code, data and materials availability:** Not stated in the text read.
33. **Risk of bias and quality appraisal, by domain:** (a) Selection — Low concerns: chronological splits stated. (b) Missing data — Not assessable. (c) Measurement — Some concerns: calibration population (all versus accepted) unstated in the abstract. (d) Leakage — Low concerns on the stated chronological design. (e) Deviations — Not assessable.
34. **Overall quality judgement:** Some concerns for its own domain, driven by the partial read. Supports use as an RQ3/RQ4 method prior only.
35. **Comparability verdict:** No, not comparable.
36. **Comparability scoping note:** No dataset, split, metric, or decision rule is shared with any LAYA result. Nothing from this paper may sit beside a LAYA number.
37. **Discrepancies and unresolved disagreements:** Naming warning recorded: PRISM here is a framework, in Gangadharaiah2026pearl it is a benchmark, and PRISMA is the review guideline; none may be conflated. Board pass (chair, 2026-11-28): proponent case (retain / verified-correct / abstain is a clean post-hoc decision shape with coverage reported) against the skeptic case (abstract-only, sports task, calibration population unstated). Outcome: Background only, partial extraction declared. Scoped rule recorded: a post-hoc correction needs retrieved support or it becomes an abstention, and calibration is reported on all items and on the accepted subset separately.
