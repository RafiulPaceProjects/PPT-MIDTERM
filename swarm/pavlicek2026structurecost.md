# Extraction — When Does Structure Earn Its Cost? Graph Paths, Model-Guided Flat Search and the Judge in Multi-Hop Fact-Checking (protocol v1.1)

1. Study ID: Pavlicek2026structurecost
2. Report ID: arXiv:2612.21944v1 (submitted 14 Dec 2026). No linked reports found. Same author group as Pavlicek2026tribunal and Pavlicek2026factcheckerrors, different study.
3. Authors: Martin Pavlicek, Martin Kotyrba, Eva Volna.
4. Year: 2026.
5. Title: When Does Structure Earn Its Cost? Graph Paths, Model-Guided Flat Search and the Judge in Multi-Hop Fact-Checking
6. Venue: arXiv preprint (cs.IR, cs.CL).
7. arXiv:2612.21944; code not read in this pass.
8. Extractor: swarm chair, 2026-12-17 (single extraction, LLM-assisted; dual-extraction fallback declared).
9. Form version: protocol v1.1 (2026-11-24)
10. Status: Partial. Abstract read in full via the arXiv listing; full method and limitations not read.
11. Eligibility: I1 original evaluation, I2 RQ5 evidence retrieval, I3 background only (no LAYA benchmark), I4 arXiv 2026, I5 English, I6 full text retrievable, read in part and declared.
12. Role: Background. No LAYA benchmark result.
13. Aim: Test whether reserving a connected chain of passages, rather than ranking passages independently, improves complete multi-hop evidence recovery, and how the judge model size changes the downstream accuracy gain.
14. Method: Independent ranking versus chain reservation when selecting eight passages from the same forty candidates; graph extracted from text versus model-guided flat search; two final-selection embedders (MiniLM, BGE); two judges (9B, reasoning 27B) on the same stored HoVer packets.
15. System: Name graph without alias resolution; model-guided flat search; MiniLM and BGE for final selection; 9B and 27B judges.
16. Datasets: Three held-out fictional worlds of 1,000 passages each; 400 HoVer claims requiring three or four Wikipedia pages.
17. Construction: Fictional worlds constructed by the authors; HoVer is an established benchmark.
18. Split: Held-out fictional worlds; HoVer claims as stated in the abstract.
19. Metrics: Complete multi-hop evidence recovery rate; downstream verdict accuracy on stored packets; cumulative language-model time.
20. Decision rule: Select eight passages from forty candidates, by independent ranking or by chain reservation.
21. Headline results (as read): On fictional worlds, graph path reservation raises complete recovery from 14.6% to 88.5%; recovery falls to 57.3% when three fixed rewrites remove familiar relation cues. On HoVer, the name graph and model-guided flat search nominate complete evidence for 84.0% and 83.5% of claims. With MiniLM, reservation raises recovery from 40.5% to 49.2% (graph) and from 40.2% to 72.2% (guided search). With BGE, the reservation gain shrinks to 2.2 points (graph) and 16.5 points (guided search). The graph uses less cumulative language-model time beyond about 383 queries per complete build. On the same stored HoVer packets, the accuracy advantage of guided search over hybrid retrieval rises from 2.2 points with a 9B judge to 13.0 points with a reasoning 27B judge; paired change 10.8 points (95% interval 5.8 to 16.0).
22. Source: Abstract as surfaced on the arXiv listing, read 2026-12-17.
23. Calibration: None reported in the sections read.
24. Abstention: None.
25. Evidence retrieval: Core point: ranking passages one by one can discard a bridge passage that only matters as part of a chain; reserving the best connected path raises complete evidence recovery sharply in the constructed worlds and moderately on HoVer, and the gain depends on the final-selection embedder.
26. Relevance to LAYA: (Shown, in its own setting) Evidence completeness is a selection-rule property, not only a retrieval-pool property: the same forty candidates yield very different complete-evidence rates under independent ranking versus chain reservation. (Inference, labelled) A LAYA retrieval read that reports pool recall alone can overstate usable evidence; a complete-set recovery read on the same stored packets is the stricter measure. Validation and tune splits only; no MMFakeBench test implication.
27. Notable non-relevant: The judge-size interaction is large: the same evidence packets give a 2.2 point or a 13.0 point advantage depending on the judge, so evidence-method comparisons are confounded by judge capacity unless packets and judge are both held fixed, as done here.
28. Authors' conclusions: Structure earns its cost where chains matter, but the recovery gap persists and the benefit varies with embedder and judge (abstract).
29. Limitations stated by authors: None extracted from the abstract; the rewrite condition shows the graph gain depends on familiar relation cues.
30. Extractor limitations: Partial read, abstract only; per-world numbers, cost accounting detail and full limitations not extracted.
31. Funding and conflicts: Not reported in the sections read.
32. Availability: Not read in this pass.
33. Risk of bias: (a) Selection, some concerns: fictional worlds are author-constructed, which can favour the proposed structure. (b) Missing data, cannot tell from an abstract read. (c) Measurement, low concerns: complete recovery is direct. (d) Leakage, cannot tell. (e) Deviations, cannot tell.
34. Overall: Some concerns, mainly from the partial read and the constructed-world design.
35. Comparability verdict: No, not comparable.
36. Scoping note: No number may sit beside a LAYA number: HoVer and constructed fictional worlds, text-only multi-hop fact checking, not multimodal veracity on the LAYA benchmarks.
37. Discrepancies: None found in the sections read. Board pass (chair, 2026-12-17): proponent (same candidate pool and same stored packets across arms, paired interval reported for the judge contrast, embedder sensitivity reported against the authors' own method) against skeptic (abstract-only read, single preprint, headline 88.5% comes from author-built fictional worlds where the graph method has a structural advantage, and the HoVer graph gain with the stronger embedder is only 2.2 points). Outcome: Background confirmed; the complete-set recovery point is recorded as the run note; no number is recorded as a LAYA comparator and nothing is settled against a live claim.
