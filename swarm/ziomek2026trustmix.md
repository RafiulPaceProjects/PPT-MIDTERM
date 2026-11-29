# Extraction — TrustMix: Graceful Degradation for Pretrained Models under Distribution Shift (protocol v1.1, §4.2)

1. **Study ID:** Ziomek2026trustmix
2. **Report ID and linked reports:** arXiv:2611.07206v1 (abstract page read 2026-11-29; full text not read in this pass). Single report known.
3. **Authors:** Juliusz Ziomek, Maike Osborne, Yee Whye Teh.
4. **Year:** 2026 (submitted 4 Nov 2026).
5. **Title:** TrustMix: Graceful Degradation for Pretrained Models under Distribution Shift
6. **Venue and publication type:** arXiv preprint (cs.LG).
7. **DOI or arXiv ID and link:** arXiv:2611.07206; https://arxiv.org/abs/2611.07206v1
8. **Extractor and date:** swarm chair, 2026-11-29 (single extraction, dual extraction fallback declared per protocol §3.3/§4.1).
9. **Form version:** protocol v1.1 (2026-11-24)
10. **Extraction status:** Partial. Abstract read in full; method detail, per-dataset numbers and limitations not read in this pass. Fields resting only on the abstract are marked as such.
11. **Eligibility confirmation:** Meets I1 (original method with its own evaluation), I2 (RQ4 calibration under shift), I3 as background (no LAYA benchmark), I4 (arXiv, 2026), I5 (English), I6 (full text retrievable; abstract read this pass).
12. **Paper role:** Background. Basis: generic classification and regression under synthetic and real distribution shifts (CIFAR-10/100, ImageNet, tabular, NLP); no NewsCLIPpings, VERITE, or MMFakeBench result, so no number may sit beside a LAYA number.
13. **Research question or stated aim:** How to make a pretrained model's behavior beyond its training domain explicit and controllable, so predictive uncertainty degrades gracefully as inputs move out of distribution instead of staying confidently wrong.
14. **Method and design:** Post-hoc mixture. The model's predictive distribution is combined with a user-specified fallback distribution p0(y|x); as an out-of-distribution deviation statistic grows, the combined distribution collapses toward the fallback. No retraining of the base model. The fallback can encode domain knowledge or a domain-agnostic stationarity assumption.
15. **System or model described:** TrustMix wrapper, applied to CNNs and Transformers across tabular, image and NLP tasks; also used as a surrogate for Bayesian optimisation.
16. **Dataset(s) used:** Synthetic shifts plus real-world shifts including CIFAR-10/100 and ImageNet (as stated in the abstract; full list not read).
17. **Dataset construction and labelling:** Not reported in the text read.
18. **Evaluation split:** Not reported in the text read.
19. **Metrics and metric definitions:** Predictive likelihood for regression and calibration for classification (as stated in the abstract; exact calibration measures not read).
20. **Threshold, abstention and decision rule:** No abstention. The decision-relevant mechanism is continuous shrinkage toward the fallback as the deviation statistic grows, rather than a hard reject option.
21. **Headline results (as reported):** TrustMix remains competitive in-distribution while improving predictive uncertainty under distribution shift, with gains in predictive likelihood for regression and calibration for classification (abstract, qualitative; no numbers extracted this pass).
22. **Source of each headline result:** Abstract only.
23. **Calibration results and method:** Calibration gains for classification under shift are claimed in the abstract; measures, binning and per-shift values not read.
24. **Abstention and selective prediction results:** None reported. Shrinkage toward a fallback is an alternative to abstention, not a form of it.
25. **Evidence retrieval: method and results:** None. Not a retrieval paper.
26. **Key points relevant to LAYA:** (Shown, in its own setting) A post-hoc mixture toward a fallback distribution improves calibration under shift without retraining. (Inference, labelled) For RQ4, this gives LAYA a third option beside recalibration and abstention when a typed head is carried to a new dataset: shrink the verdict distribution toward the class prior as a shift statistic grows, and compare its calibration and risk against plain abstention on validation splits only. Any such test needs a registered design first; nothing here is a LAYA result.
27. **Key points non-relevant but notable:** The same mixture serves as a Bayesian optimisation surrogate, which suggests the fallback idea is about decision quality under extrapolation generally, not only about calibration metrics.
28. **Authors' stated conclusions:** Making extrapolative behavior explicit and controllable gives graceful degradation: the predictive distribution converges toward the fallback as the out-of-distribution signal grows (Abstract).
29. **Limitations stated by the authors:** Not read in this pass.
30. **Limitations identified by the extractor:** Abstract-only extraction; the deviation statistic, the mixture form, and the size of the calibration gains are unverified; the fallback choice is user-specified, so results may depend on a well-chosen fallback that a misinformation setting may not have.
31. **Funding and conflicts of interest:** Not reported in the text read.
32. **Code, data and materials availability:** Not stated in the text read.
33. **Risk of bias and quality appraisal, by domain:** (a) Selection — Cannot tell from the text read. (b) Missing data — Cannot tell. (c) Measurement — Some concerns: calibration claimed without the measure named in the abstract. (d) Leakage — Cannot tell. (e) Deviations — Cannot tell.
34. **Overall quality judgement:** Some concerns, driven by the abstract-only read rather than by a found defect. Supports use as an RQ4 design prior only, pending a full read.
35. **Comparability verdict:** No, not comparable.
36. **Comparability scoping note:** No dataset, split, metric, or decision rule is shared with any LAYA result. Nothing from this paper may sit beside a LAYA number.
37. **Discrepancies and unresolved disagreements:** None in the text read. Board pass (chair, 2026-11-29): proponent case (simple post-hoc mechanism, no retraining, in-distribution competitiveness claimed, senior authorship) against the skeptic case (abstract-only evidence, fallback choice is a free parameter, no misinformation evaluation). Outcome: Background only, partial extraction declared, full read flagged as follow-up before any design use. Scoped rule recorded: shrinkage toward a prior is a candidate third response to shift, beside recalibration and abstention, to be tested only under a registered design on validation splits.
