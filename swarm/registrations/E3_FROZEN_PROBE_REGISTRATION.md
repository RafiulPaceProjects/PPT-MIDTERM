# Registration E3: frozen-feature probe at matched items, 2026-11-29

Registered 2026-11-29 under the owner's order of 18:44 ET the same
day ("start experimenting and researching with the gpu and all the
resources you have, use effectively, and find solutions"). Source:
`swarm/consult/RESEARCH_COMPLETION_ROUTE_2026-11-29.md` section 3,
session 1, order 4, with its reading rule. This registration is
filed before any featurizing for E3 begins. Session plan: about 40
minutes to featurize, minutes to fit; run fourth in session 1,
after E-F, E1, and D0, and before the ranking arms E4.

## Question

On identical frozen features, does a pairwise logistic head outrank
a plain logistic head? The answer decides, at the linear level and
at a fraction of the cost of the fine-tune arms, whether the ranking
failure on NewsCLIPpings is a property of the objective (the
per-item loss never trains cross-item ordering) or of the frozen
representation (the ordering is not in the features to be read).

Prior: the October frozen-feature probe reached NewsCLIPpings test
AUC 0.598 at 71,072 training items with a plain logistic head.
Grade of that prior, verified 2026-11-29
(`swarm/consult_verification_2026-11-29/VERIFICATION.md`): a
verified recorded value from a pre-declared protocol with a stored
machine-readable summary; no per-item file survives, so it is a
prior, not a recomputation.

## Items

The matched item sets, featurized once with the frozen base model
and shared by both heads:

- the 2,001 ranking-fix items (the same items arms R1 and C1 train
  on, membership as frozen in the ranking registration);
- the frozen 300 probe items;
- the 7,024 NewsCLIPpings validation rows.

Validation and probe reads only. The MMFakeBench test split is
closed and is not touched; no test split of any dataset is read.

## Protocol

1. Featurize the three item sets once with the frozen base model;
   the feature files are written durably and named with the base
   checkpoint's identity.
2. Fit two heads on identical features and identical item sets:
   (i) a logistic head (the classification objective at the linear
   level); (ii) a pairwise logistic head (the ranking objective at
   the linear level, the same pairwise form the ranking
   registration specifies for R1).
3. Read both heads on the validation rows and on the 300 probe:
   macro one-vs-rest AUC of the choice scores, with paired
   resampling intervals for each head and for the difference
   between heads, computed from written per-item score files.
4. Per-item score files for both heads are written before any
   verdict is stated. No read is reported from a summary alone.

## Pass and kill conditions

- Pass, for the objective explanation: the pairwise head's AUC
  exceeds the logistic head's AUC with the paired interval for the
  difference excluding 0, on the validation read.
- Kill, for the objective explanation at the linear level: the two
  heads' intervals overlap and both sit near the October prior's
  level (about 0.60), which is the representation-cap outcome named
  in the reading rule.
- A result in which both heads sit at chance (intervals covering
  0.5) on features from these item sets is reported as it stands;
  it would say the matched items carry less signal than the
  October full-train probe found, and that gap is itself reported,
  not repaired by changing the item sets after the fact.

## Reading rule (from the completion route, fixed before the run)

If E3's pairwise head beats its logistic head with the interval
excluding 0, the objective matters even on frozen features and R1
has a prior. If both heads sit near 0.60 with intervals overlapping,
the frozen representation caps ranking near 0.60, the 0.70 line is
not expected from R1, and the vision-tower registration is written
immediately rather than after a kill.

## Correction, 2026-11-29 (reading rule superseded)

The reading rule in the body above is superseded in one respect: the
"representation-cap" outcome is withdrawn. Overlapping individual
intervals and two heads sitting near 0.60 do NOT establish a cap on
what the frozen representation can support, and no ceiling claim may
be made from E3. The governing rule is the revised rule merged into
`swarm/consult/RESEARCH_COMPLETION_ROUTE_2026-11-29.md` (merge
commit 2023798): compare the heads using the paired AUC-difference
interval; if it is entirely above zero, the pairwise objective
improves ranking on these frozen features; if it covers zero, the
comparison is inconclusive. Both heads' achieved AUCs are reported
without a ceiling claim and without an upper bound for R1, which
fine-tunes the encoder. E4 and the vision-tower trigger stand as
registered. The original text above is not edited; this correction
carries the change. Catch credited to the external review of
2026-11-29, which named the contradiction between this file and the
route.
