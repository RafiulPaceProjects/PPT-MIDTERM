# Extraction — When Local Semantics Disagree: Learning to Detect Fake News through Weakly Supervised Cross-Modal Reasoning (protocol v1.1)

1. Study ID: Wang2026dmil
2. Report ID: arXiv:2611.28711v1 (submitted 21 Nov 2026, announced 24 Nov 2026). No linked reports found.
3. Authors: Zeheng Wang, Hao Zhang, Yige Wang, Xi Xiao, Hao Xu.
4. Year: 2026.
5. Title: When Local Semantics Disagree: Learning to Detect Fake News through Weakly Supervised Cross-Modal Reasoning
6. Venue: arXiv preprint, posted before peer review.
7. arXiv:2611.28711. Code availability not stated in the sections read.
8. Extractor: swarm chair, 2026-12-01 (single extraction, LLM-assisted; dual-extraction fallback declared).
9. Form version: protocol v1.1 (2026-11-24)
10. Status: Partial. Abstract and reference list read via mlsanity and search-surfaced pages; full method, datasets, splits and results tables not read.
11. Eligibility: I1 original system and evaluation, I2 RQ1/RQ5-adjacent (cross-modal inconsistency modelling, retrieval-augmented routing), I3 background only until the benchmarks, splits and metrics are read in full text, I4 arXiv 2026, I5 English, I6 full text retrievable, read in part and declared.
12. Role: Background. No LAYA benchmark result extracted; the abstract names no benchmark, so no comparator claim is settled by this pass.
13. Aim: Detect multimodal fake news from local cross-modal inconsistencies (sentiment-scene mismatch, object-level manipulation, semantic dissonance) that coarse global image-text similarity misses, while weighting inconsistencies differently by domain.
14. Method: DMIL, a dual-branch multiple instance learning framework. Each article is a bag of visual and textual instances. An embedding-space branch aggregates global semantics via expert-guided modality fusion; an instance-space branch models cross-modal inconsistencies across local-to-global granularities. A retrieval-augmented, domain-adaptive router contextualises inconsistencies using retrieved domain exemplars and fuses multi-level cues.
15. System: DMIL as above; backbone and comparator systems not read in this pass (reference list includes BERT, MAE, AltCLIP and prior fake-news systems including MDFEND).
16. Datasets: "Public misinformation benchmarks" per the abstract; names not read in this pass. No evidence in the sections read that NewsCLIPpings, VERITE or MMFakeBench was used.
17. Construction: Not read in this pass.
18. Split: Not read in this pass.
19. Metrics: Not read in this pass.
20. Decision rule: Weakly supervised bag-level classification via the two branches and the router; exact aggregation and threshold not read.
21. Headline results (as read): Abstract claims "competitive state-of-the-art performance" and "strong discriminative capability against fake news across different domains". No number is extracted, because the abstract reports none.
22. Source: Abstract and reference list as surfaced on mlsanity (arXiv abstract mirror), read 2026-12-01.
23. Calibration: None reported in the sections read.
24. Abstention: None reported in the sections read.
25. Evidence retrieval: Retrieval is used inside the model: the router retrieves domain exemplars to contextualise inconsistencies. Retrieval quality is not reported separately in the sections read.
26. Relevance to LAYA: (Shown, in its own setting) Local, uneven cross-modal inconsistency, weighted by domain, is treated as the signal global similarity misses. (Inference, labelled) This is the same family as LAYA's out-of-context setting, where the mismatch is local to a pairing rather than a global fake/real style; a full-text read is needed before any DMIL number could be lined up against a LAYA split, and none is recorded here.
27. Notable non-relevant: Weak supervision framing (article as a bag of instances) removes the need for instance-level inconsistency labels, which most inconsistency datasets do not provide.
28. Authors' conclusions: DMIL achieves competitive state-of-the-art performance across domains (abstract).
29. Limitations stated by authors: Not read in this pass.
30. Extractor limitations: Partial read; datasets, splits, metrics, results tables and limitations not extracted. The SOTA wording in the abstract is unaccompanied by numbers in the sections read and is not recorded as a comparator claim.
31. Funding and conflicts: Not reported in the sections read.
32. Availability: Not stated in the sections read.
33. Risk of bias: (a) Selection, cannot tell from a partial read. (b) Missing data, cannot tell. (c) Measurement, some concerns: benchmark names and metric definitions not yet read. (d) Leakage, cannot tell: the retrieval router's exemplar source is not described in the sections read, so whether exemplars can overlap evaluation items is unchecked. (e) Deviations, cannot tell.
34. Overall: Some concerns, mainly from the partial read.
35. Comparability verdict: No, not comparable on this pass.
36. Scoping note: No DMIL number may sit beside a LAYA number until a full-text read names the dataset, split, metric and decision rule field by field.
37. Discrepancies: None found in the sections read. Board pass (chair, 2026-12-01): proponent (local inconsistency plus a domain router is directly on LAYA's problem family and the weakly supervised framing is new to the sources set) against skeptic (abstract-only read, SOTA claimed with no number, benchmarks unnamed, retrieval exemplar provenance unchecked). Outcome: Background confirmed; no DMIL number recorded as a LAYA comparator; full-text read is the follow-up if DMIL is ever cited beside LAYA.
