# Extraction — Faithful and Selective Detection of Diffusion-Edited Images via Mask-Derived Verdicts (protocol v1.1)

1. **Study ID:** Mondal2026maskverdict
2. **Report ID:** DOI 10.21203/rs.3.rs-11871411/v1 (Research Square preprint, published 2026-12-15; Crossref record read 2026-12-17). Single report known.
3. **Authors:** Atreyee Mondal.
4. **Year:** 2026.
5. **Title:** Faithful and Selective Detection of Diffusion-Edited Images via Mask-Derived Verdicts
6. **Venue:** Research Square preprint (Springer Science and Business Media LLC as publisher on Crossref).
7. **Link:** https://doi.org/10.21203/rs.3.rs-11871411/v1
8. **Extractor:** swarm chair, 2026-12-17 (single extraction, abstract-level; dual-extraction fallback declared per protocol).
9. **Form version:** protocol v1.1
10. **Status:** Partial. Abstract only; full body not yet read.
11. **Eligibility:** I1 original system with results, I2 bears on RQ3 abstention / selective prediction and RQ4 calibration, I4 2026 preprint, I5 English. Background use only, so I3 comparator bar does not apply.
12. **Paper role:** Background. No LAYA benchmark (NewsCLIPpings, VERITE, MMFakeBench) is used, so no number enters numbers_registry or the comparability table.
13. **Aim:** Detect diffusion-edited images, show where the edit is, and allow an uncertain verdict instead of a forced one.
14. **Method:** Verdict computed from the model's own edit mask and passed through a reliability gate; three outputs: authentic, edited (with mask), or uncertain. Partially fine-tuned self-supervised vision transformer plus a gated frequency branch; all thresholds fixed on validation data. Trained on DEAL-300K.
15. **System:** Single-image detector, no text, no retrieved evidence. Output is a typed three-way verdict, which is the RQ1-adjacent element.
16. **Datasets:** DEAL-300K (training and in-domain test); CoCoGLIDE source-disjoint subset and full cohort (GLIDE edits unseen in training) as out-of-domain test.
17. **Construction / labelling:** Not reported in abstract.
18. **Split:** In-domain versus source-disjoint subset; thresholds fixed on validation data, per abstract.
19. **Metrics:** Balanced accuracy, AUROC, expected calibration error after Platt scaling refit.
20. **Decision rule:** Reliability gate over a mask-derived verdict; abstention yields the uncertain class.
21. **Headline results (abstract, as reported):** In-domain balanced accuracy 0.963 and AUROC 0.992; source-disjoint CoCoGLIDE AUROC 0.820. At matched coverage, calibrated confidence alone ranks errors better than a more complex gate that adds stability signals, largest margin on CoCoGLIDE. Abstention raises in-domain accuracy from 95.8% to 98.4% at 76% coverage. On the full CoCoGLIDE cohort, refitting Platt scaling and the decision threshold reduces ECE from 0.227 to 0.051 and raises balanced accuracy from 69.6% to 74.0%.
22. **Source of results:** Abstract on the Crossref record for the DOI above.
23. **Calibration:** Platt scaling refit reported, ECE 0.227 to 0.051 on full CoCoGLIDE. Calibration measured on the out-of-domain cohort itself, so the refit number is a fitted read, not a transfer read.
24. **Abstention:** Reported with coverage (76% coverage, 98.4% accuracy in-domain). Main finding is negative for added gate complexity: simple calibrated confidence beat the stability-signal gate at matched coverage.
25. **Retrieval:** No retrieval.
26. **Relevance to LAYA:** A clean external instance of a LAYA-shaped lesson: a more complex abstention gate can lose to calibrated confidence alone, and the loss is largest out of domain. Supports keeping LAYA abstention gates simple and testing any added signal at matched coverage on a validation split only.
27. **Notable non-relevant:** Pixel-restoration test: top-ranked mask pixels beat equal-area random restoration in only 37.5% to 48.4% of images across budgets, so the mask's localisation claim is weaker than its verdict claim.
28. **Authors' conclusions:** Mask-derived verdicts with a reliability gate give faithful selective detection; calibrated confidence is the stronger error ranker in their tests.
29. **Author limitations:** Not reported in abstract.
30. **Extractor limitations:** Single author preprint, abstract-level read, no LAYA dataset, fitted Platt refit on the test cohort in the headline calibration number.
31. **Funding / conflicts:** Not reported in the record read.
32. **Availability:** Not stated in the record read.
33. **Risk of bias:** (a) Selection: Some concerns, abstract reports selected contrasts. (b) Missing / abstained: Low concern, coverage stated with accuracy. (c) Measurement: Some concerns, metric definitions not in abstract. (d) Leakage: Low concern on the source-disjoint subset claim as reported. (e) Deviations: Some concerns, Platt refit on the full test cohort is a deviation from a fixed-threshold read.
34. **Overall:** Some concerns.
35. **Comparability verdict:** No, not comparable.
36. **Scoping note:** Different task (single-image edit detection), different datasets (DEAL-300K, CoCoGLIDE), no shared split, metric, or decision rule with any LAYA result. Background only.
37. **Discrepancies:** None found at abstract level. The calibration improvement is a refit on the evaluated cohort and is flagged as fitted, not transfer, in field 23.
