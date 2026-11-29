# Extraction — TASK Memory: Beyond Text-Only Memory with Activation Steering and Knowledge Editing against Memory Hallucination (protocol v1.1, §4.2)

1. **Study ID:** Zhao2026taskmemory
2. **Report ID and linked reports:** arXiv:2611.34762v1 (abstract page read in full, 2026-11-28; HTML introduction read in part). Single report known; a secondary blog summary exists and was not used as a source for any figure.
3. **Authors:** Jinkun Zhao, Wenjun Wu.
4. **Year:** 2026.
5. **Title:** TASK Memory: Beyond Text-Only Memory with Activation Steering and Knowledge Editing against Memory Hallucination.
6. **Venue and publication type:** arXiv preprint (cs.AI), submitted 25 Nov 2026.
7. **DOI or arXiv ID and link:** arXiv:2611.34762; https://arxiv.org/abs/2611.34762v1
8. **Extractor and date:** swarm chair, 2026-11-28 (single extraction, dual extraction fallback declared per protocol §3.3/§4.1).
9. **Form version:** protocol v1.1 (2026-11-24)
10. **Extraction status:** Partial. Abstract read in full and introduction read in part; body not read line by line.
11. **Eligibility confirmation:** Meets I1 (original method and evaluation), I2 (RQ5 evidence use and drift: retrieved evidence can be present yet unused, misapplied, or superseded), I3 as background (no LAYA benchmark), I4 (2026), I5 (English), I6 (full text retrievable).
12. **Paper role:** Background. Basis: LLM agent memory on question answering and knowledge editing benchmarks; no NewsCLIPpings, VERITE, or MMFakeBench result, so no number may sit beside a LAYA number.
13. **Research question or stated aim:** Why do LLM agents give answers that contradict a correct memory that was retrieved and placed in the prompt, and can a memory that acts inside the model, not only as text, reduce that failure?
14. **Method and design:** The authors name the failure use-time memory hallucination and separate three forms across five open models: memory-ignoring, memory-misapplying, and version confusion. They then propose TASK memory, where each memory combines a text note, a removable knowledge edit that supplies an in-model address through its subject key, and a pair of content-free activation steering vectors that decide per query whether the model adopts the memory or keeps its own answer. Evaluation is on frozen models under a pre-registered, test-once protocol, as reported.
15. **System or model described:** TASK memory over five open models; ten model-dataset cells reported for the headline reduction.
16. **Dataset(s) used:** CounterFact named for the neighbour misuse composite; a 300-memory library compared against BM25 RAG, scaled to 3,000 memories; MQuAKE named for multi-hop accuracy. Full dataset list not extracted from the partial read.
17. **Dataset construction and labelling:** Established benchmarks used as supplied; not read beyond the abstract and introduction in this pass.
18. **Evaluation split:** Pre-registered, test-once protocol on frozen models, as reported in the abstract; split detail not read in this pass.
19. **Metrics and metric definitions:** Rates of the three hallucination forms; neighbour misuse composite on CounterFact; multi-hop accuracy on MQuAKE.
20. **Threshold, abstention and decision rule:** No abstention rule. The steering pair is the decision rule for whether a memory is adopted on a given query.
21. **Headline results (as reported):** Memory-ignoring in up to 46% of queries; memory-misapplying in up to 24%, and up to 49% when retrieval is combined with weight editing; version confusion in 53% of answers about revised facts when both versions remain stored. TASK reduces memory-ignoring to at most 1.5% in all ten model-dataset cells and cuts neighbour misuse from 39.2% to 7.5% on CounterFact (Abstract).
22. **Source of each headline result:** Abstract, as read 2026-11-28.
23. **Calibration results and method:** None.
24. **Abstention and selective prediction results:** None.
25. **Evidence retrieval: method and results:** Retrieval is the setting, not the contribution: the correct memory is retrieved and in the prompt, and the failure happens at use time. A 300-memory TASK library is reported to beat BM25 RAG by 16.4 points, holding at 3,000 memories (secondary summary of the abstract; treated as abstract-reported).
26. **Key points relevant to LAYA:** (Shown, in its own domain) Evidence present in the packet is not evidence used: a system can retrieve correctly and still answer from stale parametric knowledge, apply the evidence to the wrong entity, or assert a superseded version when old and new both sit in storage. (Inference, labelled) For RQ5, a LAYA evidence audit should score use, not only retrieval: name which packet item the verdict rests on, and treat version confusion, where superseded and current evidence coexist in the packet, as a separate failure class.
27. **Key points non-relevant but notable:** The proposed fix acts inside the model through edits and steering vectors; it is not a pipeline or prompting technique LAYA could adopt without changing the system under study.
28. **Authors' stated conclusions:** Use-time memory hallucination comes from conflict between parametric knowledge and external memory, and a memory combining text, a knowledge edit, and steering reduces it sharply under their protocol (Abstract).
29. **Limitations stated by the authors:** None extracted from the partial read.
30. **Limitations identified by the extractor:** Partial read; v1 preprint from one author pair with no independent replication; agent memory and knowledge editing, not misinformation verification; the intervention is not transferable to a frozen detector pipeline.
31. **Funding and conflicts of interest:** Not stated in the text read.
32. **Code, data and materials availability:** Not stated in the text read.
33. **Risk of bias and quality appraisal, by domain:** (a) Selection — Not assessable from partial read. (b) Missing data — Not assessable. (c) Measurement — Some concerns: headline rates are up-to figures across models, so they are worst-case, not typical rates. (d) Leakage — The pre-registered test-once claim is a strength as reported, not verified in this pass. (e) Deviations — Not assessable.
34. **Overall quality judgement:** Some concerns for transfer, driven by the partial read. Supports use as an RQ5 evidence-use prior only.
35. **Comparability verdict:** No, not comparable.
36. **Comparability scoping note:** No dataset, split, metric, or decision rule is shared with any LAYA result. Nothing from this paper may sit beside a LAYA number. Distinct from Poikarayil2026obsolete, which studies obsolete facts in agent memory on MemoryAgentBench; this paper studies parametric versus external memory conflict and proposes an in-model intervention. The two must not be merged.
37. **Discrepancies and unresolved disagreements:** Board pass (chair, 2026-11-28): proponent case (the three-form split gives LAYA a sharper evidence-use audit vocabulary, and version confusion names a real packet risk) against the skeptic case (abstract-led read, up-to rates, in-model fix not transferable, no verification task). Outcome: Background only, partial extraction declared. Scoped rule recorded: audit evidence use, not only retrieval, and score version confusion as its own failure class when superseded and current evidence coexist.
