# Extraction — Conformal Prediction at Performative Equilibrium: The Price of Performativity (protocol v1.1, §4.2)

1. **Study ID:** Mahrous2026performative
2. **Report ID and linked reports:** arXiv:2611.05277v1 (submitted 3 Nov 2026). Abstract page read in full 2026-11-28; body not read in this pass. v1 is the main source.
3. **Authors:** Ahmed Mahrous, Roberto Di Pietro.
4. **Year:** 2026 (v1).
5. **Title:** Conformal Prediction at Performative Equilibrium: The Price of Performativity
6. **Venue and publication type:** arXiv preprint, v1, posted before peer review.
7. **DOI or arXiv ID and link:** arXiv:2611.05277; https://arxiv.org/abs/2611.05277
8. **Extractor and date:** swarm chair, 2026-11-28 (single extraction, dual extraction fallback declared per protocol §3.3/§4.1).
9. **Form version:** protocol v1.1 (2026-11-24)
10. **Extraction status:** Partial. Fields rest on the abstract only.
11. **Eligibility confirmation:** Meets I1 (original theory plus experiments), I2 (RQ4 calibration, conformal guarantees under distribution change), I3 as background (no LAYA benchmark), I4 (arXiv, 2026), I5 (English), I6 (abstract retrieved; full text available).
12. **Paper role:** Background. Basis: a theory paper on conformal prediction when deployment changes the distribution; no misinformation dataset and no LAYA dataset.
13. **Research question or stated aim:** Whether conformal prediction can keep finite-sample coverage when the deployed predictor itself changes the data distribution, with coverage required at performative equilibrium (Abstract).
14. **Method and design:** Theory under total-variation L-sensitivity of the distribution map, plus experiments including semi-synthetic credit scoring. A transfer theorem converts a near-equilibrium predictor into equilibrium-valid coverage after split-conformal calibration, with an additive L-times-epsilon term; two retraining algorithms instantiate it (Abstract).
15. **System or model described:** Split-conformal calibration wrapped around performatively stable predictors; a model-free method for discretizable classes and a parametric tail-averaged method (Abstract).
16. **Dataset(s) used:** Semi-synthetic credit scoring experiments named in the abstract; no benchmark dataset named. No LAYA dataset.
17. **Dataset construction and labelling:** Semi-synthetic; construction detail not reported in the abstract.
18. **Evaluation split:** Split-conformal calibration as named in the transfer theorem; experimental splits not reported in the abstract.
19. **Metrics and metric definitions:** Coverage at performative equilibrium, excess miscoverage, prediction set nontriviality (Abstract).
20. **Threshold, abstention and decision rule:** No abstention rule; prediction sets are the output. Write: No abstention in evaluation (abstract).
21. **Headline results (as reported):** A phase transition at L = 1: if L is at least 1, no finite-sample procedure can uniformly guarantee both equilibrium-valid coverage and nontrivial prediction sets; if L is below 1, the minimax excess miscoverage over informative procedures is of order 1/((1-L) sqrt(n)), so the sample cost for fixed excess miscoverage inflates by order 1/(1-L)^2. Experiments, including semi-synthetic credit scoring, show the predicted threshold behaviour and scaling laws (Abstract).
22. **Source of each headline result:** Abstract (v1) for all statements in field 21.
23. **Calibration results and method:** The transfer theorem is itself the calibration result: near-equilibrium predictors gain equilibrium-valid coverage up to an additive L-times-epsilon term after split-conformal calibration (Abstract).
24. **Abstention and selective prediction results:** None reported in the abstract.
25. **Evidence retrieval: method and results:** None. No retrieval component.
26. **Key points relevant to LAYA:** (Shown) A conformal guarantee is stated against a distribution; when deployment feeds back into that distribution, the guarantee can fail outright past a sensitivity threshold, not merely loosen (Abstract). (Inference, labelled) For LAYA RQ4, any coverage or abstention guarantee quoted for a deployed verifier should name the distribution it was calibrated on and state whether deployment can change that distribution; a guarantee calibrated pre-deployment does not travel by default. No LAYA number is measured or changed by this paper.
27. **Key points non-relevant but notable:** The impossibility side of the result is uniform: past the threshold no procedure, however clever, keeps both coverage and nontrivial sets (Abstract).
28. **Authors' stated conclusions:** Equilibrium-valid coverage is achievable below the sensitivity threshold at a quantifiable sample cost, and impossible above it (Abstract).
29. **Limitations stated by the authors:** None stated in the abstract beyond the assumptions of the model.
30. **Limitations identified by the extractor:** Abstract-only read; the performative model assumes a specific sensitivity form that real misinformation feeds may not follow; proofs and experimental detail not read.
31. **Funding and conflicts of interest:** Not reported in the text read.
32. **Code, data and materials availability:** Not stated in the abstract read.
33. **Risk of bias and quality appraisal, by domain:** (a) Selection — Some concerns: one experimental setting named in the abstract. (b) Missing data — Some concerns: not assessable on an abstract read. (c) Measurement — Low concerns for the theory claims as stated, which carry explicit assumptions. (d) Leakage — Some concerns: not assessable on an abstract read. (e) Deviations — Some concerns: cannot be assessed on an abstract-only read.
34. **Overall quality judgement:** Some concerns. Supports use as an RQ4 framing prior only; no number here is comparable to a LAYA number.
35. **Comparability verdict:** No, not comparable.
36. **Comparability scoping note:** No dataset, split, metric or decision rule is shared with any LAYA result. Nothing from this paper may sit beside a LAYA number.
37. **Discrepancies and unresolved disagreements:** None found in the text read. Board pass (chair, 2026-11-28): proponent case (explicit assumptions, an impossibility result that bounds what any method can promise, scaling law matched in experiments) against the skeptic case (abstract-only, performative model may not match misinformation deployment, no benchmark result). Outcome: Background only, partial extraction declared. One scoped rule recorded: state the calibration distribution and whether deployment can move it beside any coverage or abstention guarantee.
