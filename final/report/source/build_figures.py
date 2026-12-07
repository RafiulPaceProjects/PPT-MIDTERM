"""Build every report figure from numbers parsed out of the executed notebooks.
Writes figure_data.json (all numbers + the saved cell each came from)."""
import json, re
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

ROOT = Path("/Users/rafiulhaider/Documents/Misinformation")
OUT = ROOT / "output/sard-report"
FIG = OUT / "figures"
HARIKA = ROOT / "data/reports/wellfake_artifacts/Capstone_Harika_FINAL_Text_Track.ipynb"
ANANYA = ROOT / "data/reports/cifake_artifacts/2_Image_Track_CIFAKE_Part2_Generalization.ipynb"
MAINRUN = ROOT / "tmp/ppt-midterm-presentation/finals/notebook/LAYA_MainRun_Executed.ipynb"
TEST_ONCE = ROOT / "data/processed/midterm/trained_mmfakebench_test_v1/test_once.json"
WELFAKE_JSON = ROOT / "data/reports/wellfake_artifacts/wellfake_text_track_v1.json"

def out(nb, i):
    return "".join("".join(o.get("text", "")) if "text" in o else "".join(o.get("data", {}).get("text/plain", []))
                   for o in nb["cells"][i].get("outputs", []))
H, A, M = (json.loads(p.read_text()) for p in (HARIKA, ANANYA, MAINRUN))
data = {}

# ---- text track (Harika, cells 74 and 76) -------------------------------
t74 = out(H, 74)
text = {}
for m in re.finditer(r"(WELFake test|FakeNewsNet|LIAR)\s+(SVM \(raw\)|DistilBERT \(full\)|Ensemble \(avg\))\s+(\d+)\s+([\d.]+)", t74):
    text.setdefault(m[1], {})[m[2]] = (int(m[3]), float(m[4]))
floor = {k: float(v) for k, v in re.findall(r"'(WELFake test|FakeNewsNet|LIAR)': '([\d.]+)%'", t74)}
assert len(text) == 3 and all(len(v) == 3 for v in text.values()) and len(floor) == 3
agree = {}
for m in re.finditer(r"(WELFake test|FakeNewsNet|LIAR)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+(\d+)", out(H, 76).split("Same question")[0]):
    agree[m[1]] = dict(acc_agree=float(m[3]), acc_disagree=float(m[4]), n_disagree=int(m[5]))
data["text"] = {"source": "Harika executed text-track notebook, cells 74 and 76", "accuracy": text, "majority_floor_pct": floor,
                "n": {k: v["SVM (raw)"][0] for k, v in text.items()}, "agreement": agree}
w = json.loads(WELFAKE_JSON.read_text())["backed_claims"]
data["reuters"] = {"source": "wellfake_text_track_v1.json (signed)", "real": w["reuters_in_real_training_articles"]["value"],
                   "fake": w["reuters_in_fake_training_articles"]["value"], "cleaned_svm": w["cleaned_svm_test_accuracy"]["value"],
                   "no_reuters_svm": w["no_reuters_svm_test_accuracy"]["value"]}

# ---- image track (Ananya, cells 18, 19, 22) -----------------------------
t19, t18, t22 = out(A, 19), out(A, 18), out(A, 22)
tc = {}
for m in re.finditer(r"Fusion \(all cues\)\s+(32|64|128|224)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)", t19.split("TABLE C")[1]):
    tc[int(m[1])] = dict(single=float(m[2]), multi=float(m[3]), gain=float(m[4]))
rn = re.search(r"ResNet18 fine-tuned\s+([\d.]+) \[[^\]]*\]\s+[\d.]+\s+([\d.]+) \[[^\]]*\]\s+[\d.]+\s+([\d.]+) \[", t18)
resnet = {32: float(rn[1]), 64: float(rn[2]), 128: float(rn[3])}
te = {}
for m in re.finditer(r"\d+\s+(32|64|128|224)\s+(CIFAKE test|StyleGAN faces)\s+(\d+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)", t22):
    te.setdefault(m[2], {})[int(m[1])] = dict(auc=float(m[4]), lo=float(m[5]), hi=float(m[6]))
assert len(tc) == 4 and len(te) == 2 and all(len(v) == 4 for v in te.values())
data["image"] = {"source": "Ananya executed Part 2 notebook, Tables A, C, E (cells 18, 19, 22)",
                 "fusion_cifake_only_vs_seven": tc, "resnet18_seven_generators": resnet, "external_tests": te}

# ---- combined track ------------------------------------------------------
to = json.loads(TEST_ONCE.read_text())["bootstrap"]
v49 = out(M, 49)
ncp_base = float(re.search(r"base transfer \(PASS 1\) ([\d.]+)", v49)[1])
ncp_ft = float(re.search(r"val accuracy ([\d.]+)", v49)[1])
ver_ft = float(re.search(r"winner accuracy ([\d.]+)", v49)[1])
ver_base = float(re.search(r"verite val baseline: \{'accuracy': ([\d.]+)", out(M, 13))[1])
data["combined"] = {"source": "test_once.json; LAYA_MainRun_Executed cells 13 and 49",
                    "mmfakebench_macro_f1": [to["baseline_macro_f1"], to["winner_macro_f1"]], "n": to["n"],
                    "newsclippings_acc": [ncp_base, ncp_ft], "verite_acc": [ver_base, ver_ft]}
(OUT / "figure_data.json").write_text(json.dumps(data, indent=1))

# ---- styling -------------------------------------------------------------
plt.rcParams.update({"font.family": "STIXGeneral", "mathtext.fontset": "stix", "font.size": 8.5,
                     "axes.linewidth": 0.7, "axes.spines.top": False, "axes.spines.right": False,
                     "pdf.fonttype": 42})
INK, SLATE, DARK, LIGHT, GRAY, RUST = "#1c2b3a", "#4f7499", "#1a3050", "#a9c0d6", "#b5b5b5", "#a8532c"

from decimal import Decimal, ROUND_HALF_UP
def hu(x, nd=1):
    q = Decimal(1).scaleb(-nd)
    return str(Decimal(str(round(x, 4 if nd < 3 else 6))).quantize(q, rounding=ROUND_HALF_UP))

def save(fig, name):
    fig.savefig(FIG / f"{name}.pdf", bbox_inches="tight", pad_inches=0.03)
    fig.savefig(FIG / f"{name}.png", dpi=200, bbox_inches="tight", pad_inches=0.03)
    plt.close(fig)

# ---- Figure 1: workflow --------------------------------------------------
fig, ax = plt.subplots(figsize=(7.4, 1.75)); ax.set_xlim(0, 100); ax.set_ylim(0, 24); ax.axis("off")
def box(x, y, w, h, txt, dashed=False):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="square,pad=0", fc="white", ec=DARK, lw=0.9, ls="--" if dashed else "-"))
    ax.text(x + w / 2, y + h / 2, txt, ha="center", va="center", fontsize=7.8, color=INK, linespacing=1.15)
def arrow(x1, y1, x2, y2):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>", mutation_scale=7, lw=0.8, color=DARK, shrinkA=0, shrinkB=0))
rows = [(17.5, "Article text", "Text detector\nSVM + DistilBERT"), (9.5, "Image", "Image detector\nCLIP + DINOv2 + frequency"),
        (1.5, "Image + caption", "Combined detector\nLAYA-Vision")]
for y, a, b in rows:
    box(0, y, 17, 5.5, a); arrow(17, y + 2.75, 24, y + 2.75); box(24, y, 29, 5.5, b); ax.plot([53, 59], [y + 2.75, y + 2.75], color=DARK, lw=0.8)
ax.plot([59, 59], [4.25, 20.25], color=DARK, lw=0.8); arrow(59, 12.25, 65, 12.25)
box(65, 9.5, 18, 5.5, "Verdict, confidence,\nexplanation"); arrow(83, 12.25, 87, 12.25); box(87, 9.5, 13, 5.5, "Demo app\n(planned)", dashed=True)
save(fig, "fig1_workflow")

# ---- Figure 2: text ------------------------------------------------------
import numpy as np
fig, ax = plt.subplots(figsize=(7.4, 1.95))
sets = [("WELFake (held-out)", "WELFake test"), ("FakeNewsNet (unseen)", "FakeNewsNet"), ("LIAR (unseen)", "LIAR")]
series = [("SVM", "SVM (raw)", SLATE), ("DistilBERT", "DistilBERT (full)", DARK), ("Ensemble", "Ensemble (avg)", LIGHT)]
width = 0.19
for s, (lab, key, col) in enumerate(series):
    xs = np.arange(3) + (s - 1.5) * width
    vals = [round(text[k][key][1] * 100, 2) for _, k in sets]
    ax.bar(xs, vals, width, color=col, label=lab)
    for x, v in zip(xs, vals): ax.text(x, v + 1, hu(v, 1), ha="center", fontsize=6.6)
xs = np.arange(3) + 1.5 * width; fv = [floor[k] for _, k in sets]
ax.bar(xs, fv, width, color=GRAY, label="Majority baseline")
for x, v in zip(xs, fv): ax.text(x, v + 1, hu(v, 1), ha="center", fontsize=6.6)
ax.set_xticks(range(3)); ax.set_xticklabels([l for l, _ in sets]); ax.set_ylim(0, 112); ax.set_ylabel("Accuracy (%)")
ax.legend(ncol=4, frameon=False, loc="upper center", bbox_to_anchor=(0.5, 1.13), fontsize=7.4, handlelength=1.1, columnspacing=1.6)
save(fig, "fig2_text")

# ---- Figures 3 and 4: images ---------------------------------------------
fig, (a, b) = plt.subplots(1, 2, figsize=(7.4, 2.05), gridspec_kw={"wspace": 0.28})
px = [32, 64, 128, 224]
a.plot(px, [tc[p]["multi"] for p in px], "-o", color=DARK, ms=4, lw=1.4, label="Fusion, 7 generators")
a.plot(px[:3], [resnet[p] for p in px[:3]], "-^", color=RUST, ms=4, lw=1.4, label="ResNet18, 7 generators")
a.plot(px, [tc[p]["single"] for p in px], "-s", color=GRAY, ms=4, lw=1.4, label="Fusion, CIFAKE only")
a.axhline(0.5, color=INK, ls=":", lw=0.8); a.set_xscale("log", base=2); a.set_xticks(px); a.set_xticklabels([f"{p} px" for p in px])
a.set_ylim(0.35, 1.02); a.set_ylabel("AUC (held-out generator)"); a.set_title("Held-out generator, by input size", fontsize=8.2)
a.legend(frameon=False, fontsize=6.9, loc="upper left", handlelength=1.6)
wd = 0.36
for j, (name, col) in enumerate([("CIFAKE test", DARK), ("StyleGAN faces", LIGHT)]):
    vals = [te[name][p]["auc"] for p in px]; err = [[te[name][p]["auc"] - te[name][p]["lo"] for p in px], [te[name][p]["hi"] - te[name][p]["auc"] for p in px]]
    xs = np.arange(4) + (j - 0.5) * wd
    b.bar(xs, vals, wd, color=col, label=name, yerr=err, error_kw=dict(lw=0.7, capsize=1.5))
    for x, v, e in zip(xs, vals, err[1]): b.text(x, v + e + 0.012, f"{v:.2f}", ha="center", fontsize=6.4)
b.axhline(0.5, color=INK, ls=":", lw=0.8); b.set_xticks(range(4)); b.set_xticklabels([f"{p} px" for p in px]); b.set_ylim(0, 1.05)
b.set_ylabel("AUC"); b.set_title("Seven-generator detector, other image sources", fontsize=8.2); b.legend(frameon=False, fontsize=6.9, loc="upper right", ncol=2)
save(fig, "fig34_images")

# ---- Figure 5: combined --------------------------------------------------
c = data["combined"]
fig, ax = plt.subplots(figsize=(7.4, 1.65))
groups = [("MMFakeBench (macro-F1)", c["mmfakebench_macro_f1"]), ("NewsCLIPpings (accuracy)", c["newsclippings_acc"]), ("VERITE (accuracy)", c["verite_acc"])]
for j, (lab, col) in enumerate([("Pretrained baseline", GRAY), ("Fine-tuned", SLATE)]):
    xs = np.arange(3) + (j - 0.5) * 0.3; vals = [g[1][j] for g in groups]
    ax.bar(xs, vals, 0.3, color=col, label=lab)
    for x, v in zip(xs, vals): ax.text(x, v + 0.015, f"{v:.3f}", ha="center", fontsize=7)
ax.set_xticks(range(3)); ax.set_xticklabels([g[0] for g in groups]); ax.set_ylim(0, 0.72)
ax.legend(frameon=False, ncol=2, loc="upper right", fontsize=7.4, handlelength=1.1)
save(fig, "fig5_combined")
print("figures ok")
print(json.dumps({"text": {k: {m: round(v[1], 4) for m, v in d.items()} for k, d in text.items()}, "floor": floor, "agree": agree,
                  "fusion": {p: tc[p] for p in px}, "resnet": resnet, "te": {k: {p: v[p]["auc"] for p in px} for k, v in te.items()}, "comb": c}, indent=0)[:1800])
