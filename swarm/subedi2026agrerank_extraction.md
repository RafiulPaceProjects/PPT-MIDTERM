# Extraction — Consensus-Anchored Expansion for Noise-Resilient Re-ranking (protocol v1.1)

1. Study ID: Subedi2026agrerank
2. Report ID: arXiv:2612.27849v1 (submitted 17 Dec 2026).
3. Authors: Nischal Subedi, Cencheng Shen.
4. Year: 2026 (v1).
5. Title: Consensus-Anchored Expansion for Noise-Resilient Re-ranking
6. Venue: arXiv preprint (cs.IR, stat.ML). Abstract states this is an extended version of a paper published at SIGIR 2026, with a statistical supplement.
7. Identifier: arXiv:2612.27849; https://arxiv.org/abs/2612.27849v1
8. Extractor: swarm chair, 2026-12-18 (single extraction, LLM-assisted; dual-extraction fallback declared per protocol sections 3.3 and 4.1).
9. Form version: protocol v1.1 (2026-11-24)
10. Status: Partial. Abstract and submission metadata read in full from the arXiv page on 2026-12-18; full text not read in this run, so fields beyond the abstract are marked as not stated in the sections read.
11. Eligibility: I1 original work with own results, I2 RQ5 (retrieval role, agreement and drift), I3 background only (see field 35), I4 arXiv 2026, I5 English, I6 abstract retrieved; full text retrievable but not read this run.
12. Role: Background. Basis: the task is passage retrieval and re-ranking on TREC Deep Learning, not misinformation detection, and no result is on NewsCLIPpings, VERITE, or MMFakeBench, so no number from it can sit beside a LAYA number.
13. Aim: Show that relevant passages concentrate where a sparse and a dense retriever agree, and use only those consensus anchors for query expansion so expansion does not drift from the original intent.
14. Method: AgreRank identifies anchor documents scored highly by both retrievers, expands the query through those anchors, and applies geometric gating to suppress drift. The extended version adds a copula analysis: consensus seeding is a joint upper-tail event, its enrichment for relevance factors into two likelihood ratios and a ratio of class-conditional dependences, and selecting a candidate pool with one retriever attenuates the evidence that retriever carries inside the pool.
15. System: Sparse (BM25) and dense retrievers with the same retrieval and re-ranking models as the baselines, and a lightweight 33M-parameter cross-encoder, as reported in the abstract. No additional parameters or training.
16. Datasets: TREC Deep Learning 2021 and 2022, plus a diagnostic corpus named in the abstract. No LAYA benchmark is used.
17. Construction: Not stated in the sections read beyond the TREC and diagnostic corpora named in the abstract.
18. Split: Not stated in the sections read.
19. Metrics: nDCG@10, as reported in the abstract.
20. Decision rule: Anchors are admitted only on sparse-dense consensus in the joint upper tail; expansion is then geometrically gated against drift from the original query intent, as reported in the abstract.
21. Headline results (as reported in the abstract): On TREC Deep Learning 2021 and 2022, AgreRank improves over Dense+CE by 3.4 to 5.7 percent and over RRF+CE by 3.7 to 5.6 percent with the same models, reaching nDCG@10 of 0.706 and 0.627 with the 33M cross-encoder. Enrichment from consensus is weaker on TREC than on the diagnostic corpus, which the authors attribute to single-retriever pool selection attenuating that retriever's evidence, with a bound under the non-random missingness of TREC judgments.
22. Source: Abstract of arXiv:2612.27849v1, read 2026-12-18.
23. Calibration: No calibration measure reported in the sections read; the copula analysis is about agreement enrichment, not probability calibration.
24. Abstention and selective prediction: No abstention as such; geometric gating that suppresses drift is the nearest analogue, and single-retriever confidence is reported as unreliable.
25. Evidence retrieval: Central. Agreement between two retrievers with complementary failure modes is a stronger relevance signal than either alone, and expansion seeded from a single retriever, or from unagreed passages, is the drift risk the method is built to avoid.
26. Relevance to LAYA: (Inference, labelled) For LAYA evidence reads, a passage that only one retrieval route surfaces carries weaker support than a passage two independent routes agree on, and query expansion seeded from unagreed passages is a named drift risk. Consensus could be logged as a provenance field in a LAYA evidence read. No LAYA number is changed by this paper.
27. Notable non-relevant: The attenuation result cuts the other way as well: once a candidate pool is selected by one retriever, that retriever's scores inside the pool carry less evidence, so agreement measured inside a single-route pool is not the same quantity as agreement measured before pooling.
28. Authors' conclusions: More effective use of existing retrieval signals, through consensus anchoring and drift gating, is a practical alternative to model scaling, as reported in the abstract.
29. Limitations stated by the authors: The enrichment bound under non-random missingness of TREC judgments is stated in the abstract; other limitations are not stated in the sections read.
30. Limitations identified by the extractor: Abstract-only extraction this run; passage retrieval on TREC does not map directly to LAYA image-text verification; this is an extended version of an earlier SIGIR 2026 paper, so the new part is the statistical supplement, not the base method.
31. Funding and conflicts: Not stated in the sections read.
32. Code and data: Not stated in the sections read.
33. Risk of bias: (a) Selection — Some concerns: abstract-only read. (b) Missing data — Some concerns: full text not read, and TREC judgment missingness is non-random by the authors' own analysis. (c) Measurement — Low concern on the reported same-model comparisons as reported. (d) Leakage — Not assessable from the sections read. (e) Deviations — Extended version is declared as such in the abstract.
34. Overall quality: Some concerns, from the partial read. Supports background use on retrieval agreement and drift only.
35. Comparability verdict: No, not comparable.
36. Scoping note: No dataset, split, or metric is shared with any LAYA read. No number from this paper enters numbers_registry.
37. Discrepancies and board pass: Board pass (chair, 2026-12-18): proponent case (clean consensus signal with a formal enrichment analysis, same-model gains, and an honest attenuation result that limits its own claim) against the skeptic case (different task, abstract-only extraction, extended version of an earlier paper, no LAYA benchmark). Outcome: Background only, no registry entry, no settled claim. One scoped consequence is recorded: in a LAYA evidence read, single-route retrieval support and consensus support are different quantities and should not be pooled as one evidence count.
