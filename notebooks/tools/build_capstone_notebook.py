"""Builds notebooks/00_capstone_all_in_one.ipynb: the whole CS 668 Team 3 study
in one notebook. Run from the repository root:

    python3 notebooks/tools/build_capstone_notebook.py
    jupyter nbconvert --to notebook --execute --inplace notebooks/00_capstone_all_in_one.ipynb

Every LAYA number is loaded from a stored result file in this repository and
asserted against its recorded value. The text and image track numbers have no
per-item file in this repository, so they are typed in as receipts with the
document they were copied from.
"""
import nbformat as nbf
from pathlib import Path

cells = []
md = lambda s: cells.append(nbf.v4.new_markdown_cell(s.strip("\n")))
code = lambda s: cells.append(nbf.v4.new_code_cell(s.strip("\n")))

md(r"""
# Multimodal misinformation detection: the whole study in one notebook

**CS 668 Team 3, Pace University, Fall 2026.**
Text track: Harika Etikela. Image track: Ananya Ganni. Combined track (LAYA): Rafiul Haider.
Faculty Advisor: Dr. Krishna Bathula.

**The claim.** A misinformation score is only as strong as the axis it does not report.
Three detectors were built, one for text, one for images and one for an image with its caption.
Each scored well on its own data and failed in a different place outside it.
The new part is a reporting standard for detectors that can answer "uncertain":
print the decided fraction, the correct answers held back, and the error on decided items, together.

**How to read this notebook.** Every number carries one of two tags.

| Tag | Meaning |
|---|---|
| `RECORD` | Loaded from a stored result file in this repository, and checked against its recorded value with an `assert`. If the file changes, the cell fails. |
| `RECEIPT` | Copied from a named document. No per-item file for it is in this repository. |

The notebook only reads stored files. It trains nothing, calls no model, and never touches the
MMFakeBench test set, which was scored exactly once and is closed.

**Sections.** 1 Setup. 2 The four axes. 3 Data. 4 Text track. 5 Image track. 6 LAYA: architecture and
main result. 7 The abstention count. 8 Ranking. 9 Transfer. 10 Retrieved evidence. 11 Where LAYA
stands. 12 GPU Session 1. 13 What stands, what died, and the limits. 14 Source index.
""")

md("## 1. Setup")
code(r"""
import json, hashlib, re
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from IPython.display import display, Markdown

ROOT = Path.cwd()
while not (ROOT / "CLAUDE.md").exists() and ROOT != ROOT.parent:
    ROOT = ROOT.parent
assert (ROOT / "CLAUDE.md").exists(), "Run this notebook from inside the repository."

USED = {}
def load(rel):
    p = ROOT / rel
    b = p.read_bytes()
    USED[rel] = hashlib.sha256(b).hexdigest()[:16]
    return json.loads(b) if rel.endswith(".json") else b.decode()

def check(name, got, want, tol=1e-4):  # recorded values carry 4 decimals
    assert abs(float(got) - float(want)) <= tol, f"{name}: file says {got}, record says {want}"
    return got

REG = load("finals/paper/tools/verified_numbers.json")["numbers"]
def registry(value, must_contain):
    hits = [x for x in REG if x["value"] == value and must_contain.lower() in x["source"].lower()]
    assert hits, f"{value} not in the verified-number registry with '{must_contain}'"
    return float(value), hits[0]["source"]

BLUE, BLUE_DK, ORANGE, GREY, LIGHT = "#0072B2", "#005A8C", "#D55E00", "#595959", "#BDBDBD"
plt.rcParams.update({"figure.dpi": 110, "font.size": 11, "axes.spines.top": False, "axes.spines.right": False})
print("repository root:", ROOT)
""")

md(r"""
## 2. The four axes: what each track actually measured

The review's ontology reads every detector on four axes. The marked cell is where each track failed.
Source: `swarm/integration_2026-12-01/lane3_architecture.md` and `lane1_ontology_map.md`.
""")
code(r"""
rows = [
    ("Text (Harika)",  "words of the article",        "score, cut at 0.5",                 "accuracy at home  [FAILED: confidence did not travel]", "new source, same task"),
    ("Image (Ananya)", "pixels of the image",          "score, then threshold",             "ranking read (AUC)",                                    "outside the family  [FAILED: best size reverses]"),
    ("LAYA (Rafiul)",  "image + caption  [FAILED: signal on one benchmark]", "two typed questions, arbitration", "macro-F1 plus risk at coverage", "three benchmarks"),
]
head = "| Track | Evidence kind | Decision form | Claim form | Transfer kind |\n|---|---|---|---|---|\n"
display(Markdown(head + "\n".join("| " + " | ".join(r) + " |" for r in rows)))
""")

md("## 3. Data")
code(r"""
eda = load("data_summaries/eda.json")
res = load("data_summaries/results.json")
mm = next(r for r in res["runs"] if r["key"] == "mm_paired")
print("MMFakeBench official test, paired arm  [RECORD: data_summaries/results.json]")
print("  attempted", mm["counts"]["attempted"], "| usable", mm["counts"]["usable"], "| decode error", mm["counts"]["error"])
for k, v in mm["support"].items():
    print(f"  {k:30s} {v:5d}")
check("usable test items", mm["counts"]["usable"], 9999, 0)
print()
print("Datasets by track  [RECEIPT: paper/three_track_paper.tex Table 1, lane1_ontology_map.md]")
data = [("Text", "WELFake", "63,678 rows after 8,456 duplicates removed; test 9,552"),
        ("Text", "FakeNewsNet (outside)", "426 articles"),
        ("Text", "LIAR (outside)", "short claims, six labels grouped into two"),
        ("Image", "CIFAKE", "held-out test 3,973 (cleaned subset)"),
        ("Image", "GenImage", "seven generators, one held out at a time"),
        ("LAYA", "MMFakeBench", "4 classes; test 9,999 usable, scored once, closed"),
        ("LAYA", "NewsCLIPpings", "binary; validation 7,024"),
        ("LAYA", "VERITE", "3 classes; local copy 1,001 rows (official 1,000)")]
display(Markdown("| Track | Dataset | Size and notes |\n|---|---|---|\n" + "\n".join(f"| {a} | {b} | {c} |" for a, b, c in data)))
""")

md(r"""
## 4. Text track (Harika Etikela): confidence did not travel

TF-IDF with a linear SVM, and DistilBERT; the ensemble averages their probabilities and cuts at 0.5.
Trained on WELFake only. All numbers are `RECEIPT`s from Harika's Methods/Results document as copied into
`swarm/integration_2026-12-01/lane1_ontology_map.md` (tag [T]).
""")
code(r"""
text = {  # accuracy %, majority-class line %
    "WELFake (home)":         {"SVM": 97.36, "DistilBERT": 99.24, "Ensemble": 99.48, "majority": 54.6},
    "FakeNewsNet (outside)":  {"SVM": 62.21, "DistilBERT": 55.87, "Ensemble": 56.10, "majority": 57.5},
    "LIAR (outside)":         {"SVM": 46.57, "DistilBERT": 51.42, "Ensemble": 50.95, "majority": 55.9},
}
display(Markdown("| Test set | SVM | DistilBERT | Ensemble | Majority line |\n|---|---|---|---|---|\n" +
    "\n".join(f"| {k} | {v['SVM']:.2f} | {v['DistilBERT']:.2f} | {v['Ensemble']:.2f} | {v['majority']:.1f} |" for k, v in text.items())))

fig, ax = plt.subplots(figsize=(7, 3.2))
names = list(text); y = np.arange(len(names))
ens = [text[n]["Ensemble"] for n in names]; maj = [text[n]["majority"] for n in names]
ax.barh(y + 0.2, ens, 0.38, color=[BLUE_DK if e > m else ORANGE for e, m in zip(ens, maj)], label="Ensemble accuracy")
ax.barh(y - 0.2, maj, 0.38, color=LIGHT, label="Majority line")
for i, (e, m) in enumerate(zip(ens, maj)):
    ax.text(e + 0.8, i + 0.2, f"{e:.1f}", va="center"); ax.text(m + 0.8, i - 0.2, f"{m:.1f}", va="center", color=GREY)
ax.set_yticks(y, names); ax.set_xlim(0, 110); ax.set_xlabel("accuracy (%)"); ax.invert_yaxis()
ax.legend(frameon=False, loc="lower right"); ax.set_title("Text: 99.5% at home, at or below the majority line outside", loc="left")
plt.tight_layout(); plt.show()

print("Calibration (ECE, 15 bins): 0.005 to 0.018 on WELFake, 0.23 to 0.43 on the outside sets   [RECEIPT]")
print("Agreement signal, accuracy where the two models agree vs disagree   [RECEIPT: DRAFT2_FIX_SHEET.md Fix 2]")
print("  WELFake      99.88 vs 87.13")
print("  FakeNewsNet  63.51 vs 41.13")
print("  LIAR         47.92 vs 53.77   <- the signal reverses on LIAR, where both models are near chance")
print("ISOT is not an outside set: 100% of its articles are also in WELFake (exact-match check).")
""")

md(r"""
## 5. Image track (Ananya Ganni): the best size reverses

ResNet18 baseline; then a fusion of frozen CLIP ViT-B/16 and DINOv2-small features with a 42-feature
frequency and noise block, trained leave-one-generator-out. All numbers are `RECEIPT`s from Technical
Draft 2, sections IV-B, IV-D and V, as copied into `lane1_ontology_map.md` (tag [I]).
""")
code(r"""
print("ResNet18 on held-out CIFAKE: accuracy 95.7% [95.2, 96.2], AUC 0.993   [RECEIPT]")
gens = {"ADM": 0.43, "BigGAN": 0.49, "GLIDE": 0.58, "Midjourney": 0.55, "SD15": 0.81, "VQDM": 0.51, "Wukong": 0.80, "StyleGAN faces": 0.46}
size = [32, 64, 128, 224]
held = [0.693, 0.775, 0.852, 0.886]  # held-out generators, fusion model
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 3.4))
a1.bar(list(gens), list(gens.values()), color=[ORANGE if v < 0.55 else LIGHT for v in gens.values()])
a1.axhline(0.5, color=GREY, ls="--", lw=1); a1.set_ylim(0, 1); a1.set_ylabel("AUC")
a1.set_title("CIFAKE-trained ResNet18 on unseen generators", loc="left"); a1.tick_params(axis="x", rotation=40)
a2.plot(size, held, "o-", color=BLUE, label="held-out generators (inside the family)")
a2.plot([32, 224], [0.818, 0.427], "o-", color=ORANGE, label="CIFAKE test (outside the family)")
a2.axhline(0.5, color=GREY, ls="--", lw=1)
for x, v in zip(size, held): a2.annotate(f"{v:.3f}", (x, v), textcoords="offset points", xytext=(0, -15 if x == 32 else 7), ha="center", color=BLUE)
a2.annotate("0.818", (32, 0.818), textcoords="offset points", xytext=(0, 7), ha="center", color=ORANGE)
a2.annotate("0.427", (224, 0.427), textcoords="offset points", xytext=(0, -15), ha="center", color=ORANGE)
a2.set_xticks(size, [f"{s} px" for s in size]); a2.set_ylim(0, 1); a2.set_ylabel("AUC")
a2.set_title("Fusion model: the best size reverses outside", loc="left"); a2.legend(frameon=False, fontsize=9, loc="lower left")
plt.tight_layout(); plt.show()
print("Fusion beats a same-size ResNet18 by 0.16 to 0.19 AUC at every resolution.  [RECEIPT]")
print("Removing the frequency block changes AUC by only -0.003 to -0.013: the gain comes from the frozen CLIP and DINOv2 features.  [RECEIPT]")
""")

md(r"""
## 6. LAYA (Rafiul Haider): architecture and the main result

LAYA-Vision (`thaitea/laya-vision@f2fe3c12`, built on SmolVLM-256M): 201,161,347 parameters, 114,728,323 trained.
The vision tower is frozen; the language encoder and a two-layer decision head are fine-tuned on 490 MMFakeBench items.
One forward pass answers two typed questions: a **choice question** (probabilities over the dataset's classes)
and a **noul screen** (P(fake), binary). When they disagree on the fake side, arbitration records **"uncertain"**.
Source metadata is never an input.

The test-set numbers below come from `swarm/math_audits/mmfb_resim_out.json`, a re-simulation from the stored
per-item files, which needed no new judging.
""")
code(r"""
R = load("swarm/math_audits/mmfb_resim_out.json")
w, b, d = R["test_winner"], R["test_baseline"], R["test_delta_macro_f1"]
check("winner macro-F1", w["macro_f1"], 0.6020)
check("baseline macro-F1", b["macro_f1"], 0.2037)
check("delta", d["delta"], 0.3983)
check("delta lower", d["ci95"][0], 0.3853); check("delta upper", d["ci95"][1], 0.4108)
check("paired n", R["test_alignment"]["paired_n"], 9999, 0)
print(f"MMFakeBench official test, n = {w['n']:,}, scored once   [RECORD]")
print(f"  trained LAYA macro-F1 {w['macro_f1']:.4f}   untrained baseline {b['macro_f1']:.4f}")
print(f"  difference +{d['delta']:.4f}, paired resampling interval [{d['ci95'][0]:.3f}, {d['ci95'][1]:.3f}]  -> decided: the interval excludes zero")
LABELS = ["original", "textual_veracity_distortion", "visual_veracity_distortion", "mismatch"]
display(Markdown("| Class | Baseline F1 | LAYA F1 |\n|---|---|---|\n" +
    "\n".join(f"| {l} | {bb:.3f} | {ww:.3f} |" for l, bb, ww in zip(LABELS, b["per_class_f1"], w["per_class_f1"]))))
""")

md(r"""
## 7. The abstention count: every one of the 9,999 test items

Accuracy alone hides what "uncertain" costs. The standard prints three numbers together:
the **decided fraction**, the **correct answers held back**, and the **error on decided items**.
""")
code(r"""
A = R["test_winner_verdict_accounting"]
L3 = load("swarm/reviewer_response_2026-11-30/mj6/leg3_out.json")
n, dec, unc = A["n"], A["n_decided"], A["n_uncertain"]
right_decided = round(A["headline_accuracy"] * n)            # decided and its label right
right_by_label = round(A["including_uncertain_accuracy"] * n)  # label right, decided or not
wrong_decided = dec - right_decided
held_right = right_by_label - right_decided
held_wrong = unc - held_right
check("right and decided", right_decided, 4070, 0); check("wrong and decided", wrong_decided, 2303, 0)
check("held back, label right", held_right, 2059, 0); check("held back, label wrong", held_wrong, 1567, 0)
check("lost-correct (leg 3 file)", L3["restatement"]["lost_correct"], held_right, 0)
risk = L3["leg3_delivered_risk"]
check("delivered risk", risk["risk"], 0.3614); check("risk = wrong/decided", wrong_decided / dec, risk["risk"], 1e-4)

print(f"decided {dec:,} of {n:,} = {dec/n:.1%}   [RECORD]")
print(f"correct answers held back as 'uncertain': {held_right:,} of {right_by_label:,} right answers")
print(f"error on decided items: {wrong_decided:,} / {dec:,} = {risk['risk']:.4f}, interval {risk['paired_resampling_interval_95']}")
print(f"count 'uncertain' as wrong: accuracy {A['headline_accuracy']:.3f}; count it by its label: {A['including_uncertain_accuracy']:.3f}")
print("Note: the 0.3614 risk is arithmetic. No risk target was registered, so it is not a pass or fail.")

groups = [("Decided, label right", right_decided, BLUE_DK, True), ("Decided, label wrong", wrong_decided, "#8A8A8A", True),
          ("Held back, label right", held_right, BLUE_DK, False), ("Held back, label wrong", held_wrong, "#8A8A8A", False)]
fig, axes = plt.subplots(1, 4, figsize=(13, 3.6))
for ax, (t, k, c, filled) in zip(axes, groups):
    cols = 80; xs = np.arange(k) % cols; ys = -(np.arange(k) // cols)
    ax.scatter(xs, ys, s=2.2, c=c if filled else "none", edgecolors=c, linewidths=0.35)
    ax.set_title(f"{t}\n{k:,}", fontsize=10); ax.set_xlim(-1, cols); ax.set_ylim(-52, 1); ax.axis("off")
fig.suptitle("All 9,999 MMFakeBench test items. Filled: decided. Ring: held back. Blue: label right. Grey: wrong.", fontsize=10)
plt.tight_layout(); plt.show()
""")

md(r"""
## 8. Ranking: the signal is on one benchmark

On MMFakeBench, the clean confirmation set (300 validation items in no development roster) gives the ranking AUC.
The often-quoted 0.9302 uses all 1,000 validation items, including ones the study looked at during development,
so it is **not** a held-out number; it appears below only as the reproduction gate.
""")
code(r"""
M = load("swarm/reviewer_response_2026-11-30/mj1/mj1_confirmation_auc_out.json")
check("confirmation AUC", M["macro_auc"], 0.8387)
lo, hi = M["macro_delong_ci95"]
print(f"MMFakeBench clean confirmation (n = {M['reproduction_gates']['confirmation_n']}): macro AUC {M['macro_auc']:.4f} [{lo:.4f}, {hi:.4f}]   [RECORD]")
for k, v in M["per_class"].items(): print(f"  {k:30s} {v['auc']:.3f}")
print(f"reproduction gate only, not held out: full-1,000 validation AUC {M['reproduction_gates']['full_1000_macro_auc_round4']}")

txt = load("swarm/math_audits/auc_recompute_out.txt")
ncp = float(re.search(r"Stage A P0: n=300 macro OvR AUC = ([0-9.]+)", txt).group(1)); check("NewsCLIPpings AUC", ncp, 0.5160)
V = load("swarm/math_audits/verite_inversion_check_out.json")
vh, vf = V["BASE"]["held200"]["macro"], V["BASE"]["full1001"]["macro"]
print(f"NewsCLIPpings probe (n = 300): AUC {ncp:.4f}   [RECORD]")
print(f"VERITE: macro AUC {vh:.4f} (held-out 200), {vf:.4f} (all 1,001); out-of-context class {V['BASE']['ooc_held200']['auc_rank']:.4f}, below 0.5   [RECORD]")

fig, ax = plt.subplots(figsize=(6.5, 2.6))
names = ["MMFakeBench\n(clean 300)", "NewsCLIPpings", "VERITE\n(held-out 200)"]; vals = [M["macro_auc"], ncp, vh]
ax.bar(names, vals, color=[BLUE_DK, ORANGE, ORANGE]); ax.errorbar([0], [M["macro_auc"]], yerr=[[M["macro_auc"] - lo], [hi - M["macro_auc"]]], color="k", capsize=4)
ax.axhline(0.5, color=GREY, ls="--", lw=1); ax.set_ylim(0, 1); ax.set_ylabel("ranking AUC")
for i, v in enumerate(vals): ax.text(i + (0.22 if i == 0 else 0), v + 0.03, f"{v:.3f}", ha="center")
ax.set_title("Ranking signal: present on MMFakeBench, at chance elsewhere", loc="left"); plt.tight_layout(); plt.show()
""")

md("## 9. Transfer: the recipe did not transfer")
code(r"""
nc_t, src1 = registry("0.5104", "NCP trained-arm")
nc_b, src2 = registry("0.5141", "NewsCLIPpings")
vt, src3 = registry("0.3506", "VERITE"); vb, src4 = registry("0.3467", "VERITE")
display(Markdown(
"| Benchmark | Untrained | Trained or transferred | Verdict |\n|---|---|---|---|\n"
f"| NewsCLIPpings (validation 7,024), accuracy | {nc_b:.4f} | {nc_t:.4f} | H2 not met: a null |\n"
f"| VERITE (1,001), accuracy, MMFakeBench winner transferred | {vb:.4f} | {vt:.4f} | H3 not met: label churn, not transfer |"))
print("Source: finals/paper/tools/verified_numbers.json (the study's verified-number registry)   [RECORD]")
print("Adaptation gains in this study are dataset-conditional: the recipe learns falsity that is stylistic,")
print("not falsity that is per-item and factual.")
""")

md(r"""
## 10. Retrieved evidence: the best-looking gain was flat

Stage B trained with retrieved evidence. Counting "uncertain" as wrong made evidence look like a big win.
Counting by label, the evidence arm and the pair-only arm are level: the gain was an abstention collapse.
""")
code(r"""
L0 = load("swarm/listb/l0_restatement/l0_results.json")
p0, p1 = L0["reads"]["stageB"]["P0"], L0["reads"]["stageB"]["P1A"]
check("Stage B gain, headline", p1["acc_headline"] - p0["acc_headline"], 0.2467, 1e-4)
check("P0 incl. uncertain", p0["acc_incl_uncertain"], 0.5167, 1e-4); check("P1A incl. uncertain", p1["acc_incl_uncertain"], 0.5133, 1e-4)
display(Markdown(
"| Stage B probe (n = 300) | Uncertain | Count 'uncertain' as wrong | Count by label |\n|---|---|---|---|\n"
f"| Pair only (P0) | {p0['n_uncertain']} | {p0['acc_headline']:.4f} | {p0['acc_incl_uncertain']:.4f} |\n"
f"| With evidence (P1A) | {p1['n_uncertain']} | {p1['acc_headline']:.4f} | {p1['acc_incl_uncertain']:.4f} |"))
print(f"headline gain +{p1['acc_headline'] - p0['acc_headline']:.4f}; by label {p1['acc_incl_uncertain'] - p0['acc_incl_uncertain']:+.4f}   [RECORD]")
""")

md("## 11. Where LAYA stands on the official MMFakeBench test")
code(r"""
pub = [("MMD-Agent (GPT-4V + tools)", "61.5", "MMD-Agent MMFakeBench TEST"), ("SCPO", "57.3", "SCPO Top-1"),
       ("GPT-4V, standard", "48.8", "GPT-4V Standard MMFakeBench TEST")]
board = [(name, registry(v, key)[0] / 100) for name, v, key in pub]
board += [("LAYA-Vision, ours (201M)", w["macro_f1"]), ("LAYA before training", b["macro_f1"])]
lav = load("finals/results/competitors_mmfakebench.md")
row = re.search(r"\| LLaVA-1.6-34B \| Standard prompting \| ([0-9.]+) \| ([0-9.]+) \| ([0-9.]+) \|", lav)
check("LLaVA-1.6-34B standard, TEST macro-F1", float(row.group(3)), 25.4, 1e-9)   # 25.7 is its VALIDATION score
board += [("LLaVA-1.6-34B, standard", float(row.group(3)) / 100)]
board.sort(key=lambda t: t[1])
fig, ax = plt.subplots(figsize=(7.5, 3.2))
ax.barh([n for n, _ in board], [v for _, v in board], color=[BLUE_DK if n.startswith("LAYA-Vision") else LIGHT for n, _ in board])
for i, (_, v) in enumerate(board): ax.text(v + 0.005, i, f"{v:.3f}", va="center")
ax.set_xlim(0, 0.72); ax.set_xlabel("macro-F1, official MMFakeBench test (published)")
ax.set_title("Above every other verified system except MMD-Agent", loc="left"); plt.tight_layout(); plt.show()
print("DeceptionDecoded reports 0.587 on a split that could not be verified; it is not ranked.")
print("LAYA does not lead MMFakeBench: MMD-Agent's 0.615 is higher.")
""")

md(r"""
## 12. GPU Session 1 (ended 2026-11-30)

`RECEIPT`s from `swarm/session1/SESSION1_VERDICTS.md`. The per-item outputs sit on the pod volume; the capture
to durable storage is still owed, so these are cited as receipts, not records.
""")
code(r"""
s1 = load("swarm/session1/SESSION1_VERDICTS.md")
for needle in ["0.5013", "0.5857", "0.5160"]:
    assert needle in s1, needle
display(Markdown(
"| Experiment | Result | Verdict |\n|---|---|---|\n"
"| E-F, two-runtime jitter | 0 disagreements against the stored loop pass | done |\n"
"| E1, tune re-judge | macro-F1 0.5013; accuracy 0.6381 matches the ledger | fails both recorded tune numbers (0.7389 claimed, 0.6261 resimulated) |\n"
"| D0, permutation diagnostic | Stage A k = 4 AUC 0.5857 vs 0.5160 single pass | below the registered 0.70 line |\n"
"| E3, E4 (frozen-feature probe, ranking-fix arms) | not run | the membership file never reached the pod |"))
""")

md(r"""
## 13. What stands, what died, and the limits

**Stands.**
- MMFakeBench: trained LAYA macro-F1 0.602 against 0.204 untrained, difference +0.398 [0.385, 0.411], test scored once.
- The abstention count: 63.7% decided, 2,059 of 6,129 right answers held back, 0.361 error on decided items [0.350, 0.373].
- Ranking on MMFakeBench clean confirmation: AUC 0.839 [0.804, 0.873].
- Each track's failure axis: text confidence did not travel; the image track's best size reverses outside; LAYA's signal lives on one benchmark.

**Died or never stood.**
- 0.7389 tune macro-F1 (E1 re-judged it at 0.5013).
- 0.9302 as a held-out AUC (it uses development items; the clean number is 0.8387).
- The +0.2467 evidence gain (flat when counted by label).
- Transfer of the recipe to NewsCLIPpings or VERITE.
- Any claim that LAYA leads MMFakeBench, any passed risk target, and any ranking-fix result (not run yet).

**Limits.**
- MMFakeBench test set scored once and closed; a single training seed.
- Two outside image sources only.
- FakeNewsNet has 426 articles (margin of error about 5 points).
- The literature review's second human check is not yet done.
""")

md("## 14. Source index: every file this notebook read")
code(r"""
display(Markdown("| File | sha256 (first 16) |\n|---|---|\n" + "\n".join(f"| `{k}` | `{v}` |" for k, v in USED.items())))
print(len(USED), "files read; every RECORD number above passed its assert.")
""")

nb = nbf.v4.new_notebook(); nb["cells"] = cells
nb["metadata"] = {"kernelspec": {"name": "python3", "display_name": "Python 3", "language": "python"},
                  "language_info": {"name": "python"}}
out = Path(__file__).resolve().parents[1] / "00_capstone_all_in_one.ipynb"
nbf.write(nb, out); print("wrote", out)
