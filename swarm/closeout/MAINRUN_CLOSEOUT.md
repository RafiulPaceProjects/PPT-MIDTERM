# Main Run Close-Out: LAYA v1 Study

Written 2026-11-29. Desk work, $0. Every number below traces to a
named source: LAYA_FINAL_RECORD.md (the record),
mainrun_artifacts/money_ledger_final.json (the v1 money ledger),
the research-brain runs table (ref ztiwwlmdqcbpvrmcswna, pulled
2026-11-29), v2_probe/ANALYSIS_GAPS.md, mistakes.md, and
AGGREGATED_RESULTS_2026-11-29.md section 6. A number that could
not be traced is flagged in place, never printed as fact.

## 1. What the main run was

The v1 study ran on 2026-11-22 on one secure RTX 4090 pod, about
7.6 hours of pod life (money ledger: go about 15:33 ET, terminated
about 23:07 ET). The model is LAYA-Vision (checkpoint
thaitea/laya-vision, revision f2fe3c1), 201,161,347 parameters,
answering typed questions about an image and caption pair (record
section 1).

The design was registered before the run. A grid on MMFakeBench:
two arms (full fine-tuning with the vision tower frozen,
114,728,323 trainable parameters; LoRA rank 16) by two losses
(the library rlcd objective and soft_ce) by three step budgets
(245, 490, 735), trained on 490 items (980 records, both question
forms) and selected on a tune split of 105 items. Five hypotheses
(H1 to H5) were registered in advance.

The winner is full fine-tuning, soft_ce, 735 steps, tune
macro-F1 0.7389. The MMFakeBench test split was scored exactly
once, after selection: macro-F1 0.6020 against a 0.2037 baseline
(delta +0.3983, paired resampling interval [0.3853, 0.4108],
n = 9,999), test accuracy 0.6130. The test split stays closed.
The same run carried a NewsCLIPpings arm trained on a 2,001-item
train carve, a VERITE transfer read with no VERITE training, and
the calibration stage. V2 (EvidenceGate, the wording drill-down,
the Wikipedia arm) and the uplift session of Amendments 14 to 16
followed on 2026-11-23 and are in the ledger below because the
money is shared.

## 2. Verified operations ledger

### 2.1 The research-brain runs table

Pulled 2026-11-29: 135 rows, 2026-11-22 to 2026-11-29. Exactly
three rows carry a cost; the other 132 are $0 desk, review, and
hourly swarm rows (1 row on 11-22, 3 on 11-23, 2 on 11-24, then
25 to 29 per day of swarm and desk work). The three paid rows sum
exactly to the table total of $12.2174:

| Date (UTC) | Run | Cost | Source |
| --- | --- | --- | --- |
| 2026-11-22 | Study phase: v1 main run | $6.83 | runs row 9cbb865e; money ledger total_pod_spend_usd 6.83 |
| 2026-11-23 | Study phase: v2 probe, closing phase pod | $3.3391 | runs row 368e4ce2; record section 8.1 |
| 2026-11-23 | Study phase: uplift session, Amendments 14 to 16 | $2.0483 | runs row 6e416d60; record section 8.1 |

### 2.2 The RunPod balance chain

The record (section 8.1) and the money ledger give balance reads,
not estimates, at each phase boundary. The drops between reads:

| Span | Reads | Drop | Itemised as |
| --- | --- | --- | --- |
| V1 main run | $9.7725 in, credit about $10.05, out $12.9967 | $6.83 | the v1 pod (money ledger; credit is a bracketed estimate, about $0.10 uncertainty) |
| First probe pod | $12.9967 to $9.94 | $3.0567 | about $3.05 of probe pod sessions |
| Mid-probe pods | $9.94 to $8.6874 | $1.2526 | $1.20 unreachable pod plus $0.14 wedged pod (see flag C) |
| V2 closing pod | $8.6874 to $5.3483 | $3.3391 | exact against runs row 368e4ce2 |
| Unitemised drift | $5.3483 to $5.3188 | $0.0295 | identified in the record's ledger note, not itemised |
| Uplift session | $5.3188 to $3.2705 | $2.0483 | exact against runs row 6e416d60 |
| Post-termination settlement | $3.2705 to $3.2084 | $0.0621 | settled after termination (record ledger note) |

### 2.3 Reconciliation

- The delivered totals close exactly: funded $19.83 minus final
  balance $3.2084 equals spent $16.6216 (AGGREGATED_RESULTS
  section 6; record ledger note).
- The balance-read drops above sum to $16.6183. The residual
  against $16.6216 is $0.0033, inside the rounding of the funded
  total itself (start balance $9.7725 plus the bracketed credit
  $10.05 is $19.8225, stated as $19.83). At the level of the
  reads, the chain reconciles.
- The runs table is a partial ledger. It carries $12.2174 of the
  $16.6216. The remaining $4.4042 sits in the probe-pod spans and
  the two small drifts, all named in the table above from balance
  reads ($3.0567 + $1.2526 + $0.0295 + $0.0621 = $4.4009, with the
  same $0.0033 rounding residual). Anyone reading the runs-table
  total as the study's spend understates it by $4.4042.

### 2.4 Flags (not smoothed)

- FLAG A, pre-run sunk costs, $0.89. The money ledger itemises
  rehearsal $0.17 and pre-grid burn $0.72, spent before the v1
  pod deployed. This money appears in no runs row, and it cannot
  be added on top of the balance chain: doing so overshoots the
  funded-minus-balance spend by $0.8867, about the item itself.
  It was spent before the chain's first read, and the sources do
  not say which funding tranche it drew from. The $16.6216 figure
  is therefore the balance-chain spend; whether the $0.89 sits
  inside it or before it is unresolved in the sources.
- FLAG B, triage calls, $0.50. Record section 8.1 itemises
  retrieval triage calls (repair $0.35, VERITE resume segment
  $0.10, assembly $0.05) outside the pod costs. They appear in no
  runs row and outside the RunPod chain, and no source checked
  names the pot that paid them. The DeepSeek balance of $5.68
  (AGGREGATED_RESULTS section 6) is a balance only; no starting
  figure is on file, so no attribution is possible from the
  sources. Hosted writing-model spend for the v1 run itself was
  $0 (record section 8.1; money ledger gemini spend 0), and the
  paid Gemini key sits at minus $2, never used.
- FLAG C, mid-probe rounding, $0.0874. The itemised burns for the
  mid-probe span ($1.20 + $0.14 = $1.34) overstate the read drop
  ($1.2526) by $0.0874. The record's own ledger note declares
  about $0.08 of high rounding in exactly this itemisation, so
  the flag matches the record's disclosure rather than adding a
  new discrepancy.

## 3. Claims ledger

Traced to record section 7. One line each.

Claims that survive strict accounting:

1. Small-data fine-tuning works where falsity is stylistic: the
   winner reaches MMFakeBench test macro-F1 0.6020 against 0.2037
   from 490 training examples, test scored once. H1 and H4 stand.
2. The same recipe does not transfer to per-item factual pairing:
   NewsCLIPpings 0.5104 against 0.5141 and VERITE transfer 0.3506
   against 0.3467 are clean negatives (H2, H3 not met), and the
   Amendment 15 scale probe hardens the null at 10,040 train
   items. Adaptation gains are dataset-conditional.
3. Calibration fitted on one distribution can harm another, and a
   matched fit repairs it: calib-fitted T = 8.4214 degrades
   held-out ECE from 0.1056 to 0.3955; a split-half fit
   (T = 1.65) improves held-out ECE from 0.0994 to 0.021. H5
   stands with the CAL-1 qualification.
4. Evidence at the frozen model gives at most a small gain this
   study could not confirm: Stage A +0.0200, interval across zero
   under both accountings.
5. One wording result replicates in ranking, and its trained form
   replicates outright: the direct-probability noul; a model
   trained on that single wording posts a noul AUC of 0.8730 on
   untouched validation where the base model's screen sits at
   0.4308 (stored value; see the dispute in section 4).
6. Fitted operating points are the fragile part of a small
   screen: sixteen of eighteen fitted temperatures hit the grid
   cap, so a confirmation run has to be designed in from the
   start.
7. Live retrieval is not a reproducible instrument at a one-day
   lag (mean Jaccard 0.2161 on the re-retrieval audit); frozen,
   hashed snapshots are the experiment.

Claims that died:

1. The Stage B evidence headline: +0.2467 under headline
   accounting was an abstention collapse; falsified detection
   under the registered accounting is zero.
2. The cross-stage improvement story: the stored +0.4367 was a
   scorer defect; the corrected +0.0500 crosses zero, and the
   pair-only cross-stage comparison reverses sign.
3. The drill-down deployments on NewsCLIPpings and VERITE: under
   the corrected registered rule W0 stands on both, and the
   VERITE winner does not transfer (Phase 3 AUC 0.4764).
4. The MMFakeBench battery as a settled deployment: it stands on
   its tune record, and its confirmation on untouched items
   failed; not admissible.
5. Wikipedia evidence as a headline improvement: both threshold
   views cross zero with opposite signs; Arm W's value is
   diagnostic, not a gain.
6. The EvidenceGate trigger as a routing device at its registered
   threshold: it fired on every pilot item, so per-item routing
   on this trigger remains untested as a selective device.
7. The expectation that in-benchmark adaptation would lift VERITE
   accuracy: the registered prediction of the low-to-mid 0.40s
   missed at 0.330, and the v1 recipe plus evidence does not
   close the VERITE gap.

## 4. What remains open after close-out

- The disputed Phase 3 AUC. The stored phase3_noul_eval.json
  values (AUC 0.8730, accuracy 0.7967) disagree with a
  recomputation from the stored prediction files (AUC 0.8775,
  accuracy 0.8033), and no stored artifact identifies the
  mechanism (ANALYSIS_GAPS section 4b). The stored values remain
  canonical: they came from the registered run-time evaluation
  and are the lower of the two reads. Flagged DISPUTED in the
  registry.
- Two unverifiable figures. The winner validation macro-F1
  0.7571 and the NewsCLIPpings Phase 3 ECE 0.0421 circulated in
  study documents but trace to no stored artifact (mistakes.md).
  Both stay flagged and are never cited.
- Registered tests that were unrun when the record closed, now
  running on the NRP JupyterHub A100 under the 2026-11-29 final
  plan: Run 1, the loop test (H-H); Run 3, the W1 retrain, which
  re-gates the loss-masking audit at its step 0; Run 2, the
  sufficiency race (N5), which waits on the registration decision
  to use all 204 tune items instead of the registered 200. The
  similarity audit still waits on one approved network window.
- The full-split NewsCLIPpings run (Amendment 17, 70,635 train
  items as built) is registered and prepared since 2026-11-23
  and still unrun: its funding gate is not met on the RunPod
  route, and the NRP Jobs route that may retire the gate is not
  yet verified. No number in the record depends on it.
- The fact-check inclusion question is untested, not answered
  (board item G10, resolved 2026-11-23): the assembled probe
  evidence holds zero fact-check passages in all 193 non-empty
  sets, so arms P1A and P2A are numerically identical by
  construction.
- Smaller open items from the record: the identity of the
  library rlcd objective against published methods is unverified;
  the LoRA rank-32 collapse mechanism is unverified; one
  competitor figure used in the record (0.5866) carries an
  unverified split, so its ranking position is conditional.

Close-out verdict: the main run is formally closed. The money
chain reconciles at the level of the balance reads, with two
flagged items (the $0.89 sunk-cost placement and the $0.50 triage
pot) reported rather than smoothed. The claims ledger stands at
seven surviving and seven dead, exactly as the record states.
