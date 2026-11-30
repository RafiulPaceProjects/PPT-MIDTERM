# MJ6: the winner's restatement and its delivered risk, 2026-11-29

Script: `leg3_delivered_risk.py`; numbers: `leg3_out.json`.
Source: the stored test scoring file,
`mainrun_artifacts/data/processed/midterm/trained_mmfakebench_test_v1/paired.predictions.jsonl`.
The test split stays closed: this pass reads the stored
scoring, it does not rescore anything.

## The restatement, recomputed

Under the study's arbitration rule at (0.5, 0.5) (an item is
uncertain when its choice-side call and its screen call
disagree), the winner's single test scoring restates as:

- decided fraction 0.6374 (6,373 of 9,999 comparable items;
  paired resampling interval 0.6279 to 0.6468);
- headline accuracy 0.4070 (interval 0.3971 to 0.4166);
- lost-correct 2,059, against the forced read's accuracy of
  0.6130.

These reproduce the recorded restatement (record errata,
2026-11-29, item 3, as cited by the referee) to the digit,
from the stored file.

## Leg 3: delivered risk, computed

Delivered risk is the error rate among decided items: 2,303
wrong of 6,373 decided, **0.3614**, paired resampling interval
(10,000 resamples, seed 20261122) **0.3498 to 0.3734**. Before
this pass, delivered risk had been computed for zero arms; it
is now computed for the headline arm.

## The target's provenance, stated before the comparison

The 0.40 figure comes from
`swarm/fix/dream_debt/STATED_TARGET_DRAFT.md`, committed
2026-11-29 (0906b57, file dated 2026-11-29), before this
computation. Two facts about that draft govern how the
comparison may be stated:

1. The draft is, by its own first lines, a DRAFT: "This text
   is not registered and adopts nothing. It takes effect only
   if the owner registers it." No registration has been
   recorded.
2. Its scope is the EvidenceGate gated mode on the frozen
   NewsCLIPpings probe, bound to that mode's next scored run,
   and it states that it "is never retro-read against stored
   outputs".

So the comparison is arithmetic, not a registered leg 3
verdict: the winner's arbitration delivered risk, 0.3614 with
its whole interval below 0.40, sits under the draft's figure,
and no leg 3 pass is claimed for it. A leg 3 verdict for this
arm would need the owner to register a target for it. What
MJ6 asked for is nevertheless now true: the headline is
printed as three numbers, and the third number exists.

## Where the three numbers now stand

The short paper prints the restatement beside 0.6020 in the
abstract and in the results section, with the delivered risk
and the draft-target caveat in one sentence. Both SARD posters
print the same three numbers beside the 0.6020 headline.

Checker: Muse (AI check), 2026-11-29. The restatement was
recomputed independently from the stored test file in this
pass and matched the recorded values before the risk was
computed.
