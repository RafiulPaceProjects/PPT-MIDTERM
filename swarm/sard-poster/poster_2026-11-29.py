# SARD poster build, 2026-11-29 revision. 48 x 36 in landscape.
# Same layout family as poster.tex (navy title band, orange accent,
# three columns of blocks, footer band). Built with matplotlib
# because no TeX toolchain is installed on this VM.
# Content rules: verified numbers only; fitted-arm rows are the
# tempered rescored values; CAL-1 carries the M1 ledger correction;
# Session 1 slots fill only from the session's own reports. E1 and D0
# were filled 2026-11-30 from the session's closing report and are
# labelled pod-reported pending the file pull; E-F, E3, E4 keep the
# print-safe fallback until they run.
import textwrap
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

NAVY = "#173059"
MIDBLUE = "#1F5AA6"
ACCENT = "#D67600"
LIGHTBG = "#EEF2F8"
ALERTBG = "#FDF4E6"
INK = "#12161E"
WHITE = "#FFFFFF"
SLOTBG = "#FFF3D6"

fig = plt.figure(figsize=(48, 36))
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, 48)
ax.set_ylim(0, 36)
ax.axis("off")

BODY = 22.5
SMALL = 19.5
BTITLE = 29


def wrap(text, width_in, size, bold=False):
    cpl = max(10, int(width_in * 72 / (size * (0.56 if bold else 0.53))))
    return textwrap.wrap(text, cpl)


def rect(x, y, w, h, fc, ec="none", lw=0):
    ax.add_patch(Rectangle((x, y), w, h, facecolor=fc, edgecolor=ec, lw=lw, zorder=1))


def text(x, y, s, size=BODY, bold=False, color=INK, ha="left", va="top", zorder=5):
    ax.text(x, y, s, fontsize=size, fontweight="bold" if bold else "normal",
            color=color, ha=ha, va=va, zorder=zorder, family="DejaVu Sans")


def block(x, ytop, w, title, items, alert=False):
    """items: list of tuples (kind, payload). Returns bottom y."""
    title_bg = ACCENT if alert else NAVY
    body_bg = ALERTBG if alert else LIGHTBG
    rect(x, ytop - 0.95, w, 0.95, title_bg)
    text(x + 0.45, ytop - 0.47, title, size=BTITLE, bold=True, color=WHITE, va="center")
    y = ytop - 0.95
    # first pass: measure
    lines = []
    for kind, payload in items:
        if kind == "p":
            for ln in wrap(payload, w - 0.9, BODY):
                lines.append(("t", ln, BODY, False, INK))
            lines.append(("gap", "", 8, False, INK))
        elif kind == "ps":
            for ln in wrap(payload, w - 0.9, SMALL):
                lines.append(("t", ln, SMALL, False, INK))
            lines.append(("gap", "", 8, False, INK))
        elif kind == "h":
            lines.append(("gap", "", 6, False, INK))
            for ln in wrap(payload, w - 0.9, BODY + 2, bold=True):
                lines.append(("t", ln, BODY + 2, True, NAVY))
        elif kind == "b":
            wl = wrap(payload, w - 1.5, BODY)
            for i, ln in enumerate(wl):
                lines.append(("t", ("-  " if i == 0 else "    ") + ln, BODY, False, INK))
            lines.append(("gap", "", 5, False, INK))
        elif kind == "big":
            lines.append(("big", payload, 105, True, MIDBLUE))
        elif kind == "row":
            lines.append(("row", payload, 21.5, False, INK))
        elif kind == "slot":
            lines.append(("slot", payload, SMALL + 1, True, INK))
    total = 0.55
    for kind, _, size, _, _ in lines:
        if kind == "big":
            total += 1.95
        elif kind == "slot":
            total += 0.54
        elif kind == "gap":
            total += size / 72.0
        else:
            total += size * 1.34 / 72.0
    total += 0.35
    rect(x, y - total, w, total, body_bg)
    cy = y - 0.28
    for kind, payload, size, bold, color in lines:
        if kind == "gap":
            cy -= size / 72.0
        elif kind == "big":
            text(x + w / 2, cy - 0.15, payload, size=size, bold=True, color=color, ha="center")
            cy -= 1.95
        elif kind == "row":
            left, right = payload
            text(x + 0.45, cy, left, size=size)
            text(x + w - 0.45, cy, right, size=size, bold=True, ha="right")
            cy -= size * 1.34 / 72.0
        elif kind == "slot":
            rect(x + 0.3, cy - 0.44, w - 0.6, 0.44, SLOTBG, ec=ACCENT, lw=1.6)
            text(x + 0.5, cy - 0.22, payload, size=size, bold=True, va="center")
            cy -= 0.54
        else:
            text(x + 0.45, cy, payload, size=size, bold=bold, color=color)
            cy -= size * 1.34 / 72.0
    return y - total - 0.55


# ---------------- Title band ----------------
rect(0, 31.55, 48, 4.45, NAVY)
text(24, 35.55, "Testing Input Evidence and System One Decisions", size=57, bold=True, color=WHITE, ha="center")
text(24, 34.35, "in Misinformation Classification", size=57, bold=True, color=WHITE, ha="center")
text(24, 33.35, "Pre-registered Fine-Tuning of a Typed-Decision Vision-Language Model across Three Benchmarks",
     size=30, color=WHITE, ha="center")
text(24, 32.55, "Ananya Saravani Ganni    Harika Etikela    Rafiul Haider    Krishna Bathula",
     size=32, bold=True, color=WHITE, ha="center")
text(24, 31.85, "Seidenberg School of Computer Science and Information Systems, Pace University  |  Analytics Capstone, Fall 2026",
     size=24, color=WHITE, ha="center")
rect(0, 31.30, 48, 0.25, ACCENT)

# ---------------- Headline strip (top third) ----------------
text(1.2, 30.6, "0.6020", size=105, bold=True, color=MIDBLUE)
text(1.2, 28.95, "MMFakeBench test macro-F1, from a 0.2037 baseline.", size=25, bold=True)
text(1.2, 28.35, "One closed test read, 9,999 items. The same recipe is null on the other two benchmarks.", size=21)
rect(15.6, 28.05, 31.7, 2.95, LIGHTBG)
text(16.05, 30.55, "The thesis, as the evidence now stands", size=26, bold=True, color=NAVY)
for i, ln in enumerate(wrap("Adaptation gains are dataset-conditional. The recipe works where misinformation "
                            "has a style, and fails where it has only a fact. This poster reports every "
                            "hypothesis tested, with its verdict, including the ones that failed.",
                            30.8, 23.5)):
    text(16.05, 29.85 - i * 0.62, ln, size=23.5)

COLTOP = 27.6
COLBOT = 8.35

# ---------------- Column 1 ----------------
x, w = 0.7, 14.9
y = block(x, COLTOP, w, "The question", [
    ("p", "Can a small model learn to tell real image and caption pairs from faked ones?"),
    ("p", "LAYA-Vision is a 201M-parameter vision-language model. It answers typed questions "
          "about one item in a single pass and returns probabilities. No agents, no live "
          "search, nothing external at test time. About 115M of its 201M parameters are "
          "trainable; the vision tower stays frozen in every run."),
])
y = block(x, y, w, "How each item is judged", [
    ("p", "Each item gets two answers in one pass: the benchmark choice question, and a "
          "binary fake screen given as a probability. Where the two disagree on the fake "
          "side, the verdict is uncertain. Abstention is a counted output of the system, "
          "not a label added later."),
    ("p", "A headline in this study is three numbers, never one: decided fraction, "
          "lost-correct count, and delivered risk, each with its paired resampling interval. "
          "For the headline above: decided 0.6374, lost-correct 2,059, delivered risk 0.3614 "
          "(interval [0.3498, 0.3734]), under the 0.40 figure in the study's unregistered "
          "stated-target draft."),
])
y = block(x, y, w, "The hypothesis ledger", [
    ("row", ("H1  MMFakeBench gain", "MET")),
    ("row", ("H2  NewsCLIPpings beats baseline", "NOT MET")),
    ("row", ("H3  Transfer to VERITE", "NOT MET")),
    ("row", ("H4  Minimum tune recall", "MET")),
    ("row", ("H5  Calibration (CAL-1)", "MET, qualified")),
    ("row", ("H-H  One second pass (the loop)", "NOT SUPPORTED")),
    ("row", ("Sufficiency trigger race", "INCOMPLETE")),
    ("row", ("Final hypothesis, paper two", "UNDER TEST")),
    ("p", "Verdicts follow the rules registered before scoring. The loop verdict: a second "
          "pass lifts the headline (0.1267, gated arm 0.1567) but leaves 224 of 300 items "
          "uncertain against a registered bar of under 137, and drops the including-uncertain "
          "read below its floor. Its companion read supports arbitration as the mechanism: "
          "the lift sits in the disagreement group, and the gated arm protects items already "
          "decided. The race has no verdict: its readout was still running when the session "
          "closed, and its code is under repair (see notes)."),
])
print("COL1 bottom:", y)

# ---------------- Column 2 ----------------
x, w = 16.05, 15.9
y = block(x, COLTOP, w, "MMFakeBench: the win", [
    ("p", "Test macro-F1 0.6020 on the official split, 9,999 items, scored exactly once. Baseline "
          "0.2037. Gain +0.3983, paired resampling interval [+0.3853, +0.4108]. Accuracy "
          "0.6130. Restated under the arbitration rule: decided 0.6374, lost-correct 2,059, "
          "headline accuracy 0.4070, delivered risk 0.3614. Winner: full fine-tune, soft_ce, "
          "735 steps, 490 training items."),
    ("row", ("GPT-4V + MMD-Agent (frontier agent)", "0.615")),
    ("row", ("LAYA-Vision (this study)", "0.6020")),
    ("row", ("SCPO (fine-tuned, Top-1)", "0.573")),
    ("row", ("GPT-4V Standard", "0.488")),
    ("ps", "Comparators are the papers' own test tables, verified 2026-11-24. Exposure "
           "note: the test population was read once before, in an October diagnostic "
           "ablation of the base model under a selection ban; the winner's own test "
           "scoring is a single read. The tune read (0.7389) survives only as a receipt; "
           "a registered re-judge, E1, runs in Session 1 (slot, bottom)."),
])
y = block(x, y, w, "NewsCLIPpings: the null, diagnosed", [
    ("p", "Trained validation accuracy 0.5104 against a 0.5141 baseline. Scale does not "
          "rescue it: at 10,040 training items the pair-only headline falls to 0.0467, "
          "with 274 of 300 probe items uncertain."),
    ("p", "Diagnosis: the choice scores do not rank the label. Macro one-vs-rest AUC sits "
          "between 0.47 and 0.54 in every NewsCLIPpings and VERITE read, against 0.84 on "
          "the MMFakeBench test read. A frozen-feature probe recorded in October reached "
          "AUC 0.598: some signal sits in the frozen features, and the trained scores "
          "never learned to order by it."),
])
y = block(x, y, w, "VERITE: flat, one class inverted", [
    ("p", "Held-out 200, accuracy: BASE 0.285, TRANSFER 0.320, EVIDENCE 0.325, ADAPTED "
          "0.330. The registered success bar was not met. The full-set ADAPTED read of "
          "0.4725 is inflated by construction (801 of 1,001 rows are its own training "
          "side)."),
    ("p", "Per class, the out-of-context ordering is significantly inverted in the two "
          "transferred arms: TRANSFER AUC 0.3920, interval [0.3174, 0.4667]; ADAPTED "
          "0.3810, interval [0.2978, 0.4643]. Base and evidence arms sit at chance on "
          "that class."),
])
print("COL2 bottom:", y)

# ---------------- Column 3 ----------------
x, w = 32.35, 14.95
y = block(x, COLTOP, w, "Evidence, rescored honestly", [
    ("p", "The early evidence gain was an artifact. Corrected, the cross-stage evidence "
          "delta is +0.0500, interval [-0.0533, +0.1533]: it reads abstain. Probe evidence "
          "holds zero fact-check passages in 512, so fact-check inclusion is untested."),
    ("p", "Fitted arms were scored under a rule the fit never specified: thresholds fitted "
          "on tempered scores were applied to raw scores. Rescored under the specified "
          "rule: Stage B P1A headline 0.3200 (recorded 0.5000), leg 1 gap 7.33 points; "
          "Arm W P1A headline 0.2933, gap 15.33 points. No fitted arm grades as a collapse "
          "under the specified rule, and the study's only leg 2 pass flips to a fail."),
])
y = block(x, y, w, "Calibration: CAL-1, corrected", [
    ("p", "A temperature of 8.4214 fitted on the calibration split repairs that split "
          "(ECE 0.2664 to 0.0865) and damages the recorded held-out read (0.1060 to 0.3955)."),
    ("p", "Correction from the exposure ledger: that read covers the full validation "
          "population, training, selection, and fit items included. On the disjoint "
          "confirmation slice of 300 items the same read is 0.2143 raw to 0.2506 fitted: "
          "the harm is real, about an eighth of the recorded size. A split-half fit at "
          "T = 1.65 repairs its other half (0.0994 to 0.021)."),
])
y = block(x, y, w, "The audit, and its controls", [
    ("p", "Paper two restates headlines under three legs: decided fraction vs the "
          "comparator (leg 1, graded band), correct labels lost to abstention, bar at "
          "most 2 of 300 (leg 2), delivered risk vs any stated target (leg 3). "
          "On our own systems leg 2 stands and fires: Stage A arbitration "
          "destroys 25 of 300 correct labels. Outward, the legs are recoverable for 0 of "
          "8 named published systems: the field does not release what an audit needs."),
    ("p", "Controls, run 2026-11-29: an oracle that abstains only on wrong items loses 0 "
          "correct labels in both stages under both conventions. Random abstention fires "
          "leg 2 in all 1,000 draws, at the rate the counts imply. A margin policy on "
          "Stage B loses 79 correct labels against a random mean of 74.7: the margin "
          "carries almost no signal here, so the instrument cannot certify a policy "
          "whose signal is absent."),
])
print("COL3 bottom:", y)

# ---------------- Bottom panels ----------------
BTOP = 8.45
y = block(0.7, BTOP, 17.3, "The ranking fix: registered, running", [
    ("p", "Registered before any run, 2026-11-29. The training loss never asks the scores "
          "to order items against each other; the fix trains exactly that. Ranked score: "
          "the choice-logit contrast, falsified minus pristine. Loss: pairwise logistic "
          "over cross-class pairs in each batch. Arms: R1 ranking from base, C1 the "
          "matched classification control, R2 ranking from the scale probe. Gate 1: "
          "validation AUC at or above 0.70, with the paired interval against C1 excluding "
          "zero. If both ranking arms fail, the absence sits in the frozen representation, "
          "and the next registered question is the vision tower itself."),
])
print("BOT-L bottom:", y)
y = block(18.45, BTOP, 13.6, "Recovery, and warnings", [
    ("p", "The lost W1 checkpoint was recipe-recovered from the recorded base: tune "
          "macro-F1 0.6213 against the original 0.6533, inside the registered 0.05 band."),
    ("b", "Leakage: source metadata alone nearly solves the MMFakeBench tune split. "
          "Metadata is never a model input."),
    ("b", "Retrieval drifts: at a one-day lag, retrieved evidence sets overlap at a mean "
          "Jaccard of 0.2161. Freeze and hash snapshots."),
])
print("BOT-M bottom:", y)
y = block(32.55, BTOP, 14.75, "Session 1: E1 and D0 in, three to run", [
    ("slot", "SLOT E-F  two-execution disagreement: registered, not yet run"),
    ("slot", "SLOT E1  RUN: macro-F1 0.5013; fails 0.7389, 0.6261; accuracy matches ledger"),
    ("slot", "SLOT D0  RUN: Stage A at k = 4, AUC 0.5857 vs 0.5160; below 0.70 line"),
    ("slot", "SLOT E3  frozen-feature probe: registered, not yet run"),
    ("slot", "SLOT E4  ranking arms, Gate 1 read: registered, not yet run"),
    ("ps", "E1 and D0 are pod-reported; their file pull is pending. Rest fill after the morning resume."),
], alert=True)
print("BOT-R bottom:", y)

# ---------------- Footer ----------------
rect(0, 0.7, 48, 1.75, NAVY)
text(24, 2.05, "Pre-registered in two parts. Every number traces to a stored file or a named receipt, and receipts are labelled as receipts.",
     size=23, color=WHITE, ha="center")
text(24, 1.35, "Full record: github.com/RafiulPaceProjects/PPT-MIDTERM   |   Seidenberg Annual Research Day, December 11, 2026   |   Study spend \\$16.62 of \\$19.83 funded",
     size=23, color=WHITE, ha="center")

fig.savefig("/home/hatch/workspace/misinfo_run/sard-poster/poster_2026-11-29.pdf")
print("saved")
