# M8 evidence note, 2026-11-29

Revision resolution plan, M8 preparation. This note grades the
M7 constructed-control results against the protocol's frozen
criteria and states what each closure path permits the paper
to claim. It does not choose the path; the choice is the
owner's, taken with this evidence in hand. Sources: the
protocol and results at
`swarm/reviewer_response_2026-11-29/constructed_controls/`
(PROTOCOL.md, RESULTS.md, constructed_controls_out.json),
registered before any control was computed, with its
frozen-criteria section appended before the control script ran
or any output was examined.

## The frozen criteria, in brief

P1 (hard): the oracle control's leg 2 is silent (lost-correct
0, no firing) in both stages under both threshold conventions,
and the standing control C0 reads zone A with lost 0. Any
failure is instrument or harness error.
P2 (measurement): random abstention at the oracle-matched
count, 1,000 draws; leg 2 is expected to fire at the rate the
arm's forced accuracy implies.
P3 (measurement): the collapse ladder's leg 1 zone as a
function of the forced-flip fraction is the operating
characteristic; no rung passes or fails.
C4 discrimination test (frozen in the appended section): the
instrument passes M7 only if lost-correct orders oracle (0)
below the legitimate margin policy below the random mean, in
both stages under the specified convention. A partial ordering
is a partial pass with the failing stage named, never rounded
up.

## The outcomes against those criteria

P1: PASS, exactly as frozen. The oracle loses 0 correct labels
in Stage A and Stage B under both conventions; C0 reads gap
0.00, zone A, lost 0. The instrument does not fire where the
mechanism is absent.

P2: PASS at the implied rate. Leg 2 fires in 100 percent of
1,000 draws in both stages; mean lost-correct 75.0 in Stage A
against 74.7 implied, 74.7 against 74.9 implied in Stage B;
95 percent ranges [67, 84] and [66, 84]. The response to
uninformative abstention is neither damped nor amplified.

P3: reported as registered. Stage B under the applied
convention sits in zone D at every rung; under the specified
convention it climbs from zone B through C at f = 0.2 to D at
f = 0.4, with leg 2 constant at 58, so leg 1 carries the
ladder's signal there. Stage A moves from zone B toward A.
The base anchors reproduce the recorded reads to the digit,
so the ladder is read by the same instrument that produced
the record.

C4: PARTIAL, failing in Stage B, as the frozen rule requires
it to be reported. Stage A: 0 below 72 below 75.0, the
ordering holds in point values only, because 72 sits inside
random's own range [67, 84]. Stage B: the margin policy loses
79 correct labels, above the random mean of 74.7 and inside
its range [66, 84]; the required ordering does not hold. One
lesser expectation miss is also on the record: the Stage B
oracle under the specified convention grades leg 1 zone A
where a firing was expected, because the comparator itself
decides only half the probe under that convention.

The plain reading the results file itself gives: the
lost-correct counts are faithful in both stages, and what
they expose is the policy, not an instrument error. On these
checkpoints the choice margin carries almost no information
about correctness (Stage A margins run to at most 0.0018), so
a margin-based rejection policy cannot separate itself from
random abstention at matched coverage, and in Stage B it is
point-wise worse.

## Which path the evidence supports

The evidence supports path one at a reduced scope, and it
does not support path one at full scope.

Validated at the controls' scope: the instrument as a
counting device. Its legs detect label destruction faithfully
(oracle silent, random firing at the implied rate, the ladder
tracked rung by rung, base reads reproduced exactly). A paper
may claim, on this evidence, an accounting instrument with a
measured operating characteristic on its own systems: the
three-number accounting, the self-restatement, and the legs'
behaviour on constructed controls whose correct behaviour is
known by construction.

Not validated: the instrument as a certifier of abstention
policies. The discrimination test fails in Stage B and holds
only in point values in Stage A, and the failure is
informative rather than incidental: it measures that the
checkpoints' own margins do not carry the signal a legitimate
policy would need. Any claim that the instrument grades
policies, rather than counts what policies destroy, exceeds
this evidence. Separately, the outward legs remain
unrecoverable on all 8 frozen external systems (no per-item
releases), so no external validation exists at any scope, and
the census stays a negative census of what releases do not
carry, scoped to the systems, sources, and search window
actually checked (plan addendum, requirement 4).

## What each path permits the paper to claim

Path one, as narrowed by this evidence: the methods paper
claims the accounting standard and the instrument's measured
operating characteristic on the study's own systems, including
the discrimination limit as a result in its own right (a
legitimate policy is indistinguishable from random where the
checkpoint's margin is uninformative, and the instrument
measures that too). It does not claim policy certification
and does not claim external-system grades.

Path two: the methods claim narrows to a reporting standard
and a single-system feasibility analysis: the three-number
accounting, the self-restatement table, and the census stated
as a negative census. The control results still appear, as
the standard's motivation and its known limits.

The difference between the paths, on this evidence, is
narrower than it was before the controls ran: both paths
publish the same accounting and the same control table; they
differ in whether the instrument is presented as validated
(within the controls' scope, with the discrimination limit
stated) or as proposed. The evidence assembled here supports
the validated-at-controls-scope wording for the counting
legs, and requires the narrowed wording for anything beyond
them.

## What remains owner-decided

Whether the paper takes path one at the reduced scope above
or path two in full; whether the discrimination limit is
presented as a headline result or as a limitation; and the
K2 declaration (route item F3), which is a separate decision
about the outward audit's lead and is not settled by anything
in this note. None of these is decided here.

## Checker

Checker: this agent run (Muse subagent, LAYA reviewer-response
desk pass, M8 evidence job), 2026-11-29. Type: AI check.
Checked: the control outcomes in RESULTS.md and
constructed_controls_out.json against the protocol's frozen
pass conditions and the appended C4 criteria, cell by cell;
the base anchors against the L0 restatement and the tempered
rescoring values they claim to reproduce. Artifact signed
off: reviewer_m8/M8_EVIDENCE_NOTE.md.
