# Extraction — Beyond Artifact Fidelity: Measuring Epistemic Drift in LLM-Assisted Digital Forensics (protocol v1.1)

1. Study ID: Dhital2026epistemicdrift
2. Report ID: arXiv:2612.04853v1 (submitted 3 Dec 2026). No linked reports found.
3. Authors: Damodar Dhital, Himal Aryal, Abishek Pokhrel, Mukesh Mani Tripathi.
4. Year: 2026.
5. Title: Beyond Artifact Fidelity: Measuring Epistemic Drift in LLM-Assisted Digital Forensics
6. Venue: arXiv preprint; abstract states accepted as a full research paper at IEEE CSTA 2026.
7. arXiv:2612.04853; link https://arxiv.org/abs/2612.04853v1
8. Extractor: swarm chair, 2026-12-06 (single extraction, LLM-assisted; dual-extraction fallback declared).
9. Form version: protocol v1.1 (2026-11-24)
10. Status: Partial. Abstract read in full on the arXiv record page; full text, method detail and limitations not read in this pass.
11. Eligibility: I1 original evaluation framework and results, I2 RQ5 evidence use (claim-level evidentiary status) with field 27 notable value, I3 background only (no LAYA benchmark), I4 arXiv 2026, I5 English, I6 full text retrievable, read in part and declared.
12. Role: Background. No result on NewsCLIPpings, VERITE or MMFakeBench. Tangential domain (digital forensics), recorded as such.
13. Aim: To separate artifact fidelity from epistemic fidelity: whether a model reproduces the artifacts while upgrading the evidentiary status of its conclusions beyond what the evidence supports.
14. Method: Three-level framework (artifact fidelity, relationship grounding, epistemic fidelity). Claims assessed as Supported, Reasonable Inference, Unsupported, or Contradicted, with a separate epistemic-drift label. Three forensic scenarios, four prompting conditions, ten repetitions each, 120 outputs, 1,256 audited claims, one model (Gemini 3.6 Flash, as named in the abstract).
15. System: Single LLM under four prompting conditions, including schema-only one-shot and evidence-constrained prompting.
16. Datasets: Three constructed forensic scenarios; no public benchmark named in the abstract read.
17. Construction: Not read in this pass.
18. Split: Not reported in the abstract read.
19. Metrics: Artifact recall; counts and rates of unsupported claims and drift events per condition.
20. Decision rule: No abstention rule reported in the abstract read. Epistemic-status labels were an explicit prompting condition.
21. Headline results (as reported in the abstract): All conditions achieved 100 percent recall of predefined target artifacts, yet the full study contained 26 unsupported claims and 21 drift events. Schema-only one-shot prompting produced 320 supported and nine reasonable-inference claims among 329 claims, with no observed unsupported claims or drift events. Drift rates for zero-shot, content-rich one-shot, and evidence-constrained prompting were 2.28 percent, 2.24 percent, and 2.28 percent respectively.
22. Source: Abstract, arXiv:2612.04853v1, read 2026-12-06.
23. Calibration: None reported in the abstract read.
24. Abstention: None reported in the abstract read.
25. Evidence retrieval: No retrieval system; evidence is given in the scenarios. The relevant point is claim-level evidentiary status, not retrieval quality.
26. Relevance to LAYA: (Shown, in its own setting) A system can score perfectly on artifact recall while still producing unsupported claims and drift events, so artifact-level correctness does not certify claim-level support. (Inference, labelled) For LAYA, any generated rationale or evidence summary should be audited claim by claim for evidentiary status separately from verdict accuracy, on validation or tune splits only.
27. Notable non-relevant: Epistemic drift as a named failure class (planned action reported as completed, unresolved question reported as observed fact, temporal proximity reported as causality) is a vocabulary other evidence-grounded fields can reuse. Explicit epistemic-status labels exposed uncertainty but did not eliminate overreach.
28. Authors' conclusions: The findings demonstrate an artifact-reasoning gap in this controlled single-model study and motivate claim-level, evidence-grounded evaluation alongside artifact-level correctness (abstract).
29. Limitations stated by authors: The abstract itself scopes the claim to a controlled, single-model study. Fuller limitations not read in this pass.
30. Extractor limitations: Partial read, abstract only. Single model, three scenarios, forensic domain far from image-text misinformation; transfer is a vocabulary and audit-design point only.
31. Funding and conflicts: Not reported in the sections read.
32. Availability: Not stated in the abstract read.
33. Risk of bias: (a) Selection, some concerns: three constructed scenarios only. (b) Missing data, cannot tell from a partial read. (c) Measurement, some concerns: claim audit procedure and agreement not read. (d) Leakage, cannot tell. (e) Deviations, cannot tell.
34. Overall: Some concerns, mainly from the partial read, single model, and small scenario set.
35. Comparability verdict: No, not comparable.
36. Scoping note: No number may sit beside a LAYA number: different domain (digital forensics), no LAYA benchmark, no veracity accuracy or macro-F1 read, and a claim-audit framework, not a detector.
37. Discrepancies: None found in the abstract read. Board pass (chair, 2026-12-06): proponent (the artifact versus claim-level split is the same shape as LAYA evidence-stage accounting, and the drift vocabulary names a failure LAYA rationale audits do not yet label) against skeptic (partial read, single model, three scenarios, tangential forensic domain, no LAYA benchmark). Outcome: Background confirmed with the tangential scope stated; no Dhital number is recorded as a LAYA comparator, and no claim is settled from it.
