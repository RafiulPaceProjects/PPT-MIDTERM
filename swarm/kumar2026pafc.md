# Extraction — Kumar2026pafc (protocol v1.1, §4.2)

1. **Study ID:** Kumar2026pafc
2. **Report ID and linked reports:** arXiv:2612.17649v1 (abstract page read 2026-12-14).
3. **Authors:** Gaurav Kumar, Akshay Agarwal, Jasabanta Patro.
4. **Year:** 2026.
5. **Title:** Relevance Is Not Admissibility: When Does Source Conditioning Help Web Fact Verification?
6. **Venue and publication type:** Preprint (arXiv); abstract page states Accepted for publication in the Findings of WSDM 2027.
7. **DOI or arXiv ID and link:** arXiv:2612.17649; https://arxiv.org/abs/2612.17649v1
8. **Extractor and date:** swarm chair, 2026-12-14 (single extraction, dual extraction fallback declared per protocol sections 3.3 and 4.1).
9. **Form version:** protocol v1.1 (2026-11-24)
10. **Extraction status:** Partial. Abstract only read; methods, tables, and limitations not read.
11. **Eligibility confirmation:** Meets I1 (original framework with own results), I2 through RQ5 (evidence retrieval, provenance, post-retrieval admissibility), I3 as background only (no LAYA benchmark result), I4 (2026), I5 (English), I6 (full text retrievable, abstract read this run).
12. **Paper role:** Background. Basis: no NewsCLIPpings, VERITE, or MMFakeBench result is reported in the abstract, so no number may sit beside a LAYA number.
13. **Research question or stated aim:** Whether describing retrieved evidence by source, provenance, and evidential role, beyond its claim-evidence relation, improves web fact verification, and when that source conditioning helps.
14. **Method and design:** Provenance-Aware Fact Checking (PA-FC) is a fixed-evidence framework: the retrieved set and its order are preserved, and each item gets one compact serialized line describing four dependent axes, F1 claim-evidence relation, F2 source family and leakage sensitivity, F3 a source-level trust prior derived from F2, and F4 item-level provenance and evidential-role cues combining F2 and F3 with visible item properties. Removing the line yields the matched evidence-only control. Information-group ablations and relation-controlled comparisons separate the source-conditioning effect from baseline and pipeline differences.
15. **System or model described:** PA-FC, evaluated with Qwen2.5-7B-Instruct and Llama-3.1-8B-Instruct.
16. **Dataset(s) used:** AVeriTeC, PubHealth, RAGuard, and LIAR-RAW, as named in the abstract.
17. **Dataset construction and labelling:** Not described in the abstract; all four are pre-existing datasets.
18. **Evaluation split:** Not reported in the abstract.
19. **Metrics and metric definitions:** Not named in the abstract beyond improvement over reference pipelines; definitions not given.
20. **Threshold, abstention and decision rule:** No abstention rule reported in the abstract. The decision-relevant point is admissibility: whether retrieved evidence is adequate to adjudicate a claim, distinct from its relevance rank.
21. **Headline results (as reported):** PA-FC improves over the corresponding reference pipelines across the four datasets and both models. Gains are concentrated in decisions involving mixed, insufficient, or partial support. In the relation-controlled comparison, the full four-axis description is strongest across all four datasets. No numeric effect sizes are given in the abstract.
22. **Source of each headline result:** Abstract, as read 2026-12-14.
23. **Calibration results and method:** None reported in the abstract. The F3 trust prior is a source-level prior, not a reported calibration result.
24. **Abstention and selective prediction results:** None reported in the abstract, though the gains concentrated in insufficient-support decisions are adjacent to abstention accounting.
25. **Evidence retrieval: method and results:** Retrieval itself is held fixed (set and order preserved); the intervention is post-retrieval description. Structured source, provenance, and evidential-role information adds value beyond the claim-evidence relation alone, per the abstract.
26. **Key points relevant to LAYA:** (Shown, in its own domain) Relevance rank is not evidence admissibility, and a matched fixed-evidence control can separate a provenance-description effect from pipeline differences. (Inference, labelled as such) This maps onto LAYA's retrieval strata and fact-check-exposure questions: a provenance line is a cheap, registered, validation-only candidate, and its leakage-sensitivity axis (F2) names a check LAYA's own evidence stream should pass before any such line is trusted. Transfer to LAYA's multimodal verdict task is an open question, not a result.
27. **Key points non-relevant but notable:** Source resolution, source diversity, and fact-check exposure are examined as moderators of when source conditioning helps, a framing usable beyond this framework.
28. **Authors' stated conclusions:** Structured source, provenance, and evidential-role information adds value beyond the claim-evidence relation alone, and baseline and pipeline differences must be separated from the effect of source conditioning (Abstract).
29. **Limitations stated by the authors:** Not stated in the abstract read.
30. **Limitations identified by the extractor:** Abstract-only read: no numeric effect sizes, splits, metrics, or per-dataset scores are unchecked in the body; F3 is derived from F2, so the four axes are dependent by construction and an ablation gain cannot be read as four independent signals.
31. **Funding and conflicts of interest:** Not reported in the abstract.
32. **Code, data and materials availability:** Not stated in the abstract read.
33. **Risk of bias and quality appraisal, by domain:** (a) Selection of the reported result — Cannot tell on an abstract-only read. (b) Missing data — Cannot tell. (c) Measurement — Some concerns: metrics not named in the abstract. (d) Leakage — Some concerns by design: F2 is a leakage-sensitivity description, but whether fact-check exposure in the evidence was controlled cannot be judged from the abstract. (e) Deviations — Not assessable.
34. **Overall quality judgement:** Cannot fully judge on an abstract-only read. Supports use as a Background note under RQ5 only.
35. **Comparability verdict:** No, not comparable.
36. **Comparability scoping note:** No LAYA benchmark is evaluated; its results belong to AVeriTeC, PubHealth, RAGuard, and LIAR-RAW and cannot sit beside any LAYA number.
37. **Discrepancies and unresolved disagreements:** None in the abstract. Board pass (chair, 2026-12-14): proponent case (a Dec 10 2026, RQ5-direct paper whose fixed-evidence matched control is exactly the design discipline LAYA's retrieval reads need, and whose relevance-versus-admissibility distinction sharpens the retrieval-strata reading) against the skeptic case (abstract-only read, no numeric effects, no LAYA benchmark, text web verification is not LAYA's multimodal verdict task, and the dependent F2-to-F3 construction means the axes are not independent evidence). Outcome: Background only, partial extraction declared, RQ5 provenance note. No LAYA claim is settled and no comparator number is recorded.
