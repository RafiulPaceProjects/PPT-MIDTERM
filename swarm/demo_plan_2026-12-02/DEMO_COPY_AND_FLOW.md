# Demo copy, UX script and user flow
# 2026-12-02. Plan only. Built on UX_FIRST_PRINCIPLES.md (P1 to P11) and
# DEMO_DESIGN_PLAN.md (screens S0 to S5).
# Every number below is from the record. Placeholders in [brackets] are
# values the build fills from the stored files; never type them by hand.
# No em dashes. Paired resampling is the interval method; the word
# "bootstrap" is not used.

---

## 1. The voice

**Who is speaking.** A researcher who knows the data cold and has nothing to
hide. Not a salesperson, not a lecturer. The tone of someone showing a
colleague a result they are proud of and have already tried to break.

**The one trick.** The good news is stated at full size, in the same breath
as its limit. A strength with its interval and scope is more credible than
a strength alone, and a limit with its rebuttal is more credible than a bare
apology (O'Keefe's refutational two-sided messages; graded B in the evidence
file). So no line praises without a number, and no line confesses without a
reason it does not sink the work.

### Eight rules

1. **Say what happened, in the order it happened.** "Its two questions
   disagreed, so it said uncertain." Cause, then outcome.
2. **A number travels with its label, its base and its scope.** Never "0.6020".
   Always "macro-F1 0.6020 on 9,999 benchmark items".
3. **Credit the strength with its interval, in the same sentence as its limit.**
4. **Verbs we use:** counted, held back, decided, recorded, scored, checked.
   **Verbs we never use:** proves, detects, catches, understands, knows,
   thinks, doubts, reveals the truth.
5. **The model is "it" or "LAYA". It never thinks, doubts or knows.**
   "The two questions disagreed", not "it was unsure".
6. **"We" owns the audit; "it" owns the model.** "We counted our own best
   result and it went flat." The research is the hero, not the model.
7. **Short sentences. One idea each. Plain words.** The visitor is standing
   up with a coffee. No exclamation marks, no emoji, no hype adjectives.
8. **Same legibility for every outcome.** The sentence for an uncertain
   answer is built exactly like the sentence for a decided one.

### The lexicon: every word chosen on purpose

| We say | We do not say | Why |
|---|---|---|
| decided | answered, classified | "Decided" means it committed to a label; it is the paper's own term, so the demo and the paper match. Defined once on the landing screen. |
| held back | abstained, rejected, refused, deferred | Plain, active, and it implies a cost: something was kept back. "Abstained" is jargon; "rejected" sounds like an error. |
| uncertain | unsure, doesn't know, confused | It is a *recorded outcome* of a rule (the two questions disagreed), not a feeling. Always in quotes the first time. |
| the two questions disagreed | the model doubted itself | Describes the mechanism, avoids giving the model a mind. |
| right / wrong (of a label) | correct / incorrect, true / false | Short. "True / false" is reserved for the claims themselves, which this tool never rules on. |
| benchmark label | the truth, the answer, real / fake | The tool predicts what a benchmark's annotators decided. It never says whether an image is genuine. |
| error on what it decided | accuracy, risk (on first use) | Plain words first; "delivered risk" appears only in the Check-our-work drawer, with the plain version beside it. |
| axis | dimension, factor | The paper's word; defined in one line: "a question a number must answer before you trust it". |
| scored once, now closed | never touched, held out | Exact, and shows the discipline without bragging. |
| recorded run | demo, simulation | It was run and stored; the page says so. A live run is called "live run". |
| counted | proved, shown | We counted. A count can be re-checked; a proof cannot be. |
| we make no claim to lead | we are competitive with | States the limit and rebuts it in one clause. |

### Words that need extra care

- **"only"** in the claim ("only as strong") is the finding. It is kept, and
  never used elsewhere as a softener.
- **"honest"** is never used about ourselves. We show the counting; the
  visitor decides. Self-praise of honesty undoes it.
- **"best"** and **"state of the art"** never appear.

---

## 2. The script, screen by screen

Format: **Line** (what the visitor reads), then *why these words*. Rule tags
(P1, P2 ...) point to UX_FIRST_PRINCIPLES.md.

### S0. Landing (static, readable in about 10 seconds)

**Title tag of the page:** "Counting what a model holds back"
*Why:* it names the demo's one act, in plain verbs, before any jargon.

**H1:** "A misinformation score is only as strong as the axis it does not report."
*Why:* the paper's claim, unchanged, so poster, paper and demo are one sentence.
The word "only" carries the argument; "axis" is explained one line below, not
here, so the headline stays a statement and does not become a puzzle.

**Sub-line:** "Three detectors. Each failed somewhere different. Here is how we counted."
*Why:* three short sentences, no adjective. "Failed" is said once, early, by us
about ourselves: this sets the register for the whole page. "How we counted"
promises method, not a verdict (P6, rule 4).

**The resolved example** (one real validation item, image and caption, rule shown):
Label above it: "One item from the benchmark. [Selection rule]."
Text under it: "LAYA asked itself two questions. They disagreed. So its recorded answer is 'uncertain'. We counted that."
*Why:* "Selection rule" is on the page because a hand-picked example with no
stated reason is exactly what a skeptical reviewer distrusts. "Asked itself" is
the one place we allow a light figure of speech; it is immediately made
literal by "two questions". "We counted that" is the thesis of the
paper in four words.

**The three numbers (always together, never apart):**
- "63.7% decided" with "6,373 of 9,999 items"
- "2,059 right answers held back"
- "0.361 error on what it decided" with "[0.350, 0.373]"
Caption: "9,999 benchmark items. A recorded run. Scored once, now closed."
*Why:* counts before percentages (frequency formats, P6). The three numbers
sit together because the paper's standard is *printing them together*; the
layout itself performs the claim. The caption gives base, kind and status in
one line so no number is orphaned.

**Scope line (small but never hidden):** "This is a research demo. It predicts a benchmark's label for an image and caption. It does not check facts."
*Why:* the biggest trust risk is a visitor reading this as a fact-checker
(P10). It is stated before the first button, in the present tense, with no
hedge.

**Buttons:** [Watch it decide] [Check our work]
*Why:* the first is the experience, the second is the license. Both verbs are
imperative and physical. "Check our work" invites the skeptic first, which
is the credibility move.

---

### S1a. The guess (commit before reveal, P2)

**Heading:** "Before it answers: what will LAYA do with this one?"
*Why:* a question, in the visitor's own terms, with "this one" pointing to the
item on screen (one idea, P1).

**Two buttons:** [It will decide] [It will say 'uncertain']  and a quiet link: Skip
*Why:* two options only, so the cost is one tap. Both options are written in
the model's outcomes, not in right/wrong, so there is no wrong guess to feel
bad about. Skip is visible and not shamed.

**Under the buttons:** "One tap. The answer comes straight after."
*Why:* promises immediacy, which keeps the benefit (delayed feedback can erase
it) and removes the fear of a quiz.

---

### S1b. Watch it decide (the architecture walk)

**Step labels, shown one at a time, user-paced ([Back] [Next]):**

1. "Image and caption go in." 
2. "The vision tower reads the image. It is frozen: training did not change it."
3. "The language encoder reads the caption. This part was trained."
4. "The decision head asks two questions at once."
5. "Question 1: which label fits? [probability bars]"
6. "Question 2: is this on the fake side? [P(fake) with the 0.5 line]"
7. "Arbitration: if the two disagree, the item is recorded as 'uncertain'."
8. The filled-in rule: "Question 1 says [label]. Question 2 says [P(fake) = x], [above / below] the 0.5 line. They [agree / disagree]. Recorded: [label / 'uncertain']."

*Why:* each step is one sentence about one thing (P1, P3). "Frozen: training did
not change it" turns a technical word into a fact the visitor can hold, and
quietly shows the paper's honesty about what was and wasn't trained. Step 8
is the line the whole demo is built for; it is written as a short
calculation so the outcome reads as a rule, not a mood (lexicon: "the two
questions disagreed").

**Motion note (not copy):** the only animation is step 7's morph between "two
lanes agree" and "two lanes split". Same objects stay on screen.

**Reduced-motion banner:** "Motion is off. Each step is a still image. Use Next."
*Why:* names the state and the control, no apology.

---

### S1c. Your guess against the record

**If the guess matched:** "You guessed [decide / uncertain]. LAYA [decided / said 'uncertain']."
**If not:** "You guessed [x]. LAYA [y]. [One-line reason from the rule]."
*Why:* parallel construction, no exclamation, no "Correct!" or "Wrong!". The
visitor learns by seeing the rule, not by being graded (P5 equal legibility,
rule 8).

---

### S2. All 9,999 items, counted

**Heading:** "Every item in the test, counted."
*Why:* "every" is literal and verifiable; "counted" is the verb of the paper.

**Lead (the good news, with its context):** 
"Training moved LAYA's macro-F1 on this benchmark from 0.2037 to 0.6020 (a gain of 0.3983, interval 0.3853 to 0.4108). The test set was scored once."
Next line, same weight: "A published agent system, MMD-Agent, scores 0.615. We make no claim to lead. Our claim is about how a number like this is reported."
*Why:* this is the strongest honest result in the study and it gets its full
size and its interval. The MMD-Agent line is in the same view, so the strength
is never shown alone; "we make no claim to lead" is the refutational clause
(O'Keefe): it names the limit and says why it doesn't sink the work.
Putting the good news first, then the count, is the academic version of
selling: the reader is given something real to hold before being asked to
look at the cost.

**The bins (flat 2D, printed counts):**
- "Decided, right: 4,070"
- "Decided, wrong: 2,303"
- "Held back, its label was right: 2,059"
- "Held back, its label was wrong: 1,567"
*Why:* four plain bins, each a count. "Its label was right" says exactly what
"right" means for a held-back item (the choice label matched the benchmark),
without implying it was "correct to hold back".

**The toggle:** "Count 'uncertain' as:  [wrong]  [by its label]"
Readout: "Accuracy 0.407" / "Accuracy 0.613"
Line under: "The score moves by 0.206. That is how much one number can hide."
*Why:* the visitor causes the finding with one tap. "Can hide", not "hides":
a possibility the visitor has just verified, not an accusation of anyone.

**A decided-and-wrong case beside right ones:** 
"This answer was decided, and wrong. 2,303 like it exist. [item]"
*Why:* the error rate is seen, not only stated (trust finding, P10). Said
flatly, with the count.

**The lock badge:** "Closed test set. Scored once. This is a recorded run: nothing here is re-scored."
*Why:* kills the "can I tune it?" instinct before it forms, and states why
the controls on this screen are read-only.

---

### S3. Three detectors, three ways to fail

**Heading:** "Three detectors, three ways to fail."
**Axis definition (once):** "An axis is a question a number must answer before you trust it: what did it look at, how did it decide, what does the number claim, how far from home was it tested."
*Why:* the word is introduced by its use, not its definition. One sentence, four
questions, the paper's four axes.

**Tile captions (what the visitor reads when a tile is tapped):**

- **Text, Claim form.** "99.5% on its own collection. 56.1% on FakeNewsNet and 51.0% on LIAR, where always guessing the majority class scores 57.5% and 55.9%. Inside its collection its confidence was honest (error 0.005 to 0.018). Outside it was not (0.23 to 0.43)."
  *Why:* the strength first (it really is near-perfect and well calibrated at home), then the limit as a pair of numbers, with the baseline that makes "56.1%" interpretable. A bare 56.1% looks like failure; next to 57.5% it is exact.
- **Image, Transfer kind.** "The best image size inside the benchmark is the worst outside it. At 224 px: 0.886 on held-out generators, 0.427 on an outside source (below chance). At 32 px the outside source reads 0.818."
  *Why:* the finding is a reversal, so both sides sit in one sentence. "Below chance" is stated, not softened.
- **LAYA, Evidence kind.** "Ranking signal: AUC 0.84 on MMFakeBench, 0.47 to 0.54 on NewsCLIPpings and VERITE. The signal exists on one benchmark."
  *Why:* the two numbers never appear apart (red line). "Exists on one benchmark" is the precise form of the limit.

**Faint row label:** "A typical reviewed system" / "Image + caption · direct label · accuracy at home · no outside test"
*Why:* "typical" is a claim about the corpus we reviewed; the count behind it
([N] studies, [k] reporting abstention) fills from the review, or the sentence
is cut.

---

### S4. Try it

**Mode picker:** [Replay a benchmark item] (default) [Use your own image and caption]

**Replay mode line:** "Pick an item with a known label. LAYA runs live. We compare it with the recorded run for the same item."
*Why:* "known label" and "recorded run" tell the visitor this is verification,
not magic. If live and recorded ever differ, the page says so in plain words.

**Your-own mode banner (fixed, above the result):** 
"Predicts a benchmark label. Not a fact-check. Nothing you upload is stored."
*Why:* three short sentences, each closing off one misreading: it is not a
verdict, not a checker, not a data grab.

**Result header on your own input:** "LAYA's recorded outcome: [decided: label / 'uncertain']"
**Scope footer, every time:** "The numbers on the first screen were measured on 9,999 benchmark items. They say nothing about your image."
**If uncertain (framed as expected):** "'Uncertain' is a normal outcome on inputs outside the benchmark. Counting it is the point."
*Why:* the biggest risk is the honesty panel lending credibility to an
untested input (P10). This line makes uncertain the *expected* result, so it
reads as the system working, not failing.

**Gate line (v2):** "On this item the evidence gate would [retrieve / not retrieve] outside evidence. It does not retrieve live."
*Why:* shows the mechanism without claiming evidence helps (evidence did not
improve accuracy in the study).

**Waiting states (real, in order):**
1. "Waking the model host. First use can take up to 30 seconds." [elapsed seconds]
2. "Loading LAYA."
3. "Running both questions."
**After about 30 seconds:** "The model host did not answer. Here is a recorded run, marked as one. [Try again]"
*Why:* three true stages, never a fake bar (P8). The failure message names
what happened, shows a labelled substitute, and offers the one action.

---

### S5. Check our work

**Heading:** "Every number here opens to its source."
**Drawer fields:** What this number is · Items · Split · Source file · Row count · Hash · Script
**A correction, shown on purpose:**
"Validation AUC 0.9302 (from the stored files; the recorded value is 0.9303). That read includes the 490 training items, so we retired it as a held-out result. The clean read is 0.8387 [0.8044, 0.8731] on 300 untouched items."
*Why:* the retired number appears here, and only here, labelled as retired, so
the drawer is demonstrably real (a provenance panel that never shows a flaw
is theatre; P10). The clean value is in the same sentence.

**Limits box (each limit with its reason it does not sink the claim):**
- "MMD-Agent scores 0.615, above LAYA's 0.6020. We make no performance claim; our claim is about reporting."
- "The test set was scored once and is closed, so we cannot re-tune on it. That is the discipline, not a gap."
- "The ranking signal is on one benchmark. The fix is registered and not yet run, so we do not report it."
- "Single training seed. Variance is a registered next step on validation only."
- "The review's second human check is not yet done. Our statements about the field are one reader's extraction."
*Why:* each is a limit, then a reason or a plan, in plain words. "Not yet run, so we do not report it" is the sentence that stops overclaiming at the root.

---

### S6. The end (the peak, P7)

**Visual:** the 2,059 held-back right answers light up one by one, flat, on the bin.
**Heading:** "2,059 right answers, held back on purpose."
**Line under:** "That is the cost of saying 'uncertain'. It is also what a single score would never show you."
**One sentence to take away:** "A misinformation score is only as strong as the axis it does not report."
*Why:* "On purpose" is the single moment of warmth: the cost is a design
choice, so it is a feature of the method, not an embarrassment. It is true
(arbitration is by rule) and it turns the visitor's attention to the
paper's contribution. The closing sentence repeats the claim, so the claim
is the last thing read (peak and end, P7).

**Optional recall (testing effect):**
"Which axis did the text detector fail on?"  [Evidence kind] [Decision form] [Claim form] [Transfer kind]
**Feedback:** "Claim form. Its accuracy was real at home. Its confidence did not travel."
*Why:* retrieval strengthens memory (graded A). The feedback is a two-sentence
restatement, not a score.

**Closing links:** [Read the paper] [Code and records] [Start again]

---

## 3. The user flow

### Main path (about 90 seconds)

```
QR scan
  │
  ▼
S0 Landing ──────────── [Check our work] ──> S5 Check our work (branch)
  │  [Watch it decide]
  ▼
S1a The guess (tap, or Skip)
  │
  ▼
S1b The architecture walk (Back / Next, user-paced, 8 steps)
  │
  ▼
S1c Your guess against the record
  │
  ▼
S2 All 9,999 items, counted
  │   good news + MMD-Agent line, bins, the toggle, a wrong decided case
  ▼
S6 The end: 2,059 held back, the sentence, optional recall
```

### Branches (opened by the visitor, never required)

```
Any screen ──> S3 Three detectors, three ways to fail (tile taps open proofs)
Any screen ──> S4 Try it ──> replay mode (default) | your own image
Any screen ──> S5 Check our work (number drawers, errata, limits)
S6 ──> Start again | Read the paper | Code and records
```

### Decision points and what the visitor sees

| Moment | Visitor does | System does |
|---|---|---|
| Landing | Reads, taps one of two buttons | Static HTML, nothing moves |
| Guess | Taps, or Skips | Counts the tap (aggregate only); shows the walk either way |
| Walk | Taps Next | One step per tap, no auto-play past 5 s |
| Toggle | Switches wrong / by its label | Updates the single number and the line under it |
| Item tap | Taps a bin item | Opens item ID, both recorded answers, source file |
| Live run | Taps Run | Pings host, then shows three real stages |
| End | Optional recall tap | Checks in the browser, restates the finding, counts a tally only |

### States and their copy

| State | Visitor sees |
|---|---|
| First paint | Static page, claim and numbers, no motion |
| Host asleep | "Waking the model host. First use can take up to 30 seconds." plus a recorded result, labelled |
| Host fails or 30 s passes | "The model host did not answer. Here is a recorded run, marked as one. Try again." |
| Reduced motion | "Motion is off. Each step is a still image. Use Next." |
| No WebGL or old browser | A flat diagram of the architecture with the same eight steps as text |
| Live and recorded differ | "This live run differs from the recorded run for the same item. Both are shown." |
| Own image, uncertain | "'Uncertain' is a normal outcome on inputs outside the benchmark. Counting it is the point." |
| Own image, decided | Same layout, same legibility, same scope footer |
| Offline | The landing and S5 still read from the stored page; live actions say they need a connection |

### Screen reader and alt text (copy that is easy to forget)

- Bins: "Four groups of the 9,999 test items. Decided and right: 4,070. Decided and wrong: 2,303. Held back, label right: 2,059. Held back, label wrong: 1,567."
- Architecture figure: the eight steps as an ordered list, in the same words.
- Orange failure tiles: "Where this detector's claim broke: [axis]."
- Every motion has a text equivalent in the same sentence.

---

## 4. Why these choices make the good sides land

- **The gain is stated at full size.** +0.3983 on a test scored once, with its
  interval, is the strongest honest result. It appears in S2 before the cost,
  never buried.
- **The method is the star.** The page spends most of its words on counting,
  not on LAYA's score. That matches the paper: the contribution is the
  standard, and the demo lets the visitor *do* the counting.
- **Self-correction is shown as a strength.** The retired number, the flat
  +0.2467 and the closed test set read as discipline because they are shown
  with their reasons, in the same plain voice as the wins.
- **Three independent detectors converge.** S3 puts three different failures
  side by side, so the pattern (home numbers do not predict away numbers)
  is visible without a sentence of argument.

## 5. What this copy will not do

- Claim LAYA leads, or show 0.6020 without 0.615 in view.
- Show 0.84 without 0.47 to 0.54 beside it.
- Say evidence improves accuracy, or that the recipe transfers.
- Use the words proves, detects, understands, catches, or "the truth".
- Praise its own honesty.
- Show 0.7389, 0.4725, 0.7571, or 0.9302 as a result (0.9302 appears once, in
  the Check-our-work drawer, labelled retired).

## 6. Open items for the owner

1. **The guess item (S1a/S1b/S0):** pick it by a stated rule from the clean
   confirmation or validation rows (not the 490 training items, not the test
   set), then write the rule in the "[Selection rule]" slot. Do not choose by
   looks.
2. **Harika and Ananya review their own tile captions (S3).** Their numbers,
   their wording.
3. **[N] and [k]** in the "typical reviewed system" row: fill from the review
   or delete the sentence.
4. **Whether "2,059 right answers, held back on purpose" is acceptable
   wording to your advisor.** "On purpose" is true (a rule decides) and is
   the one warm phrase; if it reads as spin to you, replace it with "held
   back by rule".
5. **Pilot the copy with five people before the session.** Ask each to say
   the claim back; if they cannot, the landing screen is the problem, not
   the visitor.
