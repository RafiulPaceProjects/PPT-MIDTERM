# First principles for the demo's UX, from the psychology
# 2026-12-02. Plan only. Supersedes the "Motion and look" section of
# DEMO_DESIGN_PLAN.md where they conflict (see section 6).
# Method: five researcher agents (smaller model), one per mechanism: attention
# and perception, learning and memory, trust and uncertainty, latency and
# flow, behaviour at posters. The orchestrator cross-checked them.
# EVIDENCE WARNING: every agent worked from search snippets and abstracts.
# None opened a full paper. Nothing here is a verified quotation. Grades:
#   A = a meta-analysis or a replicated, well-known effect, seen at abstract level
#   B = one study or a secondary summary
#   C = my inference from the research, not a tested finding
# Numbers from the agents are not for the poster until checked at the source.

---

## 0. The mad-scientist frame

The demo is an experiment, and the visitor is the subject. So it needs a
hypothesis, a manipulation, and a measurement, like any experiment.

**Hypothesis.** A visitor who commits to a guess, then watches a model
withhold its own answer, and sees the cost counted, will afterwards
(1) be able to restate "a score is only as strong as the axis it does not
report", (2) trust the *research* because it admits its limits, and (3) not
over-trust the *model* on inputs it was never tested on.

**Manipulation.** One 90-second protocol (section 5).

**Measurement.** Built into the demo, not bolted on (section 7).

The three outcomes can pull against each other. Admitting limits can raise
trust (outcome 2) while a polished interface can raise over-trust (outcome
3). The principles below are the rules that keep them from fighting.

## 1. Evidence base, honestly graded

| Mechanism | What the research says | Grade |
|---|---|---|
| Pop-out and tracking | A single unique feature is found in flat time; people track about 4 moving objects. The "under 250 ms" figure had no source. | A / figure unverified |
| Inattentional blindness | About half of observers missed a gorilla while counting passes (Simons and Chabris 1999) | A |
| Animation | Tversky et al. 2002: weak evidence animation beats static graphics; Heer and Robertson 2007: animated transitions between two chart states helped | B |
| Fluency | Easier-to-process statements are judged more likely true (Reber and Schwarz; Reber and Unkelbach 2010); moderators and reversals exist | B |
| 3D for quantities | Cleveland and McGill: position on a common scale is read most accurately; a 2023 paper reports distortion in projected 3D pies | B |
| Pretesting | Failed guesses before the answer improve later learning of that answer (Kornell, Hays, Bjork 2009; Richland et al. 2009); delayed feedback can erase it | A for the effect, B for the caveat |
| Testing effect | Retrieval beats re-study (Roediger and Karpicke 2006; Rowland 2014 g=0.50) | A |
| Peak-end | Retrospective rating tracks the peak and the end, not the duration (Fredrickson and Kahneman 1993) | A |
| Mayer principles | Cut extras, signal the key item, keep words next to pictures, segment (median effects 0.67 to 0.86; overall g=0.37) | A (sizes vary) |
| Working memory | About 3 to 5 chunks (Cowan 2001) | A |
| Cognitive forcing | Asking people to commit before seeing AI advice cut over-reliance more than explanations did, but not to zero (Buçinca et al. 2021, n=199) | B |
| Confidence displays | Calibrated trust, but not necessarily better decisions (Zhang et al. 2020); explanations raised acceptance whether the AI was right or wrong (Bansal et al. 2021) | B |
| Two-sided messages | Admit a limit and rebut it: more credible; a bare admission: not (O'Keefe 1999 meta-analysis, as summarised) | B |
| Frequency formats | Natural frequencies improved Bayesian reasoning from 16% to 46% (Gigerenzer and Hoffrage 1995) | A for the effect |
| Provenance | Citations raised chatbot trust even when random, and trust fell when users checked them (Ding et al.) | B |
| Response time | 0.1 s feels direct, 1 s keeps flow, 10 s is the attention limit (Miller 1968; NN/g). The "400 ms Doherty threshold" was relayed secondhand | A for the three limits |
| Exhibit behaviour | Holding time is measured, not assumed (Serrell's sweep rate; Bitgood's attention-value model) | B |
| QR behaviour, shared-screen viewing | **No credible study found.** | none |

## 2. The principles

Each: the rule, the evidence behind it, what it does to this demo.

**P1. One idea per screen, one highlight channel.**
Evidence: pop-out (A), tracking limit and working memory (A), Mayer coherence (A).
Demo: at most 3 to 4 chunks on a screen (claim, one number, one axis label).
Vermillion is the only highlight and means "where it broke". At most 4
things move at once.

**P2. Commit before the reveal.**
Evidence: pretesting (A), cognitive forcing (B), testing effect (A).
Demo: before LAYA's answer shows, the visitor taps a guess (decided or
uncertain, and which label). One tap, a skip button, 5 seconds. The reveal
comes immediately, because delayed feedback can erase the benefit.
Limits stated: the gain is for that item; it may not transfer to the
general principle, and a 1 to 5 minute visit can't test retention.

**P3. Animate a comparison, never decoration.**
Evidence: animation helps only for transitions between two states with stable
identity (B); inattentional blindness means silent changes get missed (A).
Demo: the "split into uncertain" is a morph from "two answers agree" to
"two answers disagree", with the same objects staying visible. No looping
motion, no ambient particles, no animated number without its label. A
changed state stays on screen with a text label; it never changes silently.

**P4. Quantities live in 2D on a common axis.**
Evidence: Cleveland and McGill (B), 3D distortion reports (B).
Demo: the 9,999-item picture is a flat stacked bar with counts, or particles
that settle into 2D bins with printed counts. 3D is used only for spatial
structure (the architecture walk), never to encode a quantity. No pie
angles.

**P5. Ease must not stand in for truth.**
Evidence: fluency raises judged truth (B); the effect has reversals.
Demo: 'uncertain' answers and decided answers get the same type size, the
same contrast, and the same polish. No glow or flourish on LAYA's confident
verdicts. This is also a way to keep the 10x feel honest: the polish goes
into the *process*, not the verdict.

**P6. Counts from a base, with the limit named and rebutted.**
Evidence: frequency formats (A), refutational two-sided messages (B).
Demo: show "2,059 of 9,999" before "20.6%". Each limit is paired with why
it does not sink the claim: "MMD-Agent scores 0.615, above our 0.6020. We
make no performance claim; our claim is about reporting." Never a bare
"might be wrong". (Whether "2,059 of 9,999" in particular reads better than
a percentage is untested; test it.)

**P7. Peak and end on the honest moment.**
Evidence: peak-end (A).
Demo: the last screen is the held-back count: the 2,059 correct answers
LAYA kept back, lit one by one. It is both the emotional peak and the
paper's finding, so the memory that survives is the true one. Rule: the
peak must be a real result, never a staged surprise. (Surprise alone as a
memory booster was not supported by what was found.)

**P8. Acknowledge in 100 ms, explain by 1 s, give an exit by 10 s.**
Evidence: response-time limits (A); the labor illusion says visible real
effort raises valuation (B).
Demo: every tap responds within about 100 ms. Any wait over 1 s shows a
real stage ("Waking the model host", "Loading", "Running"). Past about 10
s the page offers the recorded result, labelled as a recording, and a retry.
Ping the Space on page load so the wait starts before the tap. Targets at
least 44 px, every action reversible. A progress bar must never stall or
fake progress.

**P9. The screen carries the evidence; the presenter carries the story.**
Evidence: redundancy and expertise-reversal (B).
Demo: for the held-up-phone case, no scrolling, one visual anchor to point
at, the one-sentence answer in the largest type, no fine print. Do not put
on screen the words the presenter will say.

**P10. Provenance is persuasive, so make it true, and say what the honesty
panel does not cover.**
Evidence: citations raise trust even when random (B); trust falls when
checked (B); users overtrust interpretability visuals (B).
Demo: show a provenance drawer only where it is real and checkable (file,
rows, hash), plus one visible case where it exposes a flaw (the retired
0.9302). Show at least one wrong decided case beside correct ones, so the
error rate is seen. The biggest risk: a visitor reads the 63.7% / 0.361
panel as a guarantee on their own upload. On uploads, the panel reads
"measured on a closed benchmark, not on your image", and 'uncertain' is
presented as the expected outcome.

**P11. Measure holding time; do not assume it.**
Evidence: exhibit research measures dwell and sweep rate (B). QR post-scan
behaviour has no good study, so we have no prior.
Demo: the page logs aggregate step reach (section 7). The QR is a bridge,
not the message: the poster and the landing screen each make sense alone.

## 3. Where the principles collide, and the call

| Collision | Call |
|---|---|
| P2 (commit first) costs time; visitors have under a minute | One guess, optional, 5 seconds; the default path works without it |
| P7 (peak at the end) vs P5 (no persuasion by polish) | The peak is the honest number itself, shown plainly; no extra effects |
| P10: provenance raises trust whether or not it is checked | Show the real flaw (retired number) so the drawer is demonstrably honest; scope label on every live answer |
| P3 (animate only comparisons) vs the owner's wish for smooth 3D | Smooth 3D lives in one place, the architecture walk, where it shows spatial structure and a two-state comparison (agree vs split) |
| P4 (2D for counts) vs the 9,999-particle idea | Particles settle into flat bins with printed counts; no depth encoding |

## 4. What the principles forbid (additions to the plan's red lines)

- A looping "attract" animation on the landing screen.
- Any glow, pulse or flourish on a confident verdict.
- A 3D bar, pie, or tilted chart of any count.
- A silent change to a verdict or count while the visitor is reading.
- A progress bar that stalls or fakes progress.
- A provenance link that does not open to a real file, row count and hash.
- A claim that the demo shows "the model understands" anything.

## 5. The 90-second protocol

| Seconds | Screen | What the visitor does | Mechanism |
|---|---|---|---|
| 0 to 10 | Landing: the claim, one resolved example, the three numbers | Reads, nothing else | P1, P6, one idea |
| 10 to 20 | One item (image, caption) appears; "What will LAYA say?" | Taps a guess (or skips) | P2, commit |
| 20 to 40 | The item travels through LAYA; the two lanes split or agree | Watches | P3, one comparison |
| 40 to 55 | The verdict and the visitor's guess side by side; the rule filled in | Sees if they matched | P2 feedback, P5 equal legibility |
| 55 to 80 | The 9,999 items settle into four bins with counts | Taps the bins, sees recorded items | P4, P6, P10 |
| 80 to 90 | The 2,059 held-back correct answers light up; one sentence | Repeats the claim, optionally taps "which axis did text fail on?" | P7 peak and end, testing effect |

Everything beyond 90 seconds (the grid, other detectors, uploads, the
checks drawer) is a branch the visitor opens, never a requirement.

## 6. What changes in DEMO_DESIGN_PLAN.md

- S1: the lanes split as a labelled two-state morph; add the guess step before it.
- S2: particles settle into flat 2D bins with printed counts; no depth.
- S0: remove any motion on first paint; the landing is static.
- All screens: one accent, 3 to 4 chunks, same legibility for 'uncertain'.
- Add a wrong decided case beside correct ones in S2.
- S4 (live): the scope label on every answer; 'uncertain' framed as expected.
- Cold start: ping on load, three real stage labels, recording after about 30 s.
- Motion timing: UI transitions 200 to 500 ms; the architecture walk is
  user-paced (step buttons), never auto-playing past 5 seconds without pause.

## 7. The measurement design (the demo as an instrument)

Aim: learn whether the manipulation works, without collecting people's data.

| Measure | How, with no identity | Answers |
|---|---|---|
| Step reach | Count taps on each step (aggregate counters, no IDs) | Do visitors get past the first screen? (P11) |
| Guess accuracy | Count guess vs LAYA's recorded verdict | Do people predict the model? |
| Skip rate on the guess | Count skips | Is P2 too costly? |
| Claim recall | One optional question at the end ("Which axis did the text detector fail on?"), answer checked in the browser, tally only | Did the claim stick? (testing effect) |
| Time to first tap | Aggregate histogram | Is the landing clear? (P1, P8) |

Not collected: uploads, images, text, IP, any identifier. Say so on the page.
Two checks for the owner: (1) collecting even anonymous counts from people may
need your university's research-ethics office to confirm whether it counts
as human-subjects work; I have not assumed either way. (2) A 5-person pilot
(teammates and friends, watched in person) before the session will teach more
than any counter.

Success thresholds are not set here. Set them from the pilot, not from
published numbers; the research gave no baseline for this setting.

## 8. Unverified, do not print

- "Pop-out under 250 ms": no source found.
- "400 ms Doherty threshold": relayed secondhand only.
- Press quote that insight "almost doubles memory": unverified.
- "2,059 of 9,999" reading better than a percentage: untested.
- Any claim about QR scan behaviour or shared-screen viewing: no study found.
- Exact effect sizes quoted above: abstract or snippet level; check the
  original before citing in the paper.
- Corrections the agents made to their own citations, kept: no 2011
  Kornell/Bjork/Ferrara/Zellers paper; the colonoscopy peak-end study is
  1996; Kaur et al. is CHI 2020.
