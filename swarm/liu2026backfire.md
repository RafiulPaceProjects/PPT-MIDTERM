# Extraction — When Imperfect Automated Fact-Checking Backfires: Social Learning in the Presence of Misinformation (protocol v1.1, §4.2)

1. **Study ID:** Liu2026backfire
2. **Report ID and linked reports:** arXiv:2611.08053v1 (abstract page read 2026-11-28; no other report linked).
3. **Authors:** Zixuan Liu, Ming Cao.
4. **Year:** 2026.
5. **Title:** When Imperfect Automated Fact-Checking Backfires: Social Learning in the Presence of Misinformation.
6. **Venue and publication type:** arXiv preprint (cs.AI, eess.SY), submitted 5 Nov 2026.
7. **DOI or arXiv ID and link:** arXiv:2611.08053; https://arxiv.org/abs/2611.08053v1
8. **Extractor and date:** swarm chair, 2026-11-28 (single extraction, dual extraction fallback declared per protocol §3.3/§4.1).
9. **Form version:** protocol v1.1 (2026-11-24)
10. **Extraction status:** Partial. Abstract read in full; body not read line by line.
11. **Eligibility confirmation:** Meets I1 (original theory model with proofs and simulations), I2 (deployment of an imperfect verifier; when a checker helps or harms), I3 as background (no LAYA benchmark), I4 (2026), I5 (English), I6 (full text retrievable).
12. **Paper role:** Background. Basis: a sequential social learning model of readers, not a detector evaluation; no NewsCLIPpings, VERITE, or MMFakeBench result, so no number may sit beside a LAYA number.
13. **Research question or stated aim:** When does adding a cheap, free, but error-prone automated fact-checking tool to a setting that already has costly accurate manual checking make collective decisions worse rather than better?
14. **Method and design:** Sequential social learning model. Agents see an article's reliability signal and predecessors' like or dislike actions, and may pay for perfect manual checking or use the free imperfect tool. Welfare is the probability of a correct cascade. Proofs plus simulations over article reliability and tool accuracy.
15. **System or model described:** No trained system; the automated tool is a modelled checker with a stated error rate, and manual checking is modelled as perfectly accurate but costly.
16. **Dataset(s) used:** None. Simulated agents and articles.
17. **Dataset construction and labelling:** Not applicable; model parameters varied in simulation, detail not extracted from the partial read.
18. **Evaluation split:** Not applicable.
19. **Metrics and metric definitions:** Welfare, defined as the probability of a correct cascade.
20. **Threshold, abstention and decision rule:** Agents choose whether to check; the key threshold is tool accuracy: the tool improves on manual-only checking on average only above a threshold accuracy.
21. **Headline results (as reported):** Adding the tool strictly lowers welfare for articles of intermediate reliability when truthful articles are not too informative and manual checking is sufficiently costly. The tool helps on either side of the intermediate range, and improves on manual-only checking on average only above a threshold accuracy (Abstract).
22. **Source of each headline result:** Abstract, as read 2026-11-28.
23. **Calibration results and method:** None. Accuracy of the tool is a model parameter, not a measured calibration result.
24. **Abstention and selective prediction results:** None as selective prediction; the harm case is displacement, where a free imperfect check replaces a better check that would otherwise have happened.
25. **Evidence retrieval: method and results:** None.
26. **Key points relevant to LAYA:** (Shown, in its own model) An imperfect checker does not add value monotonically: in the intermediate band, where the case is neither clearly reliable nor clearly unreliable, its errors can displace better checking and lower the chance of a correct outcome. (Inference, labelled) For LAYA, any second-pass verifier or gate should have to clear a measured accuracy threshold on validation before it is trusted, and the test should be reported separately for intermediate-confidence items, where displacement harm concentrates.
27. **Key points non-relevant but notable:** The result is about readers and cascades, not detector design; its force for LAYA is as a deployment warning, not as evidence about any model's scores.
28. **Authors' stated conclusions:** An imperfect automated fact-checking tool can backfire; it helps only when its accuracy is high enough and can strictly lower welfare in the intermediate reliability range (Abstract).
29. **Limitations stated by the authors:** None extracted from the partial read.
30. **Limitations identified by the extractor:** Partial (abstract-only) read; theory and simulation only, no empirical detector or reader data; manual checking modelled as perfect, which real verification is not.
31. **Funding and conflicts of interest:** Not stated in the text read.
32. **Code, data and materials availability:** Not stated in the text read.
33. **Risk of bias and quality appraisal, by domain:** (a) Selection — Not assessable from partial read. (b) Missing data — Not applicable. (c) Measurement — Some concerns: welfare is a modelled quantity, not an observed outcome. (d) Leakage — Not applicable. (e) Deviations — Not assessable.
34. **Overall quality judgement:** Some concerns for transfer, driven by the partial read and the theory-only design. Supports use as a deployment prior only.
35. **Comparability verdict:** No, not comparable.
36. **Comparability scoping note:** No dataset, split, metric, or decision rule is shared with any LAYA result. Nothing from this paper may sit beside a LAYA number.
37. **Discrepancies and unresolved disagreements:** Board pass (chair, 2026-11-28): proponent case (the displacement mechanism is exactly the risk of adding a weak verifier gate to a pipeline) against the skeptic case (abstract-only, theory model, perfect manual checking is unrealistic, no misinformation detector evaluated). Outcome: Background only, partial extraction declared. Scoped rule recorded: a verifier gate must clear a measured accuracy threshold on validation, reported separately for intermediate-confidence items, before it is trusted.
