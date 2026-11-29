# DRAFT registration: a stated target risk for the EvidenceGate gated mode

Slug: stated-target-gated-mode. Drafted 2026-11-29.
Status: DRAFT. This text is not registered and adopts nothing.
It is the first step of avenue c7cd4924 (deep dream 5, survivor
Y3, the stated-target registration for the gated mode), drafted
so the owner can make the registration decision on a finished
text. It takes effect only if the owner registers it, and only
from that moment.

## Why this draft exists

Leg 3 of the final hypothesis reads delivered selective risk
"where it states a target risk". Inward, no LAYA arm states
one: the gated mode's pooled delivered selective risk on the
frozen probe is 0.4798 (Stage B, fitted thresholds THR_B, 83
wrong of 173 decided) and 0.4559 (Stage A, THR_A 0.5 / 0.5, 93
wrong of 204 decided), and both numbers pass or fail against
nothing (finding e7820de0, the firing-conditional read in
swarm_tests/listb/stratified_reads/STRATIFIED_READS.md).
Outward, no system on the frozen named-system list states a
target risk either, so the leg's premise is absent for 8 of 8
(the acquisition census, finding 18ea4861). The only system
whose target this study can state is its own.

## The mode

The EvidenceGate gated mode: the mode in which the gate's
routing decides which items the system answers and which it
leaves uncertain, as stored in the evidencegate_modes field of
the Stage A and Stage B probe arms and rebuilt item by item in
the stratified reads. The target below binds that mode, in
both stages, at the thresholds each stage already carries
(THR_A for Stage A, the fitted THR_B for Stage B, the fitted
values labelled fitted wherever the read is reported).

## The statement, if registered

On the next scoring of the gated mode, the mode's delivered
selective risk (wrong answers as a share of decided items, the
leg 3 accounting) will be at or below 0.40.

## The split it would be read on

- The frozen 300-item NewsCLIPpings probe: validation split,
  seed 20261122, probe_items.jsonl, the same items and IDs as
  every probe read in this study.
- HARD RULE: the MMFakeBench test set is closed. It was scored
  exactly once. Nothing in this registration touches it, and
  the target is never read on it.
- The registration binds the next scored run of the gated mode
  only. It is never retro-read against stored outputs: the
  stored deliveries above are the reasoning's context, not a
  result under this registration.

## Why 0.40, and why it is not a fitted number

The stored pooled deliveries are 0.4798 and 0.4559. A target
read off those numbers (say, 0.45, just under the better one)
would be fitted to a delivery read, the exact sin this
programme exists to catch, and dream 5's text bars it: the
target is a design act, chosen in advance, never fitted. 0.40
is a round design number below both stored deliveries, so the
mode as it stands would fail it, and meeting it requires the
gate to actually improve which items it decides. It is stated
before the run it binds, and the run it binds has not been
scored.

## What would close or kill it

- If the delivered risk on the bound run cannot be read at
  the stated target (for example, the gate deciding nothing,
  so the risk has no denominator), the registration closes as
  a note, per dream 5's kill condition.
- If this text is still unregistered when the gated mode is
  next scored, it binds nothing and closes as a note.
- A delivery at or below 0.40 passes; above 0.40 fails. Both
  outcomes are reported with the decided count beside the
  risk, and with the firing rate, since the gate currently
  fires on all 300 probe items and a risk met by deciding
  almost nothing is a coverage fact, not a delivery win.

## Relation to the hypothesis

None, as a change. Leg 3 already reads "where it states a
target risk"; stating one uses the leg as written. If
registered, the study's own gated mode becomes leg 3's first
testable instance, and the census gains its contrast case:
the one system in the programme that states a target is the
study's own.

Cost: $0. The registration text is the whole first step.
