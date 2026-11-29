# Extraction — Beyond Retrieval Failure: Understanding Why LLMs Miss Evidence in Multi-Hop RAG (protocol v1.1, §4.2)

1. **Study ID:** Wei2026executionrag
2. **Report ID and linked reports:** arXiv:2610.21184 (HTML read 2026-11-28; DAI 2026 conference version; no other report linked).
3. **Authors:** Jiaqi Wei, Wenxuan Huang, Chengdong Xu, Xiang Zhang, Wanli Ouyang.
4. **Year:** 2026.
5. **Title:** Beyond Retrieval Failure: Understanding Why LLMs Miss Evidence in Multi-Hop RAG.
6. **Venue and publication type:** DAI 2026 (Eighth International Conference on Distributed Artificial Intelligence), arXiv preprint.
7. **DOI or arXiv ID and link:** arXiv:2610.21184; https://arxiv.org/html/2610.21184
8. **Extractor and date:** swarm chair, 2026-11-28 (single extraction, dual extraction fallback declared per protocol §3.3/§4.1).
9. **Form version:** protocol v1.1 (2026-11-24)
10. **Extraction status:** Partial. Abstract, introduction, problem setup and method read in full; results sections beyond the abstract counts not read line by line.
11. **Eligibility confirmation:** Meets I1 (original method and diagnostic with its own results), I2 (RQ5 evidence retrieval: separating retrieval failure from search guidance failure), I3 as background (no LAYA benchmark), I4 (2026), I5 (English), I6 (full text retrieved).
12. **Paper role:** Background. Basis: text-only multi-hop question answering on MuSiQue; no NewsCLIPpings, VERITE, or MMFakeBench result, so no number may sit beside a LAYA number.
13. **Research question or stated aim:** When a wrong answer lacks a required passage, how much of that apparent retrieval failure is the retriever being unable to reach the passage, and how much is search drift, where the search stops tracking an unanswered sub-question?
14. **Method and design:** Controlled intervention holding retriever, corpus and generation model fixed. ExecutionRAG adds a training-free requirement register: open sub-questions with status (pending, active, resolved, retired), an evidence note, and supporting passages. An entry retires only on explicit contradiction; the agent answers only when no entry remains open. Because retrieval access is unchanged, every gold passage the register recovers certifies that passage was reachable by the original retriever.
15. **System or model described:** ExecutionRAG, a requirement-register wrapper around an agentic RAG baseline; retrievers all-MiniLM-L6-v2 and Qwen3-Embedding-0.6B.
16. **Dataset(s) used:** MuSiQue, 1,000 questions. No LAYA dataset.
17. **Dataset construction and labelling:** Gold supporting passages from MuSiQue define the required evidence per question.
18. **Evaluation split:** The 1,000-question MuSiQue evaluation set as reported.
19. **Metrics and metric definitions:** Count and share of wrong answers with unretrieved required evidence; failure-category counts (missing evidence, premature resolution, abstention).
20. **Threshold, abstention and decision rule:** Answer only after no register entry remains open, or return a bounded partial answer at budget end. Abstentions are counted as a failure category that can rise as missing-evidence failures fall.
21. **Headline results (as reported):** Wrong answers with unretrieved required evidence fell from 382 to 234 (all-MiniLM-L6-v2) and from 383 to 274 (Qwen3-Embedding-0.6B), that is 69% to 44% and 66% to 48% of each system's wrong answers. Total error fell by much less, because premature resolutions and abstentions increased as missing-evidence failures decreased (Abstract; Sections 1 and 2).
22. **Source of each headline result:** Abstract and Sections 1 to 3, as read 2026-11-28.
23. **Calibration results and method:** None reported.
24. **Abstention and selective prediction results:** Abstention is tracked as a shifting failure category, not as a selective-prediction score; no coverage or AURC result extracted.
25. **Evidence retrieval: method and results:** Central distinction: unreachable evidence (no query would return it) versus unasked evidence (a query would have returned it, but search drift meant it was never issued). Search drift was the dominant category, 66 to 69% of wrong answers, rising from 62% at two hops to 81% at four hops.
26. **Key points relevant to LAYA:** (Shown, in its own domain) A missing-evidence count conflates two causes with different fixes, and recovering evidence moves the bottleneck to verifying that retrieved evidence is sufficient rather than reducing total error proportionally. (Inference, labelled) For RQ5, a LAYA evidence-arm failure audit should split missing evidence into never-retrievable versus never-requested before blaming the retriever, and should expect premature resolution to rise when retrieval improves.
27. **Key points non-relevant but notable:** The register's resolved entries can be checked against gold passages after the run, turning a control structure into a measurement instrument for premature resolution.
28. **Authors' stated conclusions:** The remaining bottleneck after search guidance is fixed is verifying that retrieved evidence is sufficient (Abstract).
29. **Limitations stated by the authors:** Aggregate reductions do not identify which individual baseline failures were converted, because the two systems can fail on different questions; failing to recover a passage proves nothing about reachability (Section 2.2, as read).
30. **Limitations identified by the extractor:** Partial read; text-only QA with gold passages available, unlike per-item image-caption verification; no misinformation task.
31. **Funding and conflicts of interest:** Not stated in the text read.
32. **Code, data and materials availability:** Not stated in the text read.
33. **Risk of bias and quality appraisal, by domain:** (a) Selection — Low concerns for its own question: retriever, corpus and model held fixed. (b) Missing data — Not assessable from the partial read. (c) Measurement — Low concerns: reachability is certified per recovered passage, and the authors state the aggregate caveat themselves. (d) Leakage — Not assessable. (e) Deviations — Not assessable.
34. **Overall quality judgement:** Low to some concerns for its own domain, driven by the partial read. Supports use as an RQ5 method prior only.
35. **Comparability verdict:** No, not comparable.
36. **Comparability scoping note:** No dataset, split, metric, or decision rule is shared with any LAYA result. Nothing from this paper may sit beside a LAYA number.
37. **Discrepancies and unresolved disagreements:** None in the text read. Board pass (chair, 2026-11-28): proponent case (the unreachable versus unasked split is a clean, certified diagnostic that a plain missing-evidence count cannot give) against the skeptic case (text QA, gold passages, partial read, no verification task). Outcome: Background only, partial extraction declared. Scoped rule recorded: before a LAYA evidence failure is attributed to the retriever, split it into never-retrievable versus never-requested, and report premature resolutions alongside any retrieval improvement.
