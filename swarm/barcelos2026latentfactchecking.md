# Extraction — Latent Fact-Checking: Detecting Misinformation through Activation Engineering (protocol v1.1, §4.2)

1. **Study ID:** Barcelos2026latentfactchecking
2. **Report ID and linked reports:** arXiv:2608.06417v4 (abstract and metadata read 2026-11-28; no other report linked).
3. **Authors:** Pedro Barcelos, Otavio Parraga, Marcelo M. Mussi, Lucas M. Fraga, Lucas S. Kupssinsku, Rodrigo C. Barros.
4. **Year:** 2026.
5. **Title:** Latent Fact-Checking: Detecting Misinformation through Activation Engineering
6. **Venue and publication type:** arXiv preprint.
7. **DOI or arXiv ID and link:** arXiv:2608.06417; https://arxiv.org/abs/2608.06417v1 (v4 dated 3 Sep 2026).
8. **Extractor and date:** swarm chair, 2026-11-28 (single extraction, dual extraction fallback declared per protocol §3.3/§4.1).
9. **Form version:** protocol v1.1 (2026-11-24)
10. **Extraction status:** Partial. Abstract and bibliographic record read; body and tables not read line by line.
11. **Eligibility confirmation:** Meets I1 (original method with its own results), I2 (RQ1 structured verdict signal and RQ5 by contrast: a no-retrieval route), I3 as background (no LAYA benchmark), I4 (arXiv, 2026), I5 (English), I6 (full text retrievable; abstract read in this pass).
12. **Paper role:** Background. Basis: text-only fact checking on AVeriTeC, LIAR, and FACTors; no NewsCLIPpings, VERITE, or MMFakeBench result, so no number may sit beside a LAYA number.
13. **Research question or stated aim:** Whether truthfulness is a recoverable geometric direction in a language model's residual stream, usable for detection without fine tuning or external evidence.
14. **Method and design:** Contrastive Activation Addition: a misinformation direction is estimated by difference in means over paired truthful and false statements. At inference the last-token activation is projected onto that direction and the projection feeds a small MLP classifier. Evaluated across 11 models from the Gemma, Llama, and Qwen families, 270M to 12B parameters.
15. **System or model described:** Activation-projection detector; no backbone fine tuning, no external evidence retrieval, and no task supervision beyond the contrastive pairs used to estimate the direction.
16. **Dataset(s) used:** AVeriTeC, LIAR, FACTors. No LAYA dataset.
17. **Dataset construction and labelling:** As reported by the source benchmarks; not extracted in this partial read.
18. **Evaluation split:** As reported per benchmark; not extracted in this partial read.
19. **Metrics and metric definitions:** Classification performance against zero-shot and few-shot prompting baselines, as reported in the abstract; exact metric definitions not extracted.
20. **Threshold, abstention and decision rule:** No abstention rule reported. The decision signal is a scalar projection, a score-like typed output, thresholded by the MLP.
21. **Headline results (as reported):** The falsehood direction was recoverable across model scales and families, and last-token projection matched or surpassed zero-shot and few-shot prompting on LIAR and FACTors, with the largest gains on smaller models. Performance on AVeriTeC was more limited, which the authors attribute to its evidence-grounded labelling scheme (Abstract).
22. **Source of each headline result:** Abstract, as read 2026-11-28.
23. **Calibration results and method:** None reported in the text read.
24. **Abstention and selective prediction results:** None reported.
25. **Evidence retrieval: method and results:** Deliberately none. The AVeriTeC shortfall is the informative result: where labels are evidence-grounded, an internal direction alone does worse, which bounds what a no-evidence signal can claim.
26. **Key points relevant to LAYA:** (Shown, in its own domain) A cheap internal score can carry real verdict signal on some benchmarks and fail where the label depends on external evidence. (Inference, labelled) For LAYA this is a scope warning in both directions: internal-signal scores must not be read as evidence checks, and evidence-grounded sets are the discriminating test for any such signal.
27. **Key points non-relevant but notable:** Truthfulness as a linearly separable direction held across three model families and a wide size range, per the abstract.
28. **Authors' stated conclusions:** Interpretability-driven detection is a practical complement to retrieval-based pipelines, not a replacement (Abstract).
29. **Limitations stated by the authors:** Limited performance on AVeriTeC, attributed to evidence-grounded labelling (Abstract).
30. **Limitations identified by the extractor:** Partial read, abstract only for results; text only, no image or multimodal test; the contrastive pairs that define the direction are a supervision choice whose provenance is not assessed here.
31. **Funding and conflicts of interest:** Not stated in the text read.
32. **Code, data and materials availability:** Code linked from the paper, per the abstract record.
33. **Risk of bias and quality appraisal, by domain:** (a) Selection — Some concerns: benchmark set mixes evidence-grounded and non-grounded labels. (b) Missing data — Not assessable from the partial read. (c) Measurement — Some concerns: headline claims rest on the abstract in this pass. (d) Leakage — Not assessable: contrastive pair construction not read. (e) Deviations — Not assessable.
34. **Overall quality judgement:** Some concerns, driven by the abstract-only read. Supports use as a scope prior only.
35. **Comparability verdict:** No, not comparable.
36. **Comparability scoping note:** No dataset, split, metric, or decision rule is shared with any LAYA result. Nothing from this paper may sit beside a LAYA number.
37. **Discrepancies and unresolved disagreements:** None in the text read. Board pass (chair, 2026-11-28): proponent case (the AVeriTeC shortfall cleanly separates internal signal from evidence grounding, a distinction LAYA reporting already needs) against the skeptic case (abstract-only read, text only, no LAYA benchmark). Outcome: Background only, partial extraction declared. Scoped rule recorded: an internal-signal score is never reported as an evidence check.
