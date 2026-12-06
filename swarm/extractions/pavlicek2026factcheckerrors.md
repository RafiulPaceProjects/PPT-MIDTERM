# Extraction — Where Do Fact-Checking Errors Arise? Separating Retrieval, Search Control and Judgement in Evidence-Grounded Verification (protocol v1.1)

1. Study ID: Pavlicek2026factcheckerrors
2. Report ID: arXiv:2611.29697v1 (submitted 22 Nov 2026). No linked reports found.
3. Authors: Martin Pavlicek, Martin Kotyrba, Eva Volna, Tomas Filip, Petr Sosik.
4. Year: 2026.
5. Title: Where Do Fact-Checking Errors Arise? Separating Retrieval, Search Control and Judgement in Evidence-Grounded Verification
6. Venue: arXiv preprint, posted before peer review.
7. arXiv:2611.29697; link https://arxiv.org/abs/2611.29697
8. Extractor: swarm chair, 2026-12-06 (single extraction, LLM-assisted; dual-extraction fallback declared).
9. Form version: protocol v1.1 (2026-11-24)
10. Status: Partial. Abstract read in full on the arXiv record page; full text, method detail and limitations not read in this pass.
11. Eligibility: I1 original evaluation protocol and results, I2 RQ5 evidence retrieval and RQ3 abstention, I3 background only (no LAYA benchmark), I4 arXiv 2026, I5 English, I6 full text retrievable, read in part and declared.
12. Role: Background. No result on NewsCLIPpings, VERITE or MMFakeBench.
13. Aim: To separate where an evidence-grounded fact-checker fails: retrieval, search control, judgement, or verdict validation, instead of reporting only end-to-end accuracy.
14. Method: A protocol that follows the reference evidence from the store to the verdict, with separate measurement at each stage. One open-weights 9B model, two evidence conditions (small annotated stores and full source collections), plus adaptive controllers, a tool agent, and ten judges from eight model families on fixed packets.
15. System: Single hybrid retrieval pass compared with adaptive controllers and a tool agent; judgement and validation stages measured separately.
16. Datasets: FEVER, FEVER 2.0 and AVeriTeC; 293 claims in the main assessment, plus 714 further Wikipedia claims for the agent check.
17. Construction: Established benchmarks; construction not read in this pass.
18. Split: Not reported in the abstract read.
19. Metrics: Accuracy and balanced accuracy; evidence recovery; counts of abstentions and validation conversions on fixed packets.
20. Decision rule: Judges may abstain; separate validation rules may overturn a decisive verdict. Both are counted as their own stage, not folded into accuracy silently.
21. Headline results (as reported in the abstract): Control condition, single hybrid pass delivers complete reference evidence for 226 of 228 evidence-bearing claims. Adaptive controllers and the tool agent spend 2 to 9 times as many model calls with no consistent gain. Of 34 decisive claims labelled as lacking evidence, 33 have complete evidence in the packet: in 15 the judge abstains, in 18 validation rules overturn a decisive verdict. On AVeriTeC the validation rules lower single-pass accuracy by six points, to 65.0% (balanced accuracy 57.6%). Against full stores, hybrid single-pass accuracy falls by 17 to 29 points and no controller recovers the loss.
22. Source: Abstract, arXiv:2611.29697, read 2026-12-06.
23. Calibration: None reported in the abstract read.
24. Abstention: Judge abstentions on fixed packets are a measured stage outcome (15 of the 34 cases above), separate from retrieval failure.
25. Evidence retrieval: Core result in field 21. Retrieval, search control, judgement and validation are measured separately; most control-condition error sits after retrieval, in judgement and validation.
26. Relevance to LAYA: (Shown, in its own setting) End-to-end accuracy hides which stage failed, and validation rules can overturn decisive verdicts at a rate comparable to judgement abstention. (Inference, labelled) For LAYA, evidence-stage accounting should report retrieval coverage, judgement abstention, and any validation-stage overturns as separate lines before an error is attributed to retrieval, on validation or tune splits only.
27. Notable non-relevant: More search control (2 to 9 times the calls) bought no consistent gain, a cost result for agent-style verification designs generally.
28. Authors' conclusions: Evidence recovery, judgement and validation should be measured separately before an error is attributed to search (abstract).
29. Limitations stated by authors: Not read in this pass.
30. Extractor limitations: Partial read, abstract only. One 9B model in the main assessment; transfer to LAYA multimodal verdicts is a stage-accounting hypothesis only.
31. Funding and conflicts: Not reported in the sections read.
32. Availability: Not stated in the abstract read.
33. Risk of bias: (a) Selection, some concerns: 293 claims is a small main set. (b) Missing data, low concern in the abstract read: evidence-bearing and lacking-evidence claims are counted explicitly. (c) Measurement, some concerns: AVeriTeC recovery is measured differently from Wikipedia recovery, by the authors own note. (d) Leakage, cannot tell from a partial read. (e) Deviations, cannot tell.
34. Overall: Some concerns, mainly from the partial read and small main set.
35. Comparability verdict: No, not comparable.
36. Scoping note: No number may sit beside a LAYA number: different datasets (FEVER, FEVER 2.0, AVeriTeC), text claims not image-text pairs, and a stage-accounting protocol, not a veracity accuracy or macro-F1 read.
37. Discrepancies: None found in the abstract read. Board pass (chair, 2026-12-06): proponent (stage separation is directly the RQ5 accounting LAYA already applies to retrieval coverage, and the validation-overturn count is a new stage LAYA does not yet report) against skeptic (partial read, single-model main assessment, text-only claims, no LAYA benchmark). Outcome: Background confirmed; the stage-accounting point is recorded; no Pavlicek number is recorded as a LAYA comparator, and no claim is settled from it.
