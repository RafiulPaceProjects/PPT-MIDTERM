# Seed variance: the two clean routes (DRAFT, prepared 2026-11-24, NOT registered, nothing run)

Context. The MMFakeBench test set was scored exactly once (v1 winner, full, soft_ce,
735 steps: test macro-F1 0.6020, n=9,999, paired-resampling interval on the gain
+0.3983 [0.3853, 0.4108] over the 0.2037 baseline). That interval covers item
sampling only. It says nothing about training variance: what the same recipe
scores when it runs again on a different seed. On 2026-11-24 the owner asked
whether a quiet check could be run and not mentioned. It was declined: an
unrecorded read spends the test set, falsifies the "scored exactly once"
statement, and cannot be cited. The two routes below get the same knowledge
in the open. Neither runs until the owner picks one and, for Route A, the
amendment is registered before anything starts.

## Route A: registered replication (Amendment 18, draft text)

1. One additional training run of the exact v1 winner recipe (full arm,
   soft_ce, 735 steps, same data, same splits, same question packs), differing
   only in the random seed. The seed value is written into the registration
   before the run starts. Any recipe element that cannot be held identical is
   named in the registration, not discovered afterwards.
2. The replicated checkpoint is scored on the MMFakeBench test set exactly
   once, under the same registered scoring rule as the first read.
3. Reporting is unconditional: both seeds' test macro-F1 are published in the
   record side by side, with the spread, whatever the second number says.
   The v0.5.0 headline stays in the record as the seed-1 read; the paper's
   claim is updated to a two-seed statement only through a new paper version,
   never by editing v0.5.0.
4. No decision may be conditioned on the outcome: no threshold change, no arm
   selection, no third seed chosen because the second disappointed. If the
   replication lands outside the first read's interval, that is reported as a
   finding about training variance, not iterated on.
5. Route: A100 after the handover verification (one 735-step training run
   plus one 9,999-item inference pass, inside one daily window). Cost $0.
   Fallback: RunPod inside the existing balance, reported before it runs.

## Route B: seed variance without the test set

1. Train two further seeds of the same winner recipe, identical in every
   element except the seed (seeds fixed in the plan before the runs start).
2. Read validation and tune only: macro-F1 and accuracy per seed, spread
   across the three seeds (the v1 winner's validation read is seed 1:
   val acc 0.7690, tune macro-F1 0.7389).
3. The test set is not touched. The result is a training-variance estimate
   for the method, stated as validation-side evidence, and it prices whether
   Route A is worth registering at all.
4. Route: A100 after verification, two 735-step runs, $0. Can run before or
   instead of Route A.

## What neither route does

No unregistered read of the test set, at any point, for any reason. No result
from either route is used to select, tune, or re-rank anything against the
test set. If both routes are declined, the closure stands as is and the
paper's single-seed limitation stays stated in the record.
