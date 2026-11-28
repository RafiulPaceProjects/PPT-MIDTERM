# Extraction — BOKBO: Best of K Bad Options, K-Sample Disagreement Tracks Perturbation, Not Uncertainty (protocol v1.1, §4.2)

1. **Study ID:** Singh2026bokbo
2. **Report ID and linked reports:** arXiv:2605.30660 (HTML full text read 2026-11-28).
3. **Authors:** Anya Singh, Cabrel Happi, Jai Relan, Varun Nair, Vidyut Baradwaj.
4. **Year:** 2026.
5. **Title:** BOKBO — Best of K Bad Options: K-Sample Disagreement Tracks Perturbation, Not Uncertainty
6. **Venue and publication type:** arXiv preprint, HTML version read.
7. **DOI or arXiv ID and link:** arXiv:2605.30660; https://arxiv.org/html/2605.30660
8. **Extractor and date:** swarm chair, 2026-11-28 (single extraction, dual extraction fallback declared per protocol §3.3/§4.1).
9. **Form version:** protocol v1.1 (2026-11-24)
10. **Extraction status:** Partial. Abstract, introduction, problem setup, and method sections read; later results sections not read line by line.
11. **Eligibility confirmation:** Meets I1 (original method with its own results), I2 (RQ3 selective prediction and abstention, RQ4 calibration), I3 as background (no LAYA benchmark), I4 (arXiv, 2026), I5 (English), I6 (full text retrieved in part; partial status declared).
12. **Paper role:** Background. Basis: vision-language-action robot policies on LIBERO; no NewsCLIPpings, VERITE, or MMFakeBench result, so no number may sit beside a LAYA number.
13. **Research question or stated aim:** K-sample test-time scaling executes the verifier-best candidate with no guarantee when all K candidates are unsafe. Whether a conformal abstention layer can bound the unsafe rate among non-abstained decisions, and which nonconformity score can support it.
14. **Method and design:** BOKBO applies conformal risk control to K-sample inference, with global and per-task (Mondrian) variants. Three scores are tested: a base-policy confidence proxy, K-sample disagreement, and a learned violation predictor using semantic visual features and task identity.
15. **System or model described:** An abstention layer over K-sample vision-language-action policies (OpenVLA-OFT, pi0-FAST), evaluated on LIBERO suites.
16. **Dataset(s) used:** LIBERO (libero_object_temp_x0.1, libero_spatial, and within-suite shifts). No LAYA dataset.
17. **Dataset construction and labelling:** Safety violations defined per task by expert-calibrated force thresholds; the paper shows globally set thresholds inflate violation rates about five times.
18. **Evaluation split:** Bootstrap train, calibration, and test partitions over deployed decisions; 250 cells aggregated across 5 training seeds for the headline result.
19. **Metrics and metric definitions:** Executed violation rate, coverage, net task success, and the share of bootstrap splits on which the conditional conformal bound holds.
20. **Threshold, abstention and decision rule:** Execute only when the predictor score is at or below a conformally calibrated threshold; otherwise abstain. Abstained decisions are outside the executed violation rate by construction, and coverage is reported beside it.
21. **Headline results (as reported):** At target 0.05 on libero_object_temp_x0.1 with OpenVLA-OFT, the conditional bound holds on 86 percent of bootstrap splits at 78 to 80 percent coverage and about 70 percent net task success; the Mondrian variant raises the minimum per-task conditional hold from 0.71 to 0.93. The two free signals correlate at 0.98 with the action-noise level but at the noise floor with safety violations (median Spearman -0.053 and -0.007); under token-level temperature sampling the correlation with the sampling parameter falls to 0.41 and partial safety information returns (Abstract, Sections 1 and 4, Table 1).
22. **Source of each headline result:** Abstract, Section 1, Section 4, Table 1 (read 2026-11-28).
23. **Calibration results and method:** Conformal risk control with a finite-sample correction; the smallest feasible target is set by the calibration size, stated in Section 4.1.
24. **Abstention and selective prediction results:** Central result of the paper, as in field 21: a guaranteed abstention layer exists, but only with the learned score; the free disagreement and confidence signals cannot support it under perturbation-based sampling.
25. **Evidence retrieval: method and results:** None.
26. **Key points relevant to LAYA:** (Shown, in its own domain) A disagreement signal can track how the candidates were generated, not how uncertain the model is, and the failure is mechanism-specific: it appears when diversity is injected outside the model's own stochasticity and partly lifts when diversity comes from the model itself. (Inference, labelled) For RQ3, any LAYA abstention signal built from repeated reads must first be checked against the generation parameters that produced those reads, before it is read as uncertainty.
27. **Key points non-relevant but notable:** Per-task expert calibration of the safety threshold changed measured violation rates about fivefold, a reminder that a threshold set globally can manufacture the result it purports to measure.
28. **Authors' stated conclusions:** K-sample inference admits a calibrated abstention layer with distribution-free guarantees, but only with the right nonconformity score; practitioners using perturbation-based K-sampling should not rely on free signals (Sections 1 and 4).
29. **Limitations stated by the authors:** The diagnostic scope is stated explicitly: the free-signal failure is shown for perturbation-based sampling and only partly mitigates under temperature sampling (Section 1).
30. **Limitations identified by the extractor:** Robotics domain with no misinformation or classification evaluation; partial read; the learned predictor needs labelled violation data, which a frozen LAYA prediction file does not supply.
31. **Funding and conflicts of interest:** Not stated in the text read.
32. **Code, data and materials availability:** Not stated in the text read.
33. **Risk of bias and quality appraisal, by domain:** (a) Selection — Some concerns: headline suite is named first, with replications reported. (b) Missing data — Abstained decisions are counted and coverage is reported, which is the correct accounting. (c) Measurement — Some concerns: violation labels depend on the authors' per-task force thresholds, though the paper itself audits that choice. (d) Leakage — Not assessable from the text read. (e) Deviations — Not assessable.
34. **Overall quality judgement:** Some concerns, driven by the partial read and the domain distance. Supports use as an RQ3 method prior only.
35. **Comparability verdict:** No, not comparable.
36. **Comparability scoping note:** No dataset, split, metric, or decision rule is shared with any LAYA result. Nothing from this paper may sit beside a LAYA number.
37. **Discrepancies and unresolved disagreements:** Coverage is stated as 78 percent in the abstract and 80 percent in Table 1 for the headline setting; recorded as reported in both places, not reconciled. Board pass (chair, 2026-11-28): proponent case (a mechanism-specific warning, with its boundary tested, is stronger than a generic warning about disagreement signals) against the skeptic case (robotics domain, learned-score requirement, partial read). Outcome: Background only, partial extraction declared. Scoped rule recorded: a disagreement-based abstention signal is not evidence of uncertainty until it has been checked against the parameters that generated the samples.
