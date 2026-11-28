# Extraction — Dual-Side Uncertainty Estimation (DUE) (protocol v1.1, §4.2)

1. **Study ID:** Due2026dual (placeholder surname: first author not named on the page read; study ID to be corrected on a full-text read)
2. **Report ID and linked reports:** arXiv:2611.29284 (submitted 22 Nov 2026, announced 24 Nov 2026). arXiv abstract as reproduced on the mlsanity paper page read in full 2026-11-28; body not read in this pass.
3. **Authors:** Not reported on the page read.
4. **Year:** 2026.
5. **Title:** Dual-Side Uncertainty Estimation: Calibrating Data and Model Uncertainty into a Shared Probability Space
6. **Venue and publication type:** arXiv preprint (cs.CL), posted before peer review.
7. **DOI or arXiv ID and link:** arXiv:2611.29284; https://arxiv.org/abs/2611.29284 (link as given on the page read)
8. **Extractor and date:** swarm chair, 2026-11-28 (single extraction, dual extraction fallback declared per protocol §3.3/§4.1).
9. **Form version:** protocol v1.1 (2026-11-24)
10. **Extraction status:** Partial. Fields rest on the abstract only, and authors are missing from the source read.
11. **Eligibility confirmation:** Meets I1 (original method plus evaluation), I2 (RQ4 calibration; RQ3 reliability estimation adjacent to selective prediction), I3 as background (no LAYA benchmark), I4 (arXiv, 2026), I5 (English), I6 (abstract retrieved; full text available).
12. **Paper role:** Background. Basis: multimodal user intention analysis, not a misinformation benchmark and no LAYA dataset.
13. **Research question or stated aim:** How to estimate overall generation risk by jointly estimating input-side and output-side uncertainty, instead of treating input reliability or output confidence alone (Abstract).
14. **Method and design:** DUE jointly estimates input-side aleatoric uncertainty and sentence-level epistemic uncertainty from a single generation. Dirichlet perturbations of cross-layer representations produce an ordered token uncertainty sequence; a sequence-aware Normal-Inverse-Gamma estimator quantifies epistemic uncertainty and confidence in that estimate; evidential multimodal alignment captures aleatoric uncertainty from noisy, incomplete or inconsistent inputs. Both scores are calibrated into a shared error-probability space and sequentially fused (Abstract).
15. **System or model described:** DUE estimator over a multimodal generation model; base model not named in the abstract. Inputs are heterogeneous behavioural observations for intention analysis.
16. **Dataset(s) used:** Not named in the abstract. No LAYA dataset.
17. **Dataset construction and labelling:** Not reported in the text read.
18. **Evaluation split:** Not reported in the abstract.
19. **Metrics and metric definitions:** Performance on input-mismatch detection, output semantic-error detection, and overall reliability estimation; metric names and values not given in the abstract.
20. **Threshold, abstention and decision rule:** No abstention rule reported in the abstract; the output is an estimated overall generation risk. Write: No abstention in evaluation (abstract).
21. **Headline results (as reported):** Strong performance on input-mismatch detection, output semantic-error detection and overall reliability estimation, without repeated generation (Abstract). No numeric values are given in the abstract as read.
22. **Source of each headline result:** Abstract, via the mlsanity reproduction, for all statements in field 21.
23. **Calibration results and method:** The calibration step is the shared-space mapping: two heterogeneous uncertainty scores are calibrated into one error-probability space before fusion (Abstract). No calibration error value is reported in the abstract.
24. **Abstention and selective prediction results:** None reported in the abstract.
25. **Evidence retrieval: method and results:** No retrieval. Not applicable.
26. **Key points relevant to LAYA:** (Shown) Input-side uncertainty (noisy, incomplete or inconsistent inputs) and output-side uncertainty are estimated separately, then made comparable by calibration into a shared error-probability space before any fusion (Abstract). (Inference, labelled) A LAYA gate that fuses an evidence-quality signal with a confidence signal without first putting both on a shared error-probability scale mixes unlike quantities; the fusion step does not fix that. No LAYA number is measured or changed by this paper.
27. **Key points non-relevant but notable:** The epistemic estimate is produced from a single generation, avoiding repeated sampling cost, by perturbing internal representations instead (Abstract).
28. **Authors' stated conclusions:** DUE estimates overall generation risk strongly across the three detection tasks without repeated generation (Abstract).
29. **Limitations stated by the authors:** None stated in the abstract read.
30. **Limitations identified by the extractor:** Abstract-only read via a secondary page; authors, datasets, splits and all numeric results missing in this pass; the shared-space calibration is asserted in the abstract, and its held-out validity cannot be checked from the text read.
31. **Funding and conflicts of interest:** Not reported in the text read.
32. **Code, data and materials availability:** Not stated in the text read.
33. **Risk of bias and quality appraisal, by domain:** (a) Selection — Some concerns: qualitative strong-performance claim with no numbers in this pass. (b) Missing data — Some concerns: not assessable from the abstract. (c) Measurement — Some concerns: metric definitions not given in the abstract. (d) Leakage — Some concerns: calibration and evaluation separation not described in the abstract. (e) Deviations — Some concerns: cannot be assessed on an abstract-only read.
34. **Overall quality judgement:** Some concerns. Supports use as an RQ4 design prior only; no number here is comparable to a LAYA number.
35. **Comparability verdict:** No, not comparable.
36. **Comparability scoping note:** No dataset, split, metric or decision rule is shared with any LAYA result. Nothing from this paper may sit beside a LAYA number.
37. **Discrepancies and unresolved disagreements:** Study ID and authors unresolved in this pass, recorded here rather than guessed. Board pass (chair, 2026-11-28): proponent case (separate input and output uncertainty, calibrated to a shared scale before fusion, single-generation cost) against the skeptic case (abstract-only via a secondary page, no numbers, no authors, off-task domain). Outcome: Background only, partial extraction declared. One scoped rule recorded: fuse uncertainty signals only after each is calibrated to a shared error-probability scale, and state that scale.
