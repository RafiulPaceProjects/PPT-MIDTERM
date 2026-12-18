# Extraction — Influence Is Not Support: Detect Disagreement, Verify Support in Retrieval-Gated Medical QA (protocol v1.1)

1. Study ID: Murali2026influence
2. Report ID: arXiv:2612.12552v1 (submitted 8 Dec 2026).
3. Authors: Prashanth Kumar Murali.
4. Year: 2026 (v1).
5. Title: Influence Is Not Support: Detect Disagreement, Verify Support in Retrieval-Gated Medical QA
6. Venue: arXiv preprint (cs.CL, cs.AI, cs.IR).
7. Identifier: arXiv:2612.12552; https://arxiv.org/abs/2612.12552v1
8. Extractor: swarm chair, 2026-12-18 (single extraction, LLM-assisted; dual-extraction fallback declared per protocol sections 3.3 and 4.1).
9. Form version: protocol v1.1 (2026-11-24)
10. Status: Partial. Abstract and submission metadata read in full from the arXiv page on 2026-12-18; full text not read in this run, so fields beyond the abstract are marked as not stated in the sections read.
11. Eligibility: I1 original work with own results, I2 RQ5 (retrieval role and evidence support) and RQ3 (fallback and abstention-adjacent gating), I3 background only (see field 35), I4 arXiv 2026, I5 English, I6 abstract retrieved; full text retrievable but not read this run.
12. Role: Background. Basis: the task is medical QA on PubMedQA, not misinformation detection, and no result is on NewsCLIPpings, VERITE, or MMFakeBench, so no number from it can sit beside a LAYA number.
13. Aim: Show that a counterfactual retrieval gate that admits evidence when it changes the model answer measures influence, not support, and test a separate quote-required support verifier.
14. Method: Controlled arms over a 17-passage retrieval pool (source abstract present, no abstract, or a similar study abstract with a different conclusion); 150 exploratory and 350 held-out questions; a pre-registered test with Holm correction; a post-hoc edited-source arm.
15. System: gpt-4.1 as the answering model, a cheap-scout movement gate, and support verifiers (Sonnet and gpt-4.1) that must quote the passage establishing the answer, as reported in the abstract.
16. Datasets: PubMedQA, 500 questions. No LAYA benchmark is used.
17. Construction: Retrieval pools constructed per question from the source abstract, its absence, or a similar-study abstract with a different conclusion, as reported in the abstract.
18. Split: 150 exploratory, 350 held out, as reported in the abstract.
19. Metrics: Answer movement rate, paired 90 percent intervals on movement differences, verifier acceptance rate, and accuracy against naive RAG and closed-book baselines, as reported in the abstract.
20. Decision rule: Movement gate admits evidence when the answer changes; support verifier accepts only with a quoted establishing passage; on no support, fall back to the closed-book answer.
21. Headline results (as reported in the abstract): On held-out questions the answer moved on 32 to 33 percent in each arm, and paired 90 percent intervals rule out differences larger than about 8 points. The verifier accepted 74 percent of answers with the source abstract and 6 to 7 percent without it. The pooled gain over naive RAG (0.635 vs 0.538) reflects a mixture in which two pools in three lack support. In the edited-source arm, verifiers accepted 70 percent (Sonnet) and 90 percent (gpt-4.1) of naive answers, about as often as with the unedited source.
22. Source: Abstract of arXiv:2612.12552v1, read 2026-12-18.
23. Calibration: No calibration measure reported in the sections read; paired intervals are reported for movement differences.
24. Abstention and selective prediction: No abstention as such; the fallback to the closed-book answer on no support is the nearest analogue, and verifying only answers that disagree with closed-book costs half as much as verifying everything.
25. Evidence retrieval: Central. Answer movement is shown to be a signal of influence only; a separate support test must decide whether the passage backs the answer, and support verifiers cannot tell that a passage itself is wrong (edited-source arm).
26. Relevance to LAYA: (Inference, labelled) For LAYA evidence reads, a verdict that changes when evidence is added does not by itself show the evidence supports the new verdict. Movement and support are separate quantities and should be reported separately in any retrieval-gated LAYA read. No LAYA number is changed by this paper.
27. Notable non-relevant: The author notes two of the three pre-registered hypotheses follow largely from the design, and reports the pooled gain as a function of how often the source is present rather than as a single headline.
28. Authors' conclusions: Answer movement can flag answers worth checking, but a separate support test must decide whether the passage backs the answer.
29. Limitations stated by the authors: The pooled gain depends on the mixture of pools; support verifiers cannot detect a wrong passage (abstract).
30. Limitations identified by the extractor: Abstract-only extraction this run; medical QA does not map directly to LAYA image-text verification; single-author preprint.
31. Funding and conflicts: Not stated in the sections read.
32. Code and data: Not stated in the sections read.
33. Risk of bias: (a) Selection — Some concerns: abstract-only read. (b) Missing data — Some concerns: full text not read. (c) Measurement — Low concern on the held-out pre-registered test as reported. (d) Leakage — The design separates exploratory and held-out questions as reported. (e) Deviations — Post-hoc arm and post-hoc gate margin are labelled as such in the abstract.
34. Overall quality: Some concerns, from the partial read. Supports background use on retrieval gating only.
35. Comparability verdict: No, not comparable.
36. Scoping note: No dataset, split, or metric is shared with any LAYA read. No number from this paper enters numbers_registry.
37. Discrepancies and board pass: Board pass (chair, 2026-12-18): proponent case (clean separation of influence from support, pre-registered held-out test, honest mixture reporting) against the skeptic case (different task, single author, abstract-only extraction, no LAYA benchmark). Outcome: Background only, no registry entry, no settled claim. One scoped consequence is recorded: in a LAYA evidence read, verdict movement under added evidence is not evidence of support.
