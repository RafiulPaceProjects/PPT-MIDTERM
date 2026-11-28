# Extraction — TEPA: Revoking Stale Memories for Conflict-Robust Language Agents (protocol v1.1, §4.2)

1. **Study ID:** Zhou2026tepa
2. **Report ID and linked reports:** arXiv:2608.07429v1 (submitted 7 Aug 2026; v2 10 Aug 2026 noted, v1 read 2026-11-28).
3. **Authors:** Yan Zhou, Yue Ouyang, Kaiyang Zheng, Suncheng Xiang.
4. **Year:** 2026.
5. **Title:** TEPA: Revoking Stale Memories for Conflict-Robust Language Agents
6. **Venue and publication type:** arXiv preprint.
7. **DOI or arXiv ID and link:** arXiv:2608.07429; https://arxiv.org/abs/2608.07429v1
8. **Extractor and date:** swarm chair, 2026-11-28 (single extraction, dual extraction fallback declared per protocol §3.3/§4.1).
9. **Form version:** protocol v1.1 (2026-11-24)
10. **Extraction status:** Partial. Fields rest on the abstract as read; full text tables not read line by line.
11. **Eligibility confirmation:** Meets I1 (original method with its own results), I2 (RQ5 evidence retrieval and drift), I3 as background (no LAYA benchmark), I4 (arXiv, 2026), I5 (English), I6 (abstract retrieved; partial status declared).
12. **Paper role:** Background. Basis: language-agent memory benchmarks, not multimodal misinformation; no NewsCLIPpings, VERITE, or MMFakeBench result, so no number may sit beside a LAYA number.
13. **Research question or stated aim:** When the world changes, stale memories stay retrievable and pollute the prompt. Whether making validity an explicit, revocable state of memory prevents that pollution.
14. **Method and design:** TEPA represents observations as keyed precedents and revokes an active precedent when fresh evidence contradicts it under the same key, while preserving revoked history for audit. Compared against append-only and last-write-wins memory and a no-memory baseline.
15. **System or model described:** A revocable evidence-memory mechanism for language agents; retrieval draws only from currently valid precedents.
16. **Dataset(s) used:** Controlled hidden-regime drift, real file-backed executable drift, preference-update streams, and MemoryAgentBench (including SH-6k). No LAYA dataset.
17. **Dataset construction and labelling:** As reported by the authors and MemoryAgentBench; not extracted in detail.
18. **Evaluation split:** Per the paper's drift and benchmark settings; detail not extracted.
19. **Metrics and metric definitions:** Task scores under drift and reversal, as reported in the abstract.
20. **Threshold, abstention and decision rule:** No abstention rule. The decision rule is validity state: revoked precedents leave the retrieval set.
21. **Headline results (as reported):** In controlled drift over 50 seeds, append-only and last-write-wins memory both scored 0.210 during full reversal, below no memory at 0.309, while TEPA scored 0.950. The same pattern reproduced under real file execution (0.203, 0.298, 0.950). On clean MemoryAgentBench SH-6k, TEPA matches a strong last-write-wins cache (Abstract).
22. **Source of each headline result:** Abstract (read 2026-11-28).
23. **Calibration results and method:** None reported.
24. **Abstention and selective prediction results:** None reported.
25. **Evidence retrieval: method and results:** Central result: lifecycle revocation prevents stale active memory from remaining in the retrieval set after a reversal. Boundary tests on multi-hop and very long-context settings expose retrieval-chain and context-selection bottlenecks beyond fact-level validity tracking.
26. **Key points relevant to LAYA:** (Shown, in its own domain) Validity is a state that must be tracked explicitly; simply appending newer evidence, or keeping only the last write, can perform worse than using no memory at all once facts reverse. (Inference, labelled) For RQ5, a LAYA retrieval set that mixes superseded and current evidence without a validity tag carries the same named risk, even if the newest evidence is present.
27. **Key points non-relevant but notable:** Revoked history is preserved for audit rather than deleted, so validity tracking and provenance tracking are the same record.
28. **Authors' stated conclusions:** Lifecycle revocation is a core memory operation for agents that must falsify, audit, and later re-promote evolving knowledge (Abstract).
29. **Limitations stated by the authors:** Multi-hop and very long-context settings expose bottlenecks beyond fact-level validity tracking (Abstract).
30. **Limitations identified by the extractor:** Abstract-level read; no misinformation, image-text, or fact-checking evaluation; effect sizes are from synthetic and agent-memory settings whose transfer to retrieval for verification is unshown.
31. **Funding and conflicts of interest:** Not stated in the text read.
32. **Code, data and materials availability:** Not stated in the text read.
33. **Risk of bias and quality appraisal, by domain:** (a) Selection — Not assessable from the abstract. (b) Missing data — Not assessable. (c) Measurement — Some concerns: headline claims rest on the abstract in this extraction. (d) Leakage — Not assessable. (e) Deviations — Not assessable.
34. **Overall quality judgement:** Some concerns, driven by the partial read rather than the paper. Supports use as an RQ5 method prior only.
35. **Comparability verdict:** No, not comparable.
36. **Comparability scoping note:** No dataset, split, metric, or decision rule is shared with any LAYA result. Nothing from this paper may sit beside a LAYA number.
37. **Discrepancies and unresolved disagreements:** None in the text read. Board pass (chair, 2026-11-28): proponent case (validity as an explicit revocable state is a clean, auditable rule for evidence sets) against the skeptic case (agent-memory setting, no verification evaluation, abstract-level read, and the large 0.950 gap is on the authors' own drift construction). Outcome: Background only, partial extraction declared. Scoped rule recorded: a retrieval set for a LAYA claim must carry a validity state per item, or the set is treated as unscoped.
