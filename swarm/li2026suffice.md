# Extraction — Li2026SuffiCE (protocol v1.1, §4.2)

1. **Study ID:** Li2026SuffiCE
2. **Report ID and linked reports:** arXiv:2610.33237v2 (v1 submitted 23 Oct 2026, v2 revised 5 Nov 2026; HTML v1 read 2026-12-03). Single report known.
3. **Authors:** Jiayi Li, Dennis L. Shung, Bradly C. Stadie.
4. **Year:** 2026.
5. **Title:** Each Insufficient in Its Own Way: Calibrating Language Models Across Varying Evidence States
6. **Venue and publication type:** Preprint only (arXiv), as read.
7. **DOI or arXiv ID and link:** arXiv:2610.33237; https://arxiv.org/html/2610.33237v1
8. **Extractor and date:** swarm chair, 2026-12-03 (single extraction, dual extraction fallback declared per protocol sections 3.3 and 4.1).
9. **Form version:** protocol v1.1 (2026-11-24)
10. **Extraction status:** Partial. Abstract, introduction, related work and method sections 3.1 to 3.2 read in full; full results tables and limitations not read.
11. **Eligibility confirmation:** Meets I1 (original method with own results), I2 through RQ4 (calibration) and RQ3 (abstention decision), I3 as background only (no LAYA benchmark), I4 (2026), I5 (English), I6 (full text retrieved).
12. **Paper role:** Background. Basis: clinical diagnosis and multi-hop QA, not misinformation verification, and no number can sit beside a LAYA number.
13. **Research question or stated aim:** Can a model's pre-answer confidence be trained to match its probability of answering correctly from the current evidence state, and to move by the same amount as that probability when the evidence changes in amount or composition?
14. **Method and design:** For each problem, granular evidence states are constructed (subsets of its evidence pool, varying amount and composition). A fixed answering policy samples repeated answers per state; the graded fraction correct is the empirical success rate. SuffiCE fine-tunes the model's own next-token probability of choosing Answer over Seek to match that success rate, with soft-label binary cross-entropy.
15. **System or model described:** SuffiCE estimator over three Qwen models (4B to 27B) and Kimi K2.6.
16. **Dataset(s) used:** MIMIC and MedQA (clinical diagnosis) and MuSiQue (multi-hop QA).
17. **Dataset construction and labelling:** Established benchmarks used as supplied; evidence states constructed per problem by the authors. Detail beyond method sections not read.
18. **Evaluation split:** As reported in the sections read; split detail not read.
19. **Metrics and metric definitions:** Brier score and AUROC of the pre-answer confidence against empirical success; evidence-state calibration has two criteria: calibration (confidence equals average success at that confidence) and evidence sensitivity (a change in evidence moves confidence as much as it moves success).
20. **Threshold, abstention and decision rule:** Answer only when SuffiCE confidence is high; otherwise seek more evidence. The confidence is the model's own probability of Answer over Seek tokens, not a verbalized number or an added classifier.
21. **Headline results (as reported):** Across four models and three datasets SuffiCE improves calibration for every model and dataset, reducing Brier score by up to 60 percent and increasing AUROC by up to 0.16. An estimator trained on complete evidence alone falls short on every metric. Exact per-model values not read.
22. **Source of each headline result:** Abstract and introduction, as read 2026-12-03.
23. **Calibration results and method:** The central result: confidence trained across evidence states matches empirical success and responds to which evidence is present, not only how much. Complete-evidence-only training does not transfer to partial states.
24. **Abstention and selective prediction results:** Answering only when SuffiCE is confident gives fewer wrong answers than any baseline, as reported in the introduction; exact selective numbers not read.
25. **Evidence retrieval: method and results:** None. Evidence states are constructed subsets, not retrieved evidence; retrieval is the setting the decision serves, not a method evaluated.
26. **Key points relevant to LAYA:** (Shown, in its own domain) Calibration at a fixed, complete evidence state does not imply calibration at partial states, and sufficiency is model-relative: the same evidence state can be sufficient for one model and not another, measured by that model's own success rate. (Inference, labelled) For LAYA, an abstention threshold calibrated on full-evidence items may not hold on the retrieval-covered subset (64.3 percent of probe items carried headline evidence in the paper); an evidence-state audit would check whether LAYA confidence moves with evidence composition at fixed amount. Whether LAYA artifacts record per-state success rates is an audit question, not an assumption.
27. **Key points non-relevant but notable:** Calibration alone does not constrain the within-problem term: giving every state its problem's average success satisfies calibration while failing evidence sensitivity entirely. A single calibration number can therefore hide a complete failure to track evidence changes.
28. **Authors' stated conclusions:** Models can learn to judge, before answering, whether their current evidence is enough, when that judgment is trained across controlled evidence states (abstract and introduction).
29. **Limitations stated by the authors:** Not read in this pass.
30. **Limitations identified by the extractor:** Partial read; clinical and QA domains only, no verification task, no multimodal result; exact headline values not read, so no SuffiCE number is registered.
31. **Funding and conflicts of interest:** Not reported in the text read.
32. **Code, data and materials availability:** Not reported in the text read.
33. **Risk of bias and quality appraisal, by domain:** (a) Selection — Cannot tell on a partial read. (b) Missing data — Cannot tell. (c) Measurement — Low concerns: both calibration criteria are defined exactly and sufficiency is measured by repeated sampling, not asserted. (d) Leakage — Cannot tell. (e) Deviations — Not assessable.
34. **Overall quality judgement:** Cannot fully judge on a partial read. Supports use as a Background method note under RQ4 and RQ3 only.
35. **Comparability verdict:** No, not comparable.
36. **Comparability scoping note:** No LAYA benchmark, split or verdict task is used. Cited only as an RQ4/RQ3 method note on evidence-state calibration and model-relative sufficiency.
37. **Discrepancies and unresolved disagreements:** None in the text read. Board pass (chair, 2026-12-03): proponent case (the two-criterion definition separates calibration from evidence sensitivity, and complete-evidence-only training failing on every metric is direct evidence that fixed-state calibration does not transfer) against the skeptic case (text-only clinical and QA domains, partial read, no misinformation or multimodal task, and success-rate targets need repeated sampling LAYA may not have stored). Outcome: Background only, partial extraction declared, RQ4/RQ3 method note. No number from this paper is registered.
