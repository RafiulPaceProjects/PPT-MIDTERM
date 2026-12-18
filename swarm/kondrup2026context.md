# Extraction — From Claims to Context: Holistic Information Verification Requires Contextual Signals (protocol v1.1)

1. Study ID: Kondrup2026context
2. Report ID: arXiv:2612.27575v1 (submitted 11 Oct 2026; announced in the arXiv Dec 18, 2026 listing).
3. Authors: Emma Kondrup, Islam Eldifrawi, Tong Wu, Zachary Yang, Sebastian Sabry, Michael Bronstein, Jean-Francois Godbout, Reihaneh Rabbany, Shenyang Huang.
4. Year: 2026 (v1).
5. Title: From Claims to Context: Holistic Information Verification Requires Contextual Signals
6. Venue: arXiv preprint (cs.AI).
7. Identifier: arXiv:2612.27575; https://arxiv.org/abs/2612.27575
8. Extractor: swarm chair, 2026-12-18 (single extraction, LLM-assisted; dual-extraction fallback declared per protocol sections 3.3 and 4.1).
9. Form version: protocol v1.1 (2026-11-24)
10. Status: Partial. Abstract and arXiv listing read in full; full text not read in this run. No results tables were read, so no number from this paper is extracted as a result.
11. Eligibility: I1 position paper with benchmark analysis claimed in the abstract, I2 RQ-adjacent (retrieval and evidence drift, conflicting evidence, verifiability), I3 background only (see field 35), I4 arXiv 2026, I5 English, I6 abstract retrieved, full text not yet retrieved.
12. Role: Background. Basis: a position paper, not a LAYA benchmark, split, or decision rule, so no number from it can sit beside a LAYA number.
13. Aim: Argue that verification should use contextual signals around a claim and its retrieved evidence (temporal grounding, source attribution, position in web networks), not claim content alone.
14. Method: Position developed along four arguments, with an analysis, stated in the abstract, that varying degrees of verifiability, ambiguity and subjectivity appear in considerable proportions in a range of popular benchmarks. The specific benchmarks and proportions were not read in this run and are not recorded here.
15. System: None proposed as a scored system in the abstract read.
16. Datasets: Popular benchmarks, unnamed in the abstract read.
17. Construction: Not applicable in the abstract read.
18. Split: None stated in the abstract read.
19. Metrics: None stated in the abstract read.
20. Decision rule: None stated in the abstract read.
21. Headline results (as reported): None extracted. The abstract makes qualitative claims only in the text read.
22. Source: Abstract and arXiv listing for arXiv:2612.27575v1, read 2026-12-18.
23. Calibration: No calibration measure reported in the abstract read.
24. Abstention and selective prediction: No threshold abstention reported in the abstract read. The verifiability argument bears on when a claim can be decided at all, which is adjacent to abstention accounting.
25. Evidence retrieval: Central. Verification is limited by evidence available at the moment of verification; context is argued to help particularly when retrieved evidence supports conflicting judgments.
26. Relevance to LAYA: (Position, not shown in LAYA) Temporal grounding and evidence availability at check time frame LAYA retrieval coverage (64.3 percent of probe items carried headline evidence) as a time-bound condition, not a fixed property. (Position) Conflicting-evidence cases and verifiability strata are a design lens for LAYA abstention reads, not evidence for any LAYA number.
27. Notable non-relevant: Source attribution and web-network position are signals LAYA does not currently record; noting them here does not imply they should be added.
28. Authors' conclusions: Automated systems should consider both the claim itself and contextual signals during information verification, and evaluation should be designed for holistic verification.
29. Limitations stated by the authors: None stated in the abstract read.
30. Limitations identified by the extractor: Position paper; arguments are not a controlled comparison. Full text, benchmark names and proportions were not read, so the empirical support for argument 4 cannot be assessed in this run.
31. Funding and conflicts: None stated in the abstract read.
32. Code and data: None stated in the abstract read.
33. Risk of bias: (a) Selection — Some concerns: abstract-only extraction. (b) Missing data — High concern for this extraction: full text unread. (c) Measurement — Not assessed. (d) Leakage — Not assessed. (e) Deviations — Low concern: v1 only.
34. Overall quality: Not assessed beyond background use. Supports background use on context, temporal evidence availability and verifiability only.
35. Comparability verdict: No, not comparable.
36. Scoping note: No dataset, split, metric definition, or decision rule is shared with any LAYA read in the text read. No number from this paper enters numbers_registry.
37. Discrepancies and board pass: Board pass (chair, 2026-12-18): proponent case (a clear position that evidence availability is time-bound, that context helps most under conflicting evidence, and that verifiability varies across benchmark items) against the skeptic case (a position paper, abstract-only in this run, no controlled comparison read, no LAYA dataset or split). Outcome: Background only, no registry entry, no settled claim. Context and verifiability are recorded as a design lens only; they do not change any LAYA number or claim.
