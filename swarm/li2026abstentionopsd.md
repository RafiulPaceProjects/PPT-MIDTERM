# Extraction — AbstentionOPSD: One Example Is Enough to Change When a Reasoning Model Abstains (protocol v1.1, §4.2)

1. **Study ID:** Li2026abstentionopsd
2. **Report ID and linked reports:** arXiv:2611.36016v1 (abstract page read, 2026-12-01). Single report known.
3. **Authors:** Jiaxu Li, Renjie Gu.
4. **Year:** 2026 (submitted 26 Nov 2026).
5. **Title:** AbstentionOPSD: One Example Is Enough to Change When a Reasoning Model Abstains
6. **Venue and publication type:** arXiv preprint (cs.AI).
7. **DOI or arXiv ID and link:** arXiv:2611.36016; https://arxiv.org/abs/2611.36016v1
8. **Extractor and date:** swarm chair, 2026-12-01 (single extraction, abstract-level; dual-extraction fallback declared per protocol §3.3/§4.1).
9. **Form version:** protocol v1.1 (2026-11-24)
10. **Extraction status:** Partial. Abstract and submission metadata read; full body not yet read. Fields below rest on the abstract only and are marked as such.
11. **Eligibility confirmation:** Meets I2 as background for RQ3 (abstention behaviour and its training), I4 (arXiv 2026), I5 (English), I6 (full text retrievable). Does not meet I3 for any LAYA benchmark: no NewsCLIPpings, VERITE, or MMFakeBench result.
12. **Paper role:** Background. Text-only reasoning benchmarks; no number from this paper enters the comparability table or numbers_registry. Its value is methodological for RQ3: abstention can be moved by a very small on-policy update, which is a caution for any LAYA claim that treats abstention behaviour as a fixed property of a model rather than a trainable, easily shifted one.
13. **Research question or stated aim:** Whether calibrated abstention on unanswerable problems can be installed without curated answerable/unanswerable training sets, using self-distillation from a single unlabeled unanswerable example (Abstract).
14. **Method and design:** On-policy reverse-KL self-distillation (OPSD) from a frozen, abstention-prompted copy of the model itself; ten gradient updates on one arithmetic problem with zero ground-truth labels; evaluated across the Qwen3 reasoning family on seven benchmarks spanning mathematics, history, and graduate-level science; controlled ablations and mechanistic analyses (Abstract).
15. **System or model described:** Qwen3 reasoning models with the AbstentionOPSD update; no new task model (Abstract).
16. **Dataset(s) used:** Seven benchmarks spanning mathematics, history, and graduate-level science; names not stated in the abstract (Abstract).
17. **Dataset construction and labelling:** Benchmark sets as provided; the single training example is unlabeled and unanswerable by construction (Abstract).
18. **Evaluation split:** Benchmark sets as reported; split naming not stated in the abstract. Not extracted from the body yet.
19. **Metrics and metric definitions:** Abstention behaviour on unanswerable items, unanswerable reasoning length, and comparison against full-dataset training; exact metric definitions not stated in the abstract (Abstract).
20. **Threshold, abstention and decision rule:** The failure mode targeted: the model diagnoses a missing premise in its chain of thought, then overrides that diagnosis, invents an assumption, and commits to a fabricated answer. The update collapses this override behaviour nearly ten-fold (Abstract).
21. **Calibration reporting:** The abstract claims calibrated abstention across seven benchmarks; no calibration measure is named in the abstract. Not extracted.
22. **Retrieval method:** None. No retrieval component.
23. **Retrieval quality measured separately:** Not applicable.
24. **Headline results:** Ten updates on one example cut unanswerable reasoning length roughly in half and outperformed full-dataset training over more than a thousand examples on Qwen3-4B and Qwen3-8B (Abstract).
25. **Ablations:** Controlled ablations and mechanistic analyses: the update concentrates into a low-rank subspace orthogonal to deduction and safety refusal, leaving latent premise detection intact (Abstract).
26. **Failure modes reported:** Override unfaithfulness: explicit premise-missing diagnosis followed by a fabricated committed answer (Abstract).
27. **Field notes (notable claims not bearing on RQ1 to RQ5):** The diagnosis-then-override pattern is the text-reasoning analogue of a verifier that flags insufficient evidence and still emits a verdict; LAYA's abstention accounting should keep the two stages separate where its own traces allow it.
28. **Limitations stated by authors:** Not extracted (body not read).
29. **Limitations noted by extractor:** Single model family (Qwen3); text-only reasoning tasks, no image-text pairing; abstract-level extraction in this pass; the one-example claim is strong and rests on the authors' own ablations, not yet independently checked.
30. **Funding and conflicts:** Not extracted.
31. **Code and data availability:** Not extracted.
32. **Reproducibility detail:** Update count (ten), example count (one), and label count (zero) stated in the abstract; hyperparameters not extracted.
33. **Risk of bias notes:** Authors evaluate their own method on benchmarks they selected; no independent replication known at extraction time.
34. **Extractor confidence:** Moderate for abstract-level claims; low for any body detail not listed here.
35. **Comparability verdict:** No, not comparable
36. **Comparability scoping note:** No: different datasets (text reasoning benchmarks), different task (premise-missing arithmetic and QA, not image-text misinformation pairing), no shared split, metric definition, or decision rule with any LAYA result. Background for RQ3 only.
37. **Discrepancies and unresolved disagreements:** None found at abstract level. Board pass 2026-12-01: skeptic held that a one-example training claim cannot transfer to multimodal verdict abstention without a direct test; methods reviewer agreed and scoped the paper to Background for RQ3 only, with no claim recorded as settled. Full-body extraction still owed; this row is partial by design.
