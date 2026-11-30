# MJ3: batch-size errata, 2026-11-29

Second-round referee item MJ3. The ranking registration
called batch 4 "the study's standing batch". That is false,
and no receipt on file records batch size, so the correction
rests on the three sources that do state it, which agree.

## The batch actually used

Every training run in this study ran at batch size 8:

- The study trainer's constant: `DEFAULT_BATCH_SIZE = 8`,
  commented "the notebook CONFIG's BATCH_SIZE (not passed
  per-call)" (`finals/code/laya_trainer.py`, line 91). All
  three arm functions (full, head-only, LoRA) default their
  batch_size argument to it, and no call site overrides it.
- The executed notebook's CONFIG: BATCH_SIZE = 8 (the run
  record).
- The final record's own recipe statement (the winner's
  configuration: "batch 8, seed 0"), and the short paper's
  protocol section, which already prints "batch size 8".

So the winner's 735 steps at batch 8 are 5,880 draws; the
grid's 490-step runs are 3,920 draws; the 245-step runs are
1,960 draws. The supplementary data-size axis (122, 245, 490
items at a fixed 490 steps) is 3,920 draws at each size, which
is the repetition confound MJ4 takes up.

## What was wrong, and the fix

`RANKING_FIX_REGISTRATION.md` said, in its recipe constants,
"batch 4 (the study's standing batch, 980 records per 245
steps)". The arms' batch 4 is a registered choice of that
registration, made so the class-balanced batches of 4 the
ranking loss is defined over are the training batch itself;
it was never the study's standing batch. Both copies of the
registration (the repository copy at `swarm/ranking-fix/` and
the working copy at `swarm_tests/ranking-fix/` in misinfo_run)
now read: batch 4 is the arms' registered batch, with the
draws stated (1,000 steps at batch 4 is 4,000 draws, against
the winner's 735 steps at batch 8, 5,880 draws). The arms'
protocol does not change: R1 and C1 stay matched to each
other, which is the comparison the registration exists to
make. The MJ1 restatement is applied in the same edit: the
registration's section 1 no longer calls the 0.9302 full
validation read a held-out anchor; the clean anchors are the
confirmation 300 read of 0.8387 (DeLong interval 0.8044 to
0.8731, swarm/reviewer_response_2026-11-30/mj1/) and the test
read of 0.8372, and the 0.70 line sits in the stretch between
0.5437 and those clean reads.

## The receipt gap, and the new receipt spec

The referee's underlying point stands: `result.json` receipts
store steps but not batch size, so samples seen could not be
recovered from any receipt and had to be reconstructed from
the trainer constant for this errata. The registration now
carries a receipt spec for all future runs under it, and the
same fields are the study's standing requirement from this
date: every training receipt records batch_size and
samples_seen (steps times batch_size) beside steps, plus the
environment provenance the referee's minor 4 names (library
commit, torch and transformers versions, and the input files'
hashes).

Checker: Muse (AI check), 2026-11-29. The trainer constant,
the notebook CONFIG and the record statement were each read
in this pass.
