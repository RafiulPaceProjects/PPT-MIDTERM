# Lane 2: Review-Paper Positioning and Research Rating
# LAYA / CS 668 Team 3, 2026-12-01. Desk work, $0.
# Sources: LAYA_FINAL_RECORD.md, COMPLETE_RESEARCH_STATUS_2026-11-30.md,
# SYSTEMATIC_REVIEW_PROTOCOL.md v1.1, extractions/ corpus (161 files,
# sampled), finals/paper/short/paper.tex, Harika text-track doc and the
# IV-A draft built from it, Ananya image-track section in Technical Draft 2.

## 1. Rating, reviewer style (each score out of 10, one line of evidence)

### (a) The review corpus and protocol
- Soundness: 8. The protocol is PRISMA 2020 and Cochrane based, written before
  screening, with a 37-field piloted form, a comparator versus background rule,
  and comparability as a recorded per-paper verdict (fields 35 and 36); sampled
  extractions are full, quoted, and honest (Aletheia: overall High concern,
  comparability No, its own abstract-versus-table gap flagged in field 37).
- Novelty: 6. Carrying health-review discipline (dual extraction, domain-level
  risk of bias, no silent normalising) into an ML benchmark literature that
  almost never does this is uncommon and worth a methods paragraph, but the
  protocol is an adaptation of published method, not a new method.
- Completeness: 5. 161 extraction files exist, but the protocol's own
  mandatory rule is unmet: fields 16 to 25 and 33 to 36 still have no second
  human reader, the extraction counts on file disagree with each other (152
  stated in the status ledger, 161 files on disk, brain table counts from
  swarm checks differ again), and no PRISMA flow counts or written synthesis
  by research question exist yet.

### (b) Text case study (Harika)
- Soundness: 7. Every score is read against its own majority baseline, ISOT is
  correctly demoted to an in-collection reference after a 100 percent overlap
  check, calibration is measured (ECE 0.005 to 0.018 on WELFake, 0.23 to 0.43
  outside), and the limits are stated in the source doc itself; held back by
  the third-party FakeNewsNet copy (426 articles, labels flipped and never
  verified against PolitiFact) and a final-run-only seed policy after a
  60.6 versus 55.9 percent swing on the same settings.
- Novelty: 4. The models and the in-collection-to-zero-shot drop are standard;
  the additions with real value are the agreement-as-warning-signal read
  (99.88 vs 87.13 percent on WELFake, 63.51 vs 41.13 on FakeNewsNet, absent
  on LIAR) and the confidence-does-not-travel measurement, both modest.
- Completeness: 7. All planned items ran: full DistilBERT, ensemble, RBF
  kernel check, agreement by confidence band, LIME and SHAP; FakeNewsNet at
  n = 426 with a margin of error near 5 points is thin for the weight the
  synthesis paragraph puts on it.

### (c) Image case study (Ananya)
- Soundness: 7. Exact and near-duplicate removal across splits, identical
  preprocessing for real and fake at every step (which removes the PNG versus
  JPEG and fixed-size shortcuts), chance bands printed beside every AUC, and
  three seeds with ranges in phase one; phase two reports point AUCs with
  thinner variance reporting than phase one.
- Novelty: 6. The joint measurement is the claim: leave-one-generator-out
  transfer, a resolution ladder, a frozen-feature cue ablation, and a test on
  sources outside the benchmark family, in one design; the finding that the
  best size for unseen-generator transfer (224px, 0.886) is the worst for
  external sources (CIFAKE test 0.427, below chance) is a real result, and
  the ablation cuts against the field's usual story (the frequency block
  contributes near zero; CLIP and DINOv2 carry the transfer).
- Completeness: 8. Two phases, per-generator tables, single versus
  multi-source training isolated (+0.35 to +0.42 AUC from breadth alone),
  per-cue ablation, and two external sources; the most finished of the
  three empirical parts.

### (d) The LAYA novel part
- Soundness: 6. The audit culture is the strongest in the project: a scorer
  defect found and corrected by recomputation, an exposure ledger, the CAL-1
  correction, and self-refuting results printed rather than buried. But the
  record's own verdicts cap the score: H2 NOT MET (NewsCLIPpings 0.5104
  against a 0.5141 baseline), H3 NOT MET (VERITE transfer 0.3506, flat), the
  Stage B evidence headline overturned by its own audit (falsified accuracy
  0 of 148), and Session 1 E1: the winner's tune read does not survive
  re-execution (0.5013 against the recorded 0.7389 and the resimulated
  0.6261, though accuracy 0.6381 reproduces the ledger exactly).
- Novelty: 8. The model is not novel; the accounting is. A typed arbitration
  (choice plus scalar screen, disagreement recorded as uncertain) reported
  under co-primary accountings, with a three-leg restatement test for any
  abstention claim, is a reporting standard this literature does not have,
  and the corpus backs the gap: extraction field 24 records abstention
  handling as None reported or absent in system after system.
- Completeness: 5. E3 and E4 never ran (the membership file never reached
  the pod), D0 came back below its line (AUC 0.5857 against the 0.70 line,
  baseline 0.5160), seed variance is registered and unrun, the E1 and D0
  per-item files are still pod-reported with the capture pull pending, and
  the W1 checkpoint's byte identity is unprovable from a truncated recorded
  hash.

## 2. What a full review paper with a novel part requires that the drafts do not yet have

The current drafts are a study paper (the short paper's shape: Protocol,
Part I, Part II, two contribution sections) plus two track sections. A
review paper is a different object. Missing pieces, in the order a referee
will look for them:

1. A taxonomy. The review needs an explicit organising scheme for the
   field, stated early and used everywhere after: the natural one here is
   the protocol's own five questions (typed decisions, benchmark standing,
   abstention, calibration, evidence), crossed with a system axis (what
   the system reads: pair only, retrieved evidence, metadata) and a
   decision axis (single label, probability, typed output with an
   uncertain state). Every included study, and all three team parts, get
   placed in it. Without the taxonomy the paper is a long related-work
   section, not a review.
2. Coverage criteria a reader can check. The protocol has them (inclusion
   I1 to I6, exclusions E1 to E8, date bound, databases and search strings
   in the run's search log), but the paper must print the PRISMA flow with
   real counts that add up, the search date, and the declared fallback
   where dual screening or dual extraction was not full. Right now the
   counts do not reconcile across the study's own files, and the dual
   human check is still owed; both must be closed or declared as limits
   in the paper, in those words.
3. Comparison tables built under the review's own rule. One comparability
   table, comparators only (field 12), each number carrying its split,
   metric definition, decision rule, and scoping wording (fields 35 and
   36) in the same cell. Background papers stay in the narrative. The
   extractions already hold every field needed; the table has simply
   never been assembled. A second table the review frame makes possible,
   and the study paper cannot: a field-wide abstention and calibration
   reporting table (fields 20, 23, 24 across the corpus), which is the
   evidence base for the novel part's claim that the gap is real.
4. Synthesis by question, not by paper. Sections organised by RQ1 to RQ5,
   each ending with what the evidence supports and under what conditions,
   per the protocol's Section 5.1. The two case studies belong inside
   this structure as worked examples: the text track inside calibration
   and transfer, the image track inside benchmark standing and shortcut
   learning, each introduced as the team's own replication of a failure
   mode the review documents in others.
5. The novel part placed after the gap is proven, with claim discipline.
   LAYA enters only once the corpus tables show that abstention is
   unaccounted and calibration is unreported across the field. Its claims
   then follow the study's own rules: every headline printed with its
   restatement (decided fraction, lost-correct count, delivered risk),
   both accountings co-primary wherever Stage B or Arm W is mentioned,
   fitted numbers never cited as registered ones, and the E1, D0, CAL-1,
   and MJ1 corrections carried in the text, not in footnotes. The short
   paper already does most of this; the review must not loosen it while
   merging three authors' sections into one voice and one reference list.

## 3. The strongest honest novel claim, and the claims LAYA must not carry

Strongest claim LAYA can carry in the review frame:

"In this literature, a headline accuracy gain can be an abstention
artifact, and nothing in the standard reporting format would show it.
Across 161 extracted studies, abstention handling and calibration are
routinely unreported; in our own registered experiments the effect is
not hypothetical: our best-looking evidence result, a headline gain of
+0.2467, is flat once uncertain items are counted (0.5133 against
0.5167), with falsified accuracy of exactly 0 of 148 underneath it, and
the mirror-image failure appears in the Wikipedia arm. We therefore
propose and demonstrate a restatement standard for abstaining systems:
no claim stands unless it survives, side by side, its decided fraction,
its lost-correct count against its own no-abstention read, and its
delivered risk with a paired interval. Under that same discipline, one
positive result survives intact: a 201M typed-decision model fine-tuned
on 490 items scores macro-F1 0.6020 on the one fully specified
MMFakeBench test protocol, second overall and first among trained
systems on that protocol."

Why this is the strongest: it is the only claim that the study's own
audits strengthened instead of weakening, it is backed by the corpus
(the review's evidence) and by the experiments (the demonstration), and
it needs no number that E1, D0, CAL-1, or the scorer audit touched.

Claims LAYA must NOT carry, each with its reason on the record:
- That retrieved evidence improves accuracy. Stage A is NOT POSITIVE
  (+0.0200, interval crosses zero); Stage B's headline is an abstention
  collapse; Arm W's two threshold views disagree in sign.
- That the recipe transfers. H2 and H3 are NOT MET; NewsCLIPpings
  hardens at scale (Amendment 15, paired delta -0.3833); the VERITE
  adapted success criterion is NOT MET (+0.010, interval [-0.080,
  +0.095]).
- The tune figure 0.7389 as a result. E1 re-execution returned 0.5013;
  0.7389 may appear only as the recorded selection read with the E1
  verdict beside it.
- The AUC 0.9302 as a held-out anchor. It was computed over items
  including training items; the clean confirmation-300 AUC is 0.8387,
  interval [0.8044, 0.8731] (MJ1).
- The full-set VERITE ADAPTED 0.4725. Contaminated by construction
  (801 of 1,001 rows are its train and tune side); the clean read is
  0.330.
- Any calibration claim for a temperature fitted on the training
  distribution. CAL-1 refutes it on held-out items (ECE 0.1056 raw
  against 0.3955 fitted); only the matched-distribution fit transfers.
- The delivered risk 0.3614 as a passed leg 3. The 0.40 target was an
  unregistered draft; the number prints as an arithmetic comparison
  only (MJ6).
- A ranking-fix result of any kind. D0 is below its line and E3 and E4
  have not run; the registration may be described as future work, not
  as evidence.

## 4. Top 5 gaps, ranked by damage if left open, cheapest fix for each

1. The dual human check is owed, and the protocol makes it mandatory.
   Damage: the review's method claim ("extracted twice, independently")
   is false as it stands, and a referee who asks collapses the paper's
   main structural advantage. Cheapest fix: the narrowed route already
   on file (F10): a second human reader checks fields 16 to 25 and 33
   to 36 for the 8 census systems only, declared in the paper as the
   checked subset with the rest under the declared fallback. One
   teammate session, $0.
2. The winner's selection story contradicts itself until E1 is printed
   beside it everywhere. Damage: the novel part's one surviving
   positive number (0.6020) was selected by the read E1 failed to
   reproduce; if 0.7389 appears anywhere unqualified, the paper's
   claim discipline, its whole selling point, is broken by its own
   hand. Cheapest fix: a wording pass, no compute: every appearance of
   0.7389 carries "recorded selection read; re-execution 0.5013 (E1)",
   the same treatment the short paper already gives the restatement.
3. No taxonomy, no PRISMA flow, no comparability table assembled.
   Damage: without these three objects the submission is a study paper
   with a long literature section, and the review framing fails at the
   first referee paragraph. Cheapest fix: pure desk work from existing
   fields: build the flow counts from the search log, the taxonomy
   from RQ1 to RQ5, and the comparability table from Comparator-role
   extractions only. Days of desk work, $0, no new data.
4. E3 and E4 unrun, so the novel part ends on a registration, not a
   result. Damage: the ranking diagnosis (the missing nature is
   ranking; clean AUC 0.8387 on MMFakeBench against 0.47 to 0.54
   elsewhere) is the paper's forward claim, and its registered test
   is empty; D0 alone (0.5857, below the line) reads as a dead end
   instead of a first step. Cheapest fix: the morning resume session
   already scripted in the status file: reconstruct the membership
   file on the pod from the carve, verify its hash before training,
   run E3 then E4, capture by download. One hub session, $0.
5. The two case studies enter the paper as teammate reports, not as
   studies checked under the review's own form. Damage: the review
   appraises 161 outside papers with fields 16 to 25 and 33 to 36 and
   then quotes its own two case studies from unchecked drafts, an
   asymmetry a referee will find (the text track already needed two
   corrections from its full source doc, and its reference numbering
   clashes with the combined list). Cheapest fix: run both tracks
   through the extraction form as internal studies, one desk pass
   each, and merge one reference list; the image track's numbers get
   one independent recomputation from its tables at the same time.

## Bottom line for positioning

Frame: systematic review of multimodal misinformation detection,
organised by typed decisions, benchmark standing, abstention,
calibration, and evidence; two worked case studies (text, image) that
replicate the field's two commonest failure modes under the review's
own accounting; one novel contribution, the abstention-accounting
restatement standard, demonstrated on LAYA's registered experiments
across MMFakeBench, NewsCLIPpings, and VERITE, with the one surviving
positive benchmark result (0.6020) carried as evidence the discipline
still lets a real claim stand. That frame is honest on the current
record, and every gap above has a fix that costs time only.
