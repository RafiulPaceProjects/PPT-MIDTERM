# Registration E1: tune re-judge of the MMFakeBench winner, 2026-11-29

Registered 2026-11-29 under the owner's order of 18:44 ET the same
day ("start experimenting and researching with the gpu and all the
resources you have, use effectively, and find solutions"). Source:
`swarm/consult/RESEARCH_COMPLETION_ROUTE_2026-11-29.md` section 3,
session 1, order 2. Session plan: about 5 minutes of GPU judging,
run second in session 1, after E-F and before D0.

## Question

The winner recipe's registered selection read is a tune macro-F1 of
0.7389, and it is receipt-only: no per-item tune predictions exist on
this VM, so the number cannot be recomputed. A paired pass over the
105 tune-partition items inside the stored validation files reads the
same checkpoint at 0.6261 on those items (MMFB resimulation,
2026-11-29). Which value does the winner checkpoint itself produce
on the registered tune items when judged directly, with per-item
predictions written this time?

## Items

The 105 tune items of the MMFakeBench winner selection, the same
items the registered 0.7389 was read on. Tune items only. The
MMFakeBench test split is closed (scored exactly once) and is not
touched by this run in any form; tune sits outside the test closure.

## Protocol

1. Judge the frozen winner checkpoint on the 105 tune items with the
   registered judging setup of the original selection read.
2. Write every per-item prediction to a durable file in the run's
   output folder, with the checkpoint identity and judging settings
   recorded beside it. No read from this run is reported from a
   summary alone.
3. Score macro-F1 and accuracy from the written per-item file, and
   only from it.

## Pass and kill conditions

- The run passes as an experiment if the per-item file exists,
  covers all 105 items, and the scored macro-F1 is computed from it.
  The experiment's purpose is the file, not a favourable value.
- If the scored macro-F1 lands within 0.01 of 0.7389, the registered
  selection read is confirmed and the receipt-only flag on it is
  retired.
- If it lands materially below 0.7389 (a gap of the size the paired
  pass suggested, about 0.11), the selection claim of paper one is
  restated at the re-judged value in every place it is cited, with
  this run named as the source, and the original 0.7389 stands in
  the record as a receipt that did not survive re-judging.
- Either outcome is reported. No re-judge under changed settings is
  substituted for the first result; a settings dispute is a new
  registration, not a rerun.

## Reading rule

The re-judged value, computed from the written per-item file,
governs every later citation of the winner's tune read. The 0.7389
receipt is never cited again without this run's result beside it.
