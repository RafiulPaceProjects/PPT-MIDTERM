# Extraction — GRASP, query-adaptive graph retrieval with path sufficiency verification (protocol v1.1, §4.2)

1. **Study ID:** Xu2026grasp
2. **Report ID and linked reports:** arXiv:2611.19441v1 (abstract page read 2026-11-28; no other version known). v1 is the main source. Note: a different, unrelated paper also named GRASP (Graph Agentic Search over Propositions, arXiv:2605.16598) exists; it is not this study and the two must not be conflated.
3. **Authors:** Rui Xu, Le Wang, Tianyue Wang.
4. **Year:** 2026 (v1, submitted 14 Nov 2026).
5. **Title:** GRASP: Query-Adaptive Graph Retrieval framework with Cross-Attention Scoring and Path Sufficiency Verification for Question Answering
6. **Venue and publication type:** arXiv preprint, v1, posted before peer review (listed under cs.GR on the abstract page).
7. **DOI or arXiv ID and link:** arXiv:2611.19441; https://arxiv.org/abs/2611.19441
8. **Extractor and date:** swarm chair, 2026-11-28 (single extraction, dual extraction fallback declared per protocol §3.3/§4.1).
9. **Form version:** protocol v1.1 (2026-11-24)
10. **Extraction status:** Partial. Fields rest on the abstract only; benchmark names, splits and per-benchmark numbers were not in the text read.
11. **Eligibility confirmation:** Meets I1 (original system plus evaluation), I2 (RQ5 evidence retrieval and sufficiency), I3 as background (benchmarks not named in the text read, no LAYA benchmark), I4 (arXiv, 2026), I5 (English), I6 (abstract retrieved; full text not read in this pass, partial status declared).
12. **Paper role:** Background. Basis: graph retrieval for biomedical question answering; no NewsCLIPpings, VERITE, or MMFakeBench result, so no number may sit beside a LAYA number.
13. **Research question or stated aim:** Whether edge scoring, traversal termination and evidence sufficiency for graph-based retrieval can be decided jointly and adaptively during retrieval, instead of by fixed rules set in advance (Abstract).
14. **Method and design:** Three learned components act during traversal: a cross-attention scorer scores candidate edges against individual query tokens; a learned stopping gate decides traversal termination from the query, the traversal state and the hop depth; a sufficiency classifier evaluates the assembled path before generation and triggers re-retrieval when the evidence is predicted incomplete (Abstract).
15. **System or model described:** GRASP, a query-adaptive graph retrieval framework for retrieval-augmented generation over structured knowledge graphs. Model sizes and training detail not in the text read.
16. **Dataset(s) used:** Three biomedical question-answering benchmarks with different graph scales and answer lengths; the benchmarks are not named in the text read. No LAYA dataset.
17. **Dataset construction and labelling:** Not reported in the text read.
18. **Evaluation split:** Not reported in the text read.
19. **Metrics and metric definitions:** Retrieval and generation metrics (unnamed in the text read) plus an unsupported-claim rate for generated answers.
20. **Threshold, abstention and decision rule:** No verdict abstention. The sufficiency classifier is a pre-generation gate: a path judged insufficient triggers re-retrieval rather than an answer on incomplete evidence. The stopping gate is a learned termination rule for traversal depth.
21. **Headline results (as reported):** GRASP improves over the strongest learned baseline across the evaluated retrieval and generation metrics on all three benchmarks. The unsupported-claim rate falls by 8.9 to 13.2 percent across the three benchmarks (the abstract does not state whether this is a relative or percentage-point change), with the largest reduction on the benchmark with the longest generated answers. Retrieval gains are larger under higher candidate density. Ablations indicate the three components give complementary improvements (Abstract).
22. **Source of each headline result:** Abstract for all statements in field 21.
23. **Calibration results and method:** None reported in the text read.
24. **Abstention and selective prediction results:** None reported. The sufficiency gate in field 20 is an acquisition trigger, not an abstention rule.
25. **Evidence retrieval: method and results:** Retrieval is the subject of the paper: query-adaptive edge scoring, learned stopping, and a sufficiency check on the assembled path, with re-retrieval on insufficiency. Results as in field 21.
26. **Key points relevant to LAYA:** (Shown) A learned sufficiency judgement made on the assembled evidence, before the answer is produced, reduced unsupported claims in generation across three benchmarks (Abstract). (Inference, labelled) For RQ5, this separates two decisions LAYA work often merges: whether the evidence packet is sufficient (a retrieval-stage gate that can trigger more retrieval) and whether the verdict should be withheld (a decision-stage abstention). A sufficiency gate that triggers acquisition is a different intervention from raising an abstention threshold, and the two should be measured separately on frozen validation predictions.
27. **Key points non-relevant but notable:** Retrieval gains grow with candidate density, which suggests the adaptive components earn their cost mainly when the graph offers many plausible wrong edges, not on sparse graphs.
28. **Authors' stated conclusions:** Joint, query-adaptive decisions on scoring, stopping and sufficiency improve graph retrieval and reduce unsupported claims (Abstract).
29. **Limitations stated by the authors:** None in the text read.
30. **Limitations identified by the extractor:** Abstract-only read: benchmark names, splits, baselines and absolute numbers are unverified; the 8.9 to 13.2 figure is ambiguous between relative and absolute change; biomedical QA over knowledge graphs is far from LAYA web-evidence verification; the sufficiency classifier's own error rates are not reported in the text read.
31. **Funding and conflicts of interest:** Not stated in the text read.
32. **Code, data and materials availability:** Not stated in the text read.
33. **Risk of bias and quality appraisal, by domain:** (a) Selection — Not assessable from the abstract. (b) Missing data — Not assessable. (c) Measurement — Some concerns: headline change reported without absolute rates or an unambiguous unit. (d) Leakage — Not assessable. (e) Deviations — Not assessable.
34. **Overall quality judgement:** Some concerns, driven by the abstract-only read rather than by a known defect in the paper. Supports use as an RQ5 design prior only.
35. **Comparability verdict:** No, not comparable.
36. **Comparability scoping note:** No dataset, split, metric, or decision rule is shared with any LAYA result. Nothing from this paper may sit beside a LAYA number.
37. **Discrepancies and unresolved disagreements:** Name collision with the unrelated GRASP paper in field 2, recorded so the two are never merged. Board pass (chair, 2026-11-28): proponent case (sufficiency judged on the assembled path before generation, with re-retrieval as the response, is a clean retrieval-stage design that maps onto LAYA evidence packets) against the skeptic case (abstract-only evidence, unnamed benchmarks, ambiguous headline unit, different domain). Outcome: Background only, partial extraction declared. One scoped rule recorded: sufficiency of the evidence packet and abstention from the verdict are separate decisions and must be reported separately.
