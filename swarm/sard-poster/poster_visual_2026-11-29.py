#!/usr/bin/env python3
"""Visual SARD poster assembly, 2026-11-29. 48 x 36 in landscape.

The visual companion to poster_2026-11-29.pdf (the record version,
untouched). Every figure comes from poster_visual_figures.py, which
recomputes its numbers from stored files into
poster_visual_values.json. Text on this poster is limited to the
title, panel titles, one-line captions naming their sources, the
verdict grid, the pending slots, and the closing sentence, per
VISUAL_CONCEPT_2026-11-29.md.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import matplotlib.image as mpimg
from pathlib import Path

OUT = Path.home() / "workspace/misinfo_run/sard-poster"
FIGS = OUT / "figs_visual"

NAVY = "#173059"
MIDBLUE = "#1F5AA6"
ACCENT = "#D67600"
LIGHTBG = "#EEF2F8"
SLOTBG = "#FFF3D6"
INK = "#12161E"
WHITE = "#FFFFFF"
GREY = "#8A93A3"

W, H = 48.0, 36.0
fig = plt.figure(figsize=(W, H), dpi=150)
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, W); ax.set_ylim(0, H); ax.axis("off")
ax.add_patch(Rectangle((0, 0), W, H, color=WHITE, zorder=0))


def rect(x, y, w, h, color, z=1):
    ax.add_patch(Rectangle((x, y), w, h, color=color, zorder=z))


def text(x, y, s, size=20, bold=False, color=INK, ha="left", va="center",
         z=5):
    ax.text(x, y, s, fontsize=size, fontweight="bold" if bold else "normal",
            color=color, ha=ha, va=va, zorder=z)


def panel(x, y, w, h, title):
    rect(x, y, w, h, LIGHTBG)
    text(x + 0.45, y + h - 0.48, title, size=20, bold=True, color=NAVY)


def caption(x, y, s):
    text(x, y, s, size=13.5, color=INK)


def place(img, x, y, w):
    im = mpimg.imread(FIGS / img)
    h = w * im.shape[0] / im.shape[1]
    a = fig.add_axes([x / W, y / H, w / W, h / H], zorder=4)
    a.imshow(im); a.axis("off")
    return h


# ---------------- Title band ----------------
rect(0, 32.55, W, 3.45, NAVY)
rect(0, 32.30, W, 0.25, ACCENT)
text(24, 35.35, "Testing Input Evidence and System One Decisions "
     "in Misinformation Classification", size=31, bold=True,
     color=WHITE, ha="center")
text(24, 34.45, "A headline number is three numbers: decided fraction, "
     "lost-correct count, delivered risk.", size=24, bold=True,
     color=ACCENT, ha="center")
text(24, 33.65, "Ananya Saravani Ganni    Harika Etikela    "
     "Rafiul Haider    Krishna Bathula", size=21, bold=True,
     color=WHITE, ha="center")
text(24, 32.95, "Seidenberg School of Computer Science and Information "
     "Systems, Pace University  |  Analytics Capstone, Fall 2026",
     size=16.5, color=WHITE, ha="center")

# ---------------- Centre: the ledger flow ----------------
panel(12.5, 17.0, 23.0, 15.0, "WHERE THE CORRECT ANSWERS WENT")
place("fig1_ledger_flow.png", 13.1, 18.35, 21.8)
caption(12.95, 17.5, "The information ledger: 300 probe items, stage by "
        "stage. Source: exp_c_information_ledger_out.json.")

# ---------------- Left top: margins ----------------
panel(0.6, 24.9, 11.3, 7.1, "CONFIDENCE WITHOUT ORDER")
place("fig2_margins.png", 0.9, 26.35, 10.7)
caption(0.95, 25.45, "Margins and AUC from the stored prediction "
        "files, PATH_MANIFEST.md.")

# ---------------- Left middle: risk and coverage ----------------
panel(0.6, 17.0, 11.3, 7.6, "WITHHOLDING DOES NOT BUY SAFETY")
place("fig3_riskcov.png", 2.8, 18.15, 6.9)
caption(0.95, 17.45, "Selective risk by margin rank, from the same "
        "stored probe rows.")

# ---------------- Right top: controls ----------------
panel(36.1, 24.9, 11.3, 7.1, "THE AUDIT, TESTED ON CONTROLS")
place("fig4_controls.png", 38.3, 26.15, 6.9)
caption(36.45, 25.45, "Source: constructed_controls_out.json; "
        "whiskers, 95 percent range, 1,000 draws.")

# ---------------- Right middle: three datasets ----------------
panel(36.1, 17.0, 11.3, 7.6, "THREE DATASETS, THREE VERDICTS")
place("fig5_datasets.png", 36.4, 20.15, 10.7)
caption(36.45, 18.35, "Recomputed from the stored prediction files "
        "named in poster_visual_values.json.")
text(36.45, 19.35, "One recipe: a large gain, a null, and a small "
     "gain that does not carry the claim.", size=15, color=INK)

# ---------------- Lower left: stage losses ranked ----------------
panel(0.6, 9.3, 23.0, 7.3, "EVERY STAGE, RANKED BY WHAT IT DESTROYED")
place("fig1b_stage_losses.png", 4.4, 10.35, 15.2)
caption(0.95, 9.75, "Source: exp_c_information_ledger_out.json, "
        "stage losses ranked.")

# ---------------- Lower right: verdict grid ----------------
panel(24.2, 9.3, 23.2, 7.3, "THE HYPOTHESIS LEDGER")
rows = [
    ("H1", "MET", MIDBLUE,
     "MMFakeBench adaptation: 0.6020 against a 0.2037 baseline. Restated under "
     "arbitration: decided 0.6374, lost-correct 2,059, delivered risk 0.3614."),
    ("H2", "NOT MET", ACCENT,
     "NewsCLIPpings transfer: 0.5104 against a 0.5141 baseline."),
    ("H3", "NOT MET", ACCENT,
     "VERITE transfer: held-out adapted accuracy 0.3300."),
    ("H4", "MET", MIDBLUE,
     "Minimum tune recall held above its registered floor."),
    ("H5", "MET, QUALIFIED", MIDBLUE,
     "Calibration: the split-half temperature held where the full "
     "fit did not."),
    ("H-H", "NOT SUPPORTED", ACCENT,
     "The second pass: the gain sat in arbitration, not re-reading."),
    ("RACE", "INCOMPLETE", GREY,
     "Sufficiency race: no verdict yet; the race code is under repair."),
    ("FINAL", "UNDER TEST", GREY,
     "The three-leg audit: leg 2 stands; the outward census is open."),
]
for i, (name, verdict, color, line) in enumerate(rows):
    yy = 15.52 - i * 0.74
    rect(24.65, yy - 0.30, 3.1, 0.60, color)
    text(26.2, yy, verdict, size=14.5, bold=True, color=WHITE,
         ha="center")
    text(28.05, yy, name, size=16, bold=True, color=NAVY)
    text(30.15, yy, line, size=14.5, color=INK)
caption(24.55, 9.66, "Verdicts as recorded in LAYA_FINAL_RECORD.md.")

# ---------------- Pending band ----------------
panel(0.6, 2.05, 46.8, 6.9, "SESSION 1: REGISTERED EXPERIMENTS")
slots = [
    ("SLOT E-F", "NOT YET RUN", ACCENT, "two-execution disagreement",
     "registered, not yet run; fills from the "
     "session capture when it lands"),
    ("SLOT E1", "0.5013", MIDBLUE,
     "tune re-judge macro-F1; fails 0.7389 and 0.6261",
     "accuracy 0.6381 matches the ledger; pod-reported, pull pending"),
    ("SLOT D0", "0.5857", MIDBLUE,
     "Stage A at k = 4 AUC; single-pass baseline 0.5160",
     "above baseline, below the 0.70 line; pod-reported, pull pending"),
    ("SLOT E3", "NOT YET RUN", ACCENT, "frozen-feature probe",
     "registered, not yet run; fills from the "
     "session capture when it lands"),
    ("SLOT E4", "NOT YET RUN", ACCENT, "ranking arms, Gate 1 read",
     "registered, not yet run; fills from the "
     "session capture when it lands"),
]
for i, (name, status, status_color, sub, note) in enumerate(slots):
    x = 1.05 + i * 9.36
    rect(x, 2.65, 8.9, 4.9, SLOTBG)
    rect(x, 7.05, 8.9, 0.5, ACCENT)
    text(x + 4.45, 6.55, name, size=19, bold=True, color=NAVY,
         ha="center")
    text(x + 4.45, 5.15, status, size=27, bold=True, color=status_color,
         ha="center")
    text(x + 4.45, 3.85, sub, size=14.5, color=INK, ha="center")
    text(x + 4.45, 3.05, note, size=12, color=INK, ha="center")

# ---------------- Footer ----------------
rect(0, 0, W, 1.8, NAVY)
text(24, 0.92, "Performance is claimed only where it survived.",
     size=31, bold=True, color=WHITE, ha="center")

fig.savefig(OUT / "poster_visual_2026-11-29.pdf")
print("saved", OUT / "poster_visual_2026-11-29.pdf")
