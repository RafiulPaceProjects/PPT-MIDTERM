# Extraction — Knowing Why Not to Answer: Evaluating Diagnostic Abstention of Video Agents over Long Egocentric Recordings (protocol v1.1)

1. Study ID: Lee2026egodia
2. Report ID: arXiv:2612.27759v1 (submitted 17 Dec 2026).
3. Authors: Yuho Lee and 9 other authors (full author list not read in this run).
4. Year: 2026 (v1).
5. Title: Knowing Why Not to Answer: Evaluating Diagnostic Abstention of Video Agents over Long Egocentric Recordings
6. Venue: arXiv preprint (cs.CV, cs.AI).
7. Identifier: arXiv:2612.27759; https://arxiv.org/abs/2612.27759
8. Extractor: swarm chair, 2026-12-18 (single extraction, LLM-assisted; dual-extraction fallback declared per protocol sections 3.3 and 4.1).
9. Form version: protocol v1.1 (2026-11-24)
10. Status: Partial. Abstract and arXiv listing read in full; full text not read in this run. Numbers below are as reported in the abstract only.
11. Eligibility: I1 original benchmark with evaluation, I2 RQ3 abstention and selective prediction plus RQ5 evidence retrieval (post-retrieval query verification), I3 background only (see field 35), I4 arXiv 2026, I5 English, I6 abstract retrieved, full text not yet retrieved.
12. Role: Background. Basis: no LAYA benchmark, split, or decision rule is shared, so no number from it can sit beside a LAYA number.
13. Aim: Test whether video agents can not only refuse a question whose evidence is missing, but name why: which defect family makes the query unattested.
14. Method: EgoDIA benchmark over 211 long egocentric recordings (503 hours, Ego4D and EgoLife), 2,340 human-verified queries: 1,638 unattested queries in three defect families and seven categories, plus 702 paired attested queries. Defect diagnosis is scored separately from binary refusal. 14 video-agent and abstention methods on three shared multimodal LLM backbones, plus 19 standalone models.
15. System: EgoDIA benchmark; evaluated systems are video agents and abstention methods, names not read in this run.
16. Datasets: EgoDIA, built on Ego4D and EgoLife recordings; 2,340 queries as above.
17. Construction: Human-verified queries; unattested queries constructed in three defect families. Construction detail beyond the abstract not read.
18. Split: A held-out defect family is used for a transfer read; split sizes beyond the counts in field 21 are not stated in the abstract read.
19. Metrics: Diagnosis recall (fine-grained defect diagnosis), reported separately from binary refusal; false refusal behaviour under test-time thinking.
20. Decision rule: Binary refusal and defect diagnosis are scored as separate outputs; threshold detail not stated in the abstract read.
21. Headline results (as reported in the abstract): The best method reaches only 34.4 percent diagnosis recall averaged over the three backbones. Providing annotated evidence windows to memory agents yields minimal diagnostic gains. Test-time thinking mainly suppresses false refusals. Fine-tuning on EgoDIA raises diagnosis recall to 69.5 percent on seen defect types, with poor transfer to a held-out defect family.
22. Source: Abstract and arXiv listing for arXiv:2612.27759v1, read 2026-12-18.
23. Calibration: No calibration measure reported in the abstract read.
24. Abstention and selective prediction: Abstention is the object of study, split into binary refusal and named defect diagnosis. Coverage and risk at stated coverage levels are not reported in the abstract read.
25. Evidence retrieval: Annotated evidence windows given to memory agents yield minimal diagnostic gains; the authors point to post-retrieval query verification as a major bottleneck. Retrieval quality is not reported as a separate number in the abstract read.
26. Relevance to LAYA: (Method, not shown in LAYA) A binary abstain hides why the system stopped; naming the defect family (no evidence, contradictory evidence, degraded evidence) makes an abstention auditable, which is the same accounting question LAYA faces on low-evidence items. (Method) Evidence handed to the system did not fix diagnosis, which matches the LAYA caution that retrieval coverage alone does not settle an evidence claim; the step after retrieval, query verification against the evidence, is where the failure sits.
27. Notable non-relevant: Test-time thinking mainly suppresses false refusals rather than improving diagnosis, a reminder that a reasoning budget can move the refusal rate without moving the underlying judgement.
28. Authors' conclusions: Diagnostic abstention is far from solved (best 34.4 percent diagnosis recall); post-retrieval query verification is a major bottleneck; fine-tuning helps on seen defect types and transfers poorly to a held-out family.
29. Limitations stated by the authors: Poor transfer to a held-out defect family is reported by the authors as a result; no separate limitations section was read.
30. Limitations identified by the extractor: Abstract-only extraction; defect family definitions, per-method tables, and the diagnosis scoring rule were not read, so the 34.4 percent figure cannot be assessed in this run.
31. Funding and conflicts: None stated in the abstract read.
32. Code and data: None stated in the abstract read.
33. Risk of bias: (a) Selection — Some concerns: abstract-only extraction. (b) Missing data — High concern for this extraction: full text unread. (c) Measurement — Not assessed. (d) Leakage — Not assessed. (e) Deviations — Low concern: v1 only at extraction.
34. Overall quality: Not assessed beyond background use. Supports background use on diagnostic abstention and post-retrieval verification only.
35. Comparability verdict: No, not comparable.
36. Scoping note: No dataset, split, metric definition, or decision rule is shared with any LAYA read in the text read. No number from this paper enters numbers_registry.
37. Discrepancies and board pass: Board pass (chair, 2026-12-18): proponent case (a clean separation of refusal from diagnosis, a held-out defect family transfer read, and an evidence-window ablation that isolates the post-retrieval step) against the skeptic case (abstract-only in this run, egocentric video QA rather than multimodal misinformation, no LAYA dataset or split, diagnosis scoring rule unread). Outcome: Background only, no registry entry, no settled claim. Diagnostic abstention is recorded as a design lens only; it does not change any LAYA number or claim.
