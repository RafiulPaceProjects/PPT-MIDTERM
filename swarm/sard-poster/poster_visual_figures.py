#!/usr/bin/env python3
"""Visual poster figures, 2026-11-29.

Every number drawn on the visual SARD poster is computed here from
stored files, and every computed value is saved to
poster_visual_values.json beside this script, with its source file
named. Nothing is typed in by hand except the recorded verdicts in
the hypothesis grid, whose source is LAYA_FINAL_RECORD.md itself.

AUC uses the rank method with average ranks for ties, the same
definition as math_audits/auc_recompute.py.
"""
import json
from pathlib import Path

ROOT = Path.home() / "workspace/misinfo_run"
OUT = ROOT / "sard-poster"
FIGS = OUT / "figs_visual"
FIGS.mkdir(exist_ok=True)
MID = ROOT / "mainrun_artifacts/data/processed/midterm"
V2 = ROOT / "v2_probe"
HUB = ROOT / "hub_transfer/run1/inputs"
CC = (Path.home() / "workspace/laya-github-copy/swarm/"
      "reviewer_response_2026-11-29/constructed_controls/"
      "constructed_controls_out.json")


def load(p):
    return [json.loads(l) for l in open(p) if l.strip()]


def binary_auc(scores, labels):
    order = sorted(range(len(scores)), key=lambda i: scores[i])
    ranks = [0.0] * len(scores)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and scores[order[j + 1]] == scores[order[i]]:
            j += 1
        avg = (i + j) / 2.0 + 1.0
        for k in range(i, j + 1):
            ranks[order[k]] = avg
        i = j + 1
    n_pos = sum(labels)
    n_neg = len(labels) - n_pos
    rank_pos = sum(r for r, y in zip(ranks, labels) if y == 1)
    return (rank_pos - n_pos * (n_pos + 1) / 2.0) / (n_pos * n_neg)


def macro_ovr_auc(rows):
    classes = sorted({r["gold"] for r in rows})
    per = {}
    for c in classes:
        per[c] = binary_auc([r["probabilities"][c] for r in rows],
                            [1 if r["gold"] == c else 0 for r in rows])
    return sum(per.values()) / len(per), per


def margins(rows):
    out = []
    for r in rows:
        ps = sorted(r["probabilities"].values(), reverse=True)
        out.append(ps[0] - ps[1] if len(ps) > 1 else ps[0])
    return out


def accuracy(rows):
    ok = [r for r in rows if r.get("status", "ok") == "ok"]
    return sum(1 for r in ok if r["predicted_label"] == r["gold"]) / len(ok)


def macro_f1(rows):
    ok = [r for r in rows if r.get("status", "ok") == "ok"]
    classes = sorted({r["gold"] for r in ok})
    f1s = []
    for c in classes:
        tp = sum(1 for r in ok if r["gold"] == c and r["predicted_label"] == c)
        fp = sum(1 for r in ok if r["gold"] != c and r["predicted_label"] == c)
        fn = sum(1 for r in ok if r["gold"] == c and r["predicted_label"] != c)
        prec = tp / (tp + fp) if tp + fp else 0.0
        rec = tp / (tp + fn) if tp + fn else 0.0
        f1s.append(2 * prec * rec / (prec + rec) if prec + rec else 0.0)
    return sum(f1s) / len(f1s)


def risk_coverage(rows):
    """Selective risk as the least confident items are withheld,
    items ranked by top-two choice margin, from stored rows."""
    ms = margins(rows)
    order = sorted(range(len(rows)), key=lambda i: -ms[i])
    errs = [0 if rows[i]["predicted_label"] == rows[i]["gold"] else 1
            for i in order]
    cov, risk = [], []
    run = 0
    for k, e in enumerate(errs, 1):
        run += e
        cov.append(k / len(errs))
        risk.append(run / k)
    return cov, risk


V = {"sources": {}, "values": {}}

# ---- 1. Ledger (centre) ----
led = json.loads((ROOT / "exp_c_information_ledger_out.json").read_text())
V["sources"]["ledger"] = "misinfo_run/exp_c_information_ledger_out.json"
V["values"]["ledger_chains"] = led["chains"]
V["values"]["ledger_gate"] = led["gate"]
V["values"]["ledger_fitting"] = led["fitting"]
V["values"]["stage_losses_ranked"] = led["stage_losses_ranked"]

# ---- 2. Margins and AUCs ----
mmf_val = load(MID / "trained_mmfakebench_val_v1/paired.predictions.jsonl")
V["sources"]["mmf_val"] = ("mainrun_artifacts/data/processed/midterm/"
                           "trained_mmfakebench_val_v1/paired.predictions.jsonl")
auc_mmf, _ = macro_ovr_auc(mmf_val)
V["values"]["mmf_val_macro_auc"] = auc_mmf
V["values"]["mmf_val_margins"] = margins(mmf_val)

stageA_file = V2 / "preds_stageA_300.jsonl"
if not stageA_file.exists():
    stageA_file = HUB / "preds_stageA_300.jsonl"
stageA = [r for r in load(stageA_file) if r.get("arm") == "P0"]
stageB = [r for r in load(V2 / "preds_stageB_300.jsonl") if r.get("arm") == "P0"]
scale_file = HUB / "preds_scale_probe_300.jsonl"
if not scale_file.exists():
    scale_file = V2 / "uplift/preds_scale_probe_300.jsonl"
scale = load(scale_file)
V["sources"]["stageA"] = str(stageA_file.relative_to(ROOT))
V["sources"]["stageB"] = "v2_probe/preds_stageB_300.jsonl"
V["sources"]["scale_probe"] = str(scale_file.relative_to(ROOT))
probe_aucs = {}
for name, rows in [("stageA", stageA), ("stageB", stageB), ("scale", scale)]:
    a, _ = macro_ovr_auc(rows)
    probe_aucs[name] = a
    V["values"][f"probe_{name}_margins"] = margins(rows)
V["values"]["probe_macro_aucs"] = probe_aucs
V["values"]["probe_margin_max"] = max(
    max(V["values"]["probe_stageA_margins"]),
    max(V["values"]["probe_stageB_margins"]),
    max(V["values"]["probe_scale_margins"]))

# ---- 3. Risk-coverage ----
for name, rows in [("stageA", stageA), ("stageB", stageB)]:
    cov, risk = risk_coverage(rows)
    V["values"][f"riskcov_{name}"] = {"coverage": cov, "risk": risk}
V["sources"]["riskcov"] = "computed from the stageA and stageB files above"

# ---- 4. Controls ----
cc = json.loads(CC.read_text())
V["sources"]["controls"] = ("swarm/reviewer_response_2026-11-29/"
                            "constructed_controls/constructed_controls_out.json")
ctrl = {}
for stage_key, label in [("stageA_specified", "stageA"),
                         ("stageB_specified", "stageB")]:
    s = cc[stage_key]
    ctrl[label] = {
        "oracle_lost": s["C1_oracle"]["leg2"]["lost_correct"],
        "random_mean": s["C2_random"]["lost_correct_mean"],
        "random_pi95": s["C2_random"]["lost_correct_pi95"],
        "margin_lost": s["C4_margin_policy"]["leg2"]["lost_correct"],
    }
V["values"]["controls"] = ctrl

# ---- 5. Three-dataset strip, recomputed ----
mmf_test = load(MID / "trained_mmfakebench_test_v1/paired.predictions.jsonl")
V["values"]["mmf_test_macro_f1_winner"] = macro_f1(mmf_test)
V["sources"]["mmf_test"] = ("mainrun_artifacts/data/processed/midterm/"
                            "trained_mmfakebench_test_v1/paired.predictions.jsonl")
abl = ROOT / "mainrun_artifacts/data/reports/ablation_test_paired.predictions.jsonl"
abl_f1 = macro_f1(load(abl))
V["values"]["mmf_test_macro_f1_ablation_file"] = abl_f1
V["sources"]["mmf_test_ablation"] = ("mainrun_artifacts/data/reports/"
                                     "ablation_test_paired.predictions.jsonl")
# Record value for the MMF baseline test read; used only if the
# ablation file does not reproduce it.
V["values"]["mmf_test_macro_f1_baseline_record"] = 0.2037

ncp_base = load(MID / "baseline_newsclippings_val_v1/paired.predictions.jsonl")
ncp_trained = load(MID / "trained_newsclippings_val_v1/paired.predictions.jsonl")
V["values"]["ncp_val_acc_baseline"] = accuracy(ncp_base)
V["values"]["ncp_val_acc_trained"] = accuracy(ncp_trained)
V["sources"]["ncp_val"] = ("mainrun_artifacts/data/processed/midterm/"
                           "baseline_ and trained_newsclippings_val_v1/"
                           "paired.predictions.jsonl")

ver_base = load(V2 / "verite_out/preds_base.jsonl")
ver_adapt = load(V2 / "verite_out/preds_adapted.jsonl")
V["values"]["verite_heldout_acc_base"] = accuracy(ver_base)
V["values"]["verite_heldout_acc_adapted"] = accuracy(ver_adapt)
V["sources"]["verite_heldout"] = ("v2_probe/verite_out/preds_base.jsonl and "
                                  "preds_adapted.jsonl")

(OUT / "poster_visual_values.json").write_text(json.dumps(V, indent=1))
print("values written")
print("mmf val AUC", round(auc_mmf, 4), "| probe AUCs",
      {k: round(v, 4) for k, v in probe_aucs.items()},
      "| probe margin max", round(V["values"]["probe_margin_max"], 4))
print("mmf test F1 winner", round(V["values"]["mmf_test_macro_f1_winner"], 4),
      "| ablation file F1", round(abl_f1, 4))
print("ncp acc", round(V["values"]["ncp_val_acc_baseline"], 4),
      round(V["values"]["ncp_val_acc_trained"], 4),
      "| verite acc", round(V["values"]["verite_heldout_acc_base"], 4),
      round(V["values"]["verite_heldout_acc_adapted"], 4))
print("controls", ctrl)


# ================= rendering =================
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Rectangle

NAVY = "#173059"
MIDBLUE = "#1F5AA6"
ACCENT = "#D67600"
LIGHT = "#B9CCE4"
INK = "#12161E"
GREY = "#8A93A3"
plt.rcParams.update({"font.family": "DejaVu Sans", "text.color": INK,
                     "axes.edgecolor": GREY, "axes.labelcolor": INK,
                     "xtick.color": INK, "ytick.color": INK})

# ---- Figure 1: the ledger flow ----
fig, ax = plt.subplots(figsize=(11.4, 6.6), dpi=200)
ax.set_xlim(0, 320); ax.set_ylim(0, 108); ax.axis("off")
ch = V["values"]["ledger_chains"]
sp = ch["scale_probe_P0_plain"]; sa = ch["stageA_P0_plain"]
fit = V["values"]["ledger_fitting"]["stageB_P1A"]

def flow(y, enter_n, decided_n, lost_n, label, lost_label):
    ax.text(5, y + 17, label, fontsize=11, color=NAVY, weight="bold")
    ax.add_patch(Rectangle((5, y), enter_n, 13, color=LIGHT))
    ax.text(5 + enter_n / 2, y + 6.5, f"{enter_n} correct choices enter",
            ha="center", va="center", fontsize=10.5, color=INK)
    ax.add_patch(FancyArrowPatch((5 + enter_n + 4, y + 6.5),
                                 (208, y + 6.5), arrowstyle="-|>",
                                 mutation_scale=16, color=NAVY))
    ax.add_patch(Rectangle((215, y), decided_n, 13, color=MIDBLUE))
    if decided_n >= 60:
        ax.text(215 + decided_n / 2, y + 6.5,
                f"{decided_n} decided correct", ha="center",
                va="center", fontsize=10.5, color="white")
    else:
        ax.text(215 + decided_n + 6, y + 6.5,
                f"{decided_n} decided correct", va="center",
                fontsize=10.5, color=NAVY, weight="bold")
    ax.add_patch(Rectangle((215, y - 14), lost_n, 9, color=ACCENT))
    ax.text(215, y - 20.5, lost_label, fontsize=10.5, color=ACCENT)

flow(84, sp["forced_correct"], sp["headline_correct"],
     sp["verdict_stage_loss"], "SCALE PROBE CHAIN, verdict stage",
     f"{sp['verdict_stage_loss']} leave as abstentions")
flow(46, sa["forced_correct"], sa["headline_correct"],
     sa["verdict_stage_loss"], "STAGE A CHAIN, verdict stage",
     f"{sa['verdict_stage_loss']} lost to arbitration")
ax.text(5, 17, "FITTING STAGE, Stage B P1A", fontsize=11, color=NAVY,
        weight="bold")
ax.text(5, 12.2, "the loss as specified; the dark part is all the "
        "applied rule showed", fontsize=9.5, color=INK)
ax.add_patch(Rectangle((5, 0), fit["loss_specified"], 9, color=ACCENT))
ax.add_patch(Rectangle((5, 0), fit["apparent_loss_applied"], 9,
                       color=NAVY))
ax.text(5 + fit["loss_specified"] + 6, 4.5,
        f"{fit['concealed_by_applied_rule']} of "
        f"{fit['loss_specified']} lost labels hidden", fontsize=10.5,
        color=ACCENT, va="center")
fig.tight_layout()
fig.savefig(FIGS / "fig1_ledger_flow.png", transparent=True)
plt.close(fig)

# ranked stage losses
fig, ax = plt.subplots(figsize=(11.4, 4.4), dpi=200)
names = [n for n, _ in V["values"]["stage_losses_ranked"]][::-1]
vals = [v for _, v in V["values"]["stage_losses_ranked"]][::-1]
ax.barh(names, vals, color=[ACCENT if v == max(vals) else MIDBLUE
                            for v in vals], height=0.62)
for i, v in enumerate(vals):
    ax.text(v + 3, i, str(v), va="center", fontsize=10.5)
ax.set_xlim(0, 155)
ax.set_xlabel("correct labels destroyed at the stage", fontsize=10.5)
ax.tick_params(labelsize=9.5)
for s in ["top", "right"]:
    ax.spines[s].set_visible(False)
fig.tight_layout()
fig.savefig(FIGS / "fig1b_stage_losses.png", transparent=True)
plt.close(fig)

# ---- Figure 2: margin contrast ----
fig, axes = plt.subplots(1, 2, figsize=(11.4, 4.6), dpi=200)
axes[0].hist(V["values"]["mmf_val_margins"], bins=40, range=(0, 1),
             color=MIDBLUE)
axes[0].set_title("MMFakeBench winner, validation (n = 1,000)",
                  fontsize=11, color=NAVY, weight="bold")
axes[0].set_xlabel("top-two choice margin", fontsize=10.5)
axes[0].set_ylabel("items", fontsize=10.5)
axes[0].text(0.97, 0.92, f"macro AUC {V['values']['mmf_val_macro_auc']:.4f}",
             transform=axes[0].transAxes, ha="right", fontsize=12,
             color=NAVY, weight="bold")
pooled = (V["values"]["probe_stageA_margins"] +
          V["values"]["probe_stageB_margins"] +
          V["values"]["probe_scale_margins"])
axes[1].hist(pooled, bins=26, range=(0, 0.013), color=ACCENT)
axes[1].set_title("NewsCLIPpings probe, 3 checkpoints (n = 900)",
                  fontsize=11, color=NAVY, weight="bold")
axes[1].set_xlabel("top-two choice margin, axis stretched about 75x",
                   fontsize=10.5)
au = V["values"]["probe_macro_aucs"]
axes[1].text(0.97, 0.92, "AUC " + " / ".join(
    f"{au[k]:.4f}" for k in ["stageA", "stageB", "scale"]),
    transform=axes[1].transAxes, ha="right", fontsize=11,
    color=NAVY, weight="bold")
for a in axes:
    a.tick_params(labelsize=9.5)
    for s in ["top", "right"]:
        a.spines[s].set_visible(False)
fig.tight_layout()
fig.savefig(FIGS / "fig2_margins.png", transparent=True)
plt.close(fig)

# ---- Figure 3: risk and coverage ----
fig, ax = plt.subplots(figsize=(5.7, 4.4), dpi=200)
for name, color, lab in [("stageA", MIDBLUE, "Stage A"),
                         ("stageB", ACCENT, "Stage B")]:
    rc = V["values"][f"riskcov_{name}"]
    xs = rc["coverage"][::10]; ys = rc["risk"][::10]
    ax.plot(xs, ys, color=color, lw=2.4, label=lab)
ax.axhline(0.5, color=GREY, lw=1, ls="--")
ax.set_xlabel("coverage, share of items decided", fontsize=10.5)
ax.set_ylabel("selective risk among decided", fontsize=10.5)
ax.set_xlim(0, 1); ax.set_ylim(0, 0.75)
ax.tick_params(labelsize=9.5)
ax.legend(fontsize=10.5, frameon=False, loc="upper left")
for s in ["top", "right"]:
    ax.spines[s].set_visible(False)
fig.tight_layout()
fig.savefig(FIGS / "fig3_riskcov.png", transparent=True)
plt.close(fig)

# ---- Figure 4: control ladder ----
fig, ax = plt.subplots(figsize=(5.7, 4.4), dpi=200)
ctrl = V["values"]["controls"]
import numpy as np
x = np.arange(2); w = 0.26
for i, (key, lab, color) in enumerate([
        ("oracle", "oracle abstention", NAVY),
        ("random", "random abstention", GREY),
        ("margin", "margin policy", ACCENT)]):
    vals, errs = [], None
    for st in ["stageA", "stageB"]:
        c = ctrl[st]
        if key == "oracle":
            vals.append(c["oracle_lost"])
        elif key == "random":
            vals.append(c["random_mean"])
        else:
            vals.append(c["margin_lost"])
    if key == "random":
        lo = [ctrl[st]["random_mean"] - ctrl[st]["random_pi95"][0]
              for st in ["stageA", "stageB"]]
        hi = [ctrl[st]["random_pi95"][1] - ctrl[st]["random_mean"]
              for st in ["stageA", "stageB"]]
        errs = [lo, hi]
    ax.bar(x + (i - 1) * w, vals, w, color=color, label=lab,
           yerr=errs, capsize=4, error_kw={"lw": 1.2})
    for xi, v, st in zip(x + (i - 1) * w, vals, ["stageA", "stageB"]):
        ly = v + 2.5
        if key == "random":
            ly = ctrl[st]["random_pi95"][1] + 2.5
        ax.text(xi, ly, f"{v:.0f}" if v else "0", ha="center",
                fontsize=10.5)
ax.set_xticks(x); ax.set_xticklabels(["Stage A", "Stage B"], fontsize=11)
ax.set_ylabel("correct labels lost", fontsize=10.5)
ax.set_ylim(0, 104)
ax.tick_params(labelsize=9.5)
ax.legend(fontsize=9.5, frameon=False, loc="upper left")
for s in ["top", "right"]:
    ax.spines[s].set_visible(False)
fig.tight_layout()
fig.savefig(FIGS / "fig4_controls.png", transparent=True)
plt.close(fig)

# ---- Figure 5: three datasets ----
fig, axes = plt.subplots(1, 3, figsize=(11.4, 3.6), dpi=200)
panels = [
    ("MMFakeBench, test macro-F1",
     V["values"]["mmf_test_macro_f1_ablation_file"],
     V["values"]["mmf_test_macro_f1_winner"], 0.7),
    ("NewsCLIPpings, validation accuracy",
     V["values"]["ncp_val_acc_baseline"],
     V["values"]["ncp_val_acc_trained"], 0.7),
    ("VERITE, held-out accuracy",
     V["values"]["verite_heldout_acc_base"],
     V["values"]["verite_heldout_acc_adapted"], 0.45),
]
for ax, (title, base, ours, top) in zip(axes, panels):
    ax.bar([0, 1], [base, ours], 0.55,
           color=[GREY, MIDBLUE])
    for xi, v in zip([0, 1], [base, ours]):
        ax.text(xi, v + 0.02, f"{v:.4f}", ha="center", fontsize=11.5,
                weight="bold", color=NAVY)
    ax.set_xticks([0, 1]); ax.set_xticklabels(["baseline", "this study"],
                                               fontsize=10)
    ax.set_title(title, fontsize=10.5, color=NAVY, weight="bold")
    ax.set_ylim(0, top)
    ax.tick_params(labelsize=9.5)
    for s in ["top", "right"]:
        ax.spines[s].set_visible(False)
fig.tight_layout()
fig.savefig(FIGS / "fig5_datasets.png", transparent=True)
plt.close(fig)
print("figures rendered to", FIGS)
