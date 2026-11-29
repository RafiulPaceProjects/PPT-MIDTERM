# Extraction — PEARL: Prediction Error-Adaptive Regularized Learning for Selective Forgetting under Partial Preference Drift (protocol v1.1, §4.2)

1. **Study ID:** Gangadharaiah2026pearl
2. **Report ID and linked reports:** arXiv:2611.05842 (abstract page read 2026-11-28; no other report linked).
3. **Authors:** Rashmi Gangadharaiah, Balakrishnan Narayanaswamy.
4. **Year:** 2026.
5. **Title:** PEARL: Prediction Error-Adaptive Regularized Learning for Selective Forgetting under Partial Preference Drift.
6. **Venue and publication type:** arXiv preprint (cs.LG), submitted 4 Nov 2026.
7. **DOI or arXiv ID and link:** arXiv:2611.05842; https://arxiv.org/abs/2611.05842
8. **Extractor and date:** swarm chair, 2026-11-28 (single extraction, dual extraction fallback declared per protocol §3.3/§4.1).
9. **Form version:** protocol v1.1 (2026-11-24)
10. **Extraction status:** Partial. Abstract read in full; body not read line by line.
11. **Eligibility confirmation:** Meets I1 (original method with its own results and proofs), I2 (RQ4 calibration under drift and RQ5-adjacent evidence drift: confidence becomes stale as preferences shift), I3 as background (no LAYA benchmark), I4 (2026), I5 (English), I6 (full text retrievable).
12. **Paper role:** Background. Basis: personalized LLM response selection on a benchmark the authors also call PRISM; no NewsCLIPpings, VERITE, or MMFakeBench result, so no number may sit beside a LAYA number.
13. **Research question or stated aim:** When preferences drift only partially, can a learner forget selectively along the directions where its predictions went wrong, instead of forgetting uniformly and discarding still-valid confidence?
14. **Method and design:** PEARL reverses the Gram-matrix update along feature directions where predictions are surprisingly wrong, leaving confidence intact elsewhere. Proofs: any non-adaptive policy suffers linear regret after a shift; no fixed exploration rate is low-regret in both stationary and shifted regimes; PEARL regret scales with the number of shifted users, not the total population.
15. **System or model described:** PEARL, a roughly 100K-parameter MLP selection policy, CPU milliseconds, base LLM weights frozen, works with API-based models.
16. **Dataset(s) used:** PRISM personalized LLM response selection benchmark, 1,500 users, 21 LLMs. Note: this PRISM is a benchmark name in this paper and is unrelated to the PRISM framework of Swarup2026prism; the two must never be conflated.
17. **Dataset construction and labelling:** As reported in the abstract; not extracted in detail from the partial read.
18. **Evaluation split:** Not stated in the abstract as read.
19. **Metrics and metric definitions:** Selection accuracy points against baselines; regret bounds.
20. **Threshold, abstention and decision rule:** No abstention rule; the decision is which response to select, with confidence directed by selective forgetting.
21. **Headline results (as reported):** PEARL beats greedy by +4.0 points and the best neural bandit baseline by +2.5 points (p<0.001), is on par with greedy when preferences are stable, and beats sliding-window and discounted approaches by 3 to 10 points (Abstract).
22. **Source of each headline result:** Abstract, as read 2026-11-28.
23. **Calibration results and method:** Framing only: RLHF reward models can become miscalibrated as preferences drift. No ECE or temperature result extracted.
24. **Abstention and selective prediction results:** None. Selective here means selective forgetting, not selective prediction.
25. **Evidence retrieval: method and results:** None.
26. **Key points relevant to LAYA:** (Shown, in its own domain) Drift is usually partial, and uniform forgetting wastes still-valid confidence; directing forgetting by prediction error localises the damage. (Inference, labelled) For RQ4, a LAYA calibration repair under drift should be tested slice-locally first: refit only where error concentrates, and report what a uniform refit would have discarded.
27. **Key points non-relevant but notable:** The impossibility result for any fixed exploration rate across stationary and shifted regimes is a clean statement that one static operating policy cannot serve both regimes.
28. **Authors' stated conclusions:** Selective forgetting outperforms uniform forgetting under partial preference drift (Abstract).
29. **Limitations stated by the authors:** None extracted from the partial read.
30. **Limitations identified by the extractor:** Partial (abstract-only) read; bandit response selection, not verification; no misinformation task; benchmark-name collision with Swarup2026prism.
31. **Funding and conflicts of interest:** Not stated in the text read.
32. **Code, data and materials availability:** Not stated in the text read.
33. **Risk of bias and quality appraisal, by domain:** (a) Selection — Not assessable from partial read. (b) Missing data — Not assessable. (c) Measurement — Some concerns: headline points are abstract-reported without split detail in the read. (d) Leakage — Not assessable. (e) Deviations — Not assessable.
34. **Overall quality judgement:** Some concerns for its own domain, driven by the partial read. Supports use as an RQ4 drift prior only.
35. **Comparability verdict:** No, not comparable.
36. **Comparability scoping note:** No dataset, split, metric, or decision rule is shared with any LAYA result. Nothing from this paper may sit beside a LAYA number.
37. **Discrepancies and unresolved disagreements:** Naming warning recorded: this paper's PRISM is a benchmark; Swarup2026prism's PRISM is a post-prediction framework. Board pass (chair, 2026-11-28): proponent case (partial drift plus error-directed forgetting is the right shape for calibration repair) against the skeptic case (abstract-only, bandits, no verification task). Outcome: Background only, partial extraction declared. Scoped rule recorded: under drift, test a slice-local calibration repair before a uniform refit, and report what the uniform refit discards.
