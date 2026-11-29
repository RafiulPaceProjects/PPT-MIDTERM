# Extraction — Calibration and Risk-Budgeted Decisions with System One Models (protocol v1.1, §4.2)

1. **Study ID:** Messoudi2026riskbudget
2. **Report ID and linked reports:** arXiv:2610.19811v1 (HTML read 2026-11-29). Single report known.
3. **Authors:** Soundouss Messoudi, Youness Mansar.
4. **Year:** 2026.
5. **Title:** Calibration and Risk-Budgeted Decisions with System One Models
6. **Venue and publication type:** arXiv preprint, 2026.
7. **DOI or arXiv ID and link:** arXiv:2610.19811; https://arxiv.org/html/2610.19811v1
8. **Extractor and date:** swarm chair, 2026-11-29 (single extraction, dual extraction fallback declared per protocol §3.3/§4.1).
9. **Form version:** protocol v1.1 (2026-11-24)
10. **Extraction status:** Partial. Abstract, introduction, related work, problem formulation and the Learn Then Test certification method read; full results tables not read line by line.
11. **Eligibility confirmation:** Meets I1 (original evaluation with its own results), I2 (RQ1 typed decisions, RQ4 calibration, RQ3 selective prediction in its forced-action form), I3 as background (no LAYA benchmark), I4 (arXiv, 2026), I5 (English), I6 (full text retrievable, read in part and declared).
12. **Paper role:** Background. Basis: moderation, safety and reranking datasets, not NewsCLIPpings, VERITE, or MMFakeBench, so no number may sit beside a LAYA number.
13. **Research question or stated aim:** In fully automated settings where abstention is not available, can a System One score be turned into an action policy whose false omission risk is certified at a stated budget, instead of trusting the claimed calibration of the score?
14. **Method and design:** A frozen scorer is thresholded into a utility action and a conservative fallback action. Thresholds are selected by three policies (naive, empirical, and Learn Then Test with a fixed-order binomial certification on a separate calibration sample) and compared across six datasets, general System One models, task baselines, and a local open-weights fine-tuned System One model. Non-deployment is an allowed outcome when no threshold certifies.
15. **System or model described:** System One decision scores (Jev class) plus a local fine-tuned open-weights variant; the contribution is the threshold certification layer, not a new scorer.
16. **Dataset(s) used:** Six datasets covering moderation, safety and reranking, including WildGuard and ATBench as named foundations; full list not read in this pass.
17. **Dataset construction and labelling:** Established benchmarks; not read in detail in this pass.
18. **Evaluation split:** Threshold family fixed independently of the calibration sample; calibration and test roles are separated by design, which is the point of the method.
19. **Metrics and metric definitions:** False Omission Rate, the probability of a positive label inside the subset assigned the utility action; the size of that subset as the utility measure; observed excess risk against the stated budget.
20. **Threshold, abstention and decision rule:** No abstention: uncertain cases take the conservative fallback (block or retain). A threshold is used only if Learn Then Test certifies it at the stated risk budget and error level; otherwise the policy returns non-deployment.
21. **Headline results (as reported):** Naive baselines for threshold selection exceed the target risk in roughly half of settings with defined test risk, compared with 7.8% for Learn Then Test. Relying on a probability-like interface is therefore insufficient for deployment decisions, and risk-budgeted selection trades useful action against observed error in a controlled way.
22. **Source of each headline result:** Abstract and Sections 1 to 4 as read on the arXiv HTML page, 2026-11-29.
23. **Calibration results and method:** Central negative result: training-time calibration claims do not guarantee test-time calibration across downstream distributions, so an exact-calibration argument for a threshold bound does not hold in practice.
24. **Abstention and selective prediction results:** Abstention is replaced by a fallback action by design; the paper is evidence that the abstain-or-act choice has a third, certifiable form worth naming separately in any accounting.
25. **Evidence retrieval: method and results:** One task family is reranking (discard or retain a retrieved document), where a false omission permanently discards evidence; no retrieval quality result in the LAYA sense is reported in the text read.
26. **Key points relevant to LAYA:** (Shown, in its own setting) A threshold picked by a naive or purely empirical rule breaks its risk budget about half the time, while a certified rule breaks it in 7.8% of settings. (Inference, labelled) For RQ3 and RQ4, a LAYA abstention or fallback threshold should be certified on a separate calibration split at a stated budget, with non-deployment named as a possible outcome, rather than read off the same split it is scored on.
27. **Key points non-relevant but notable:** The risk is defined inside the acted-on subset, not over all items, which changes what a budget means; pooled error rates would hide exactly the failures this design targets.
28. **Authors' stated conclusions:** Safe deployment of automated System One decisions needs task-specific validation and rigorous risk budgeting, not assumed universal calibration.
29. **Limitations stated by the authors:** Not read in this pass.
30. **Limitations identified by the extractor:** Partial read; binary tasks only; the guarantee rests on an independent and identically distributed calibration sample, which drift can break; no LAYA benchmark and no multimodal verdict task.
31. **Funding and conflicts of interest:** Not reported in the text read.
32. **Code, data and materials availability:** Not reported in the text read.
33. **Risk of bias and quality appraisal, by domain:** (a) Selection — Some concerns: partial read, datasets chosen by the authors. (b) Missing data — Cannot tell. (c) Measurement — Low concerns: risk, utility and the certification procedure are defined formally with a stated theorem. (d) Leakage — Low concerns in the text read: split separation is the method itself. (e) Deviations — Some concerns: partial read.
34. **Overall quality judgement:** Some concerns for its own claims; usable as an RQ3 and RQ4 design prior.
35. **Comparability verdict:** No, not comparable.
36. **Comparability scoping note:** No dataset, split, metric set, or decision rule is shared with any LAYA result. Nothing from this paper may sit beside a LAYA number.
37. **Discrepancies and unresolved disagreements:** None found in the text read. Board pass (chair, 2026-11-29): proponent case (the naive-versus-certified contrast is large, formal, and directly about how thresholds earn trust) against the skeptic case (partial read, binary non-multimodal tasks, guarantee depends on a distribution assumption that drift breaks). Outcome: Background only, partial extraction declared. Scoped rule recorded: a fallback or abstention threshold is certified on a separate split at a stated budget before it is quoted, and non-deployment is a named outcome, not a failure to report.
