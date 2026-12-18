# Extraction — EvidentialRAG: Quantifying and Mitigating Information Conflict in Multi-Source Retrieval-Augmented Generation via Evidential Deep Learning (protocol v1.1)

1. Study ID: Hossain2026evidentialrag
2. Report ID: arXiv html 2607.10491 (as served); journal named on the page as Expert Systems with Applications. No linked reports found.
3. Authors: S M Asif Hossain, Ruksat Khan Shayoni, M. F. Mridha.
4. Year: 2026.
5. Title: EvidentialRAG: Quantifying and Mitigating Information Conflict in Multi-Source Retrieval-Augmented Generation via Evidential Deep Learning
6. Venue: Expert Systems with Applications (as stated on the arXiv html page); arXiv html read.
7. Identifier as served: arxiv.org/html/2607.10491; code not read in this pass.
8. Extractor: swarm chair, 2026-12-18 (single extraction, LLM-assisted; dual-extraction fallback declared).
9. Form version: protocol v1.1 (2026-11-24)
10. Status: Partial. Abstract and introduction read in full via the arXiv html page; full method, results tables and limitations not read.
11. Eligibility: I1 original system and evaluation, I2 RQ3 abstention, RQ4 calibration, RQ5 evidence retrieval, I3 background only (no LAYA benchmark), I4 2026, I5 English, I6 full text retrievable, read in part and declared.
12. Role: Background. No LAYA benchmark result.
13. Aim: Represent retrieved passages as uncertain evidence, preserve disagreement between sources as epistemic uncertainty instead of normalising it away, and route generation by that uncertainty.
14. Method: A lightweight evaluator extracts candidate claims from each retrieved chunk and maps chunk support to Dirichlet evidence; a conflict-preserving Dempster-Shafer fusion rule transfers unresolved conflict into global uncertainty; the generator is routed to direct answering, conflict-aware answering, or abstention by the fused uncertainty score.
15. System: EvidentialRAG (prompt-based evidential extraction, no fine-tuning of the main generator, per the introduction).
16. Datasets: CRAG, ConflictQA, MuSiQue (abstract).
17. Construction: Established benchmarks, as named in the abstract.
18. Split: Not stated in the sections read.
19. Metrics: Hallucination rate, conflict resolution, expected calibration error, answer quality against Naive RAG, Self-RAG and Corrective RAG (abstract and contributions).
20. Decision rule: Three-way routing by fused epistemic uncertainty: answer directly, answer with conflict explained, or abstain.
21. Headline results (as read): On the CRAG ambiguous subset, hallucination falls from 45.3% for Corrective RAG to a human-calibrated estimate of 34.8%, conflict resolution rises from 35.2% to 51.2%, and expected calibration error improves to 0.122. The paper reports it remains competitive with the strongest matched baseline on standard question answering.
22. Source: Abstract and introduction as served on the arXiv html page, read 2026-12-18.
23. Calibration: Expected calibration error 0.122 reported on the CRAG ambiguous subset (abstract); no calibration plot extracted.
24. Abstention: Core point: abstention is one of three routes and is triggered by fused conflict-driven uncertainty, not by low answer confidence alone.
25. Evidence retrieval: Core point: relevance is not enough; whether retrieved sources agree with each other is a separate, measurable signal that should reach the decision.
26. Relevance to LAYA: (Shown, in its own setting) Conflict between evidence pieces can be carried as an explicit uncertainty mass into the decision rule. (Inference, labelled) A LAYA typed head could in principle route on evidence-conflict mass as well as on its own confidence, which separates "evidence missing" from "evidence disagreeing", two states LAYA currently reads through coverage alone. Validation and tune splits only; no MMFakeBench test implication.
27. Notable non-relevant: The hallucination figure is a human-calibrated estimate on one ambiguous subset, not a raw system rate on a full test set; the wording matters if the number is ever quoted.
28. Authors' conclusions: Evidential modelling is a practical mechanism for trustworthy information processing in retrieval systems (abstract).
29. Limitations stated by authors: None extracted from the sections read.
30. Extractor limitations: Partial read, abstract and introduction only; routing thresholds, per-dataset tables and full limitations not extracted.
31. Funding and conflicts: Not reported in the sections read.
32. Availability: Not read in this pass.
33. Risk of bias: (a) Selection, some concerns: ambiguous subset is the headline setting, which can favour a conflict method. (b) Missing data, cannot tell from a partial read. (c) Measurement, some concerns: headline hallucination is a human-calibrated estimate. (d) Leakage, cannot tell. (e) Deviations, cannot tell.
34. Overall: Some concerns, mainly from the partial read and the subset headline.
35. Comparability verdict: No, not comparable.
36. Scoping note: No number may sit beside a LAYA number: text-only question answering on CRAG, ConflictQA and MuSiQue, not multimodal veracity on NewsCLIPpings, VERITE or MMFakeBench.
37. Discrepancies: None found in the sections read. Board pass (chair, 2026-12-18): proponent (conflict is kept as uncertainty instead of being averaged away, three-way routing is stated plainly, baselines are matched RAG systems) against skeptic (partial read, headline rests on one ambiguous subset and a human-calibrated estimate, no LAYA benchmark, routing thresholds not extracted). Outcome: Background confirmed; no number is recorded as a LAYA comparator, no registry entry, nothing settled against a live claim.
