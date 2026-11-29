#!/usr/bin/env python3
"""First-principles test sweep, part 2: math audit 2 (gates) tests.

T14 extended-range temperature refit (audit 2 item 2, tests Flag 4).
T15 split-half threshold transfer (audit 2 item 3, tests Flags 5 and 7).
T18 artifact self-consistency assertion (audit 2 item 6, tests Flag 6).
T19 EvidenceGate knob sweep on Arm W (audit 2 item 7).

Fit procedure re-implemented from fit_calib.py as read: apply_temp is
sigmoid(logit(p)/T); temperature by grid 0.05..5.00 step 0.01 then 60
rounds of thirds refinement inside [best-0.02, best+0.02]; threshold
the smallest tempered candidate maximising balanced accuracy.
Registered fit values are the .orig files' (the record the audit
scored); the working fit files were rewritten by a sibling fix.
"""
import json, math, random, sys
from pathlib import Path

V2 = Path.home() / "workspace/misinfo_run/v2_probe"
sys.path.insert(0, str(V2))
import audit_scorer as A

OUT = {}


def apply_temp(p, t):
    p = min(max(p, 1e-9), 1 - 1e-9)
    logit = math.log(p / (1 - p)) / t
    if logit >= 0:
        return 1 / (1 + math.exp(-logit))
    e = math.exp(logit)
    return e / (1 + e)


def nll(rows, t):
    # q clipped at 1e-12, the clipping fit_wiki_calib.py documents; at
    # the extended grid's extreme temperatures the tempered value
    # saturates to exactly 0 or 1 in floating point without it.
    tot = 0.0
    for p, y in rows:
        q = min(max(apply_temp(p, t), 1e-12), 1 - 1e-12)
        tot += -(y * math.log(q) + (1 - y) * math.log(1 - q))
    return tot / len(rows)


def fit_temp(rows):
    grid = [0.05 + 0.01 * i for i in range(496)]
    best = min(grid, key=lambda t: nll(rows, t))
    lo, hi = max(0.01, best - 0.02), best + 0.02
    for _ in range(60):
        m1 = lo + (hi - lo) / 3
        m2 = hi - (hi - lo) / 3
        if nll(rows, m1) < nll(rows, m2):
            hi = m2
        else:
            lo = m1
    return (lo + hi) / 2


def ba_at(rows, t, thr):
    """Balanced accuracy of the tempered rule (temper at t, call fake
    at >= thr) on rows of (raw p, y)."""
    tp = fn = tn = fp = 0
    for p, y in rows:
        call = apply_temp(p, t) >= thr
        if call and y == 1: tp += 1
        elif not call and y == 1: fn += 1
        elif not call and y == 0: tn += 1
        else: fp += 1
    return 0.5 * (tp / max(tp + fn, 1) + tn / max(tn + fp, 1))


def fit_threshold(rows, t):
    scored = sorted((apply_temp(p, t), y) for p, y in rows)
    cand = sorted({0.0, 1.0} | {s for s, _ in scored})
    best_t, best_ba = 0.5, -1.0
    for th in cand:
        tp = sum(1 for s, y in scored if s >= th and y == 1)
        fn = sum(1 for s, y in scored if s < th and y == 1)
        tn = sum(1 for s, y in scored if s < th and y == 0)
        fp = sum(1 for s, y in scored if s >= th and y == 0)
        ba = 0.5 * (tp / max(tp + fn, 1) + tn / max(tn + fp, 1))
        if ba > best_ba:
            best_ba, best_t = ba, th
    return best_t, best_ba


def load_calib(name):
    forms = {}
    for line in open(V2 / name):
        r = json.loads(line)
        if r.get("status") != "ok" or r.get("fake_probability") is None:
            continue
        form = r["arm"].replace("CALIB_", "")
        y = 1 if r["gold"] == "falsified" else 0
        forms.setdefault(form, []).append((r["fake_probability"], y))
    return forms


calibB = load_calib("preds_calib_stageb.jsonl")
calibW = load_calib("preds_calib_wiki.jsonl")
fitB = json.loads((V2 / "stageb_calib_fit.json.orig").read_text())
fitW = json.loads((V2 / "wiki_calib_fit.json.orig").read_text())
SETS = {("stageB", "pair_only"): (calibB["pair_only"], fitB),
        ("stageB", "evidence"): (calibB["evidence"], fitB),
        ("armW", "pair_only"): (calibW["pair_only"], fitW),
        ("armW", "evidence"): (calibW["evidence"], fitW)}

# ---------------------------------------------------------------- T14
# Extended-range refit: log-spaced grid 0.005..50. Wall claim per form
# HOLDS if the extended argmin is not the stored T reproduced as an
# interior optimum: it sits beyond the original wall in Flag 4's
# direction, or no interior optimum exists in range (NLL still
# falling at an edge).
t14 = {}
for (stage, form), (rows, fit) in SETS.items():
    stored_T = fit["temperature"][form]
    grid = [0.005 * (10000 ** (k / 199)) for k in range(200)]  # 0.005..50
    vals = [(nll(rows, t), t) for t in grid]
    best_nll, best_t = min(vals)
    at_lo = vals[0][0]
    at_hi = vals[-1][0]
    interior = grid[0] < best_t < grid[-1]
    still_falling_at_50 = at_hi <= min(v[0] for v in vals[:-5]) and best_t >= grid[-6]
    still_falling_at_floor = at_lo <= min(v[0] for v in vals[5:]) and best_t <= grid[5]
    wall_holds = (not interior) or abs(best_t - stored_T) > 0.02 or still_falling_at_50 or still_falling_at_floor
    t14[f"{stage}_{form}"] = {
        "n": len(rows), "stored_T": stored_T,
        "extended_argmin_T": round(best_t, 4), "extended_argmin_nll": round(best_nll, 4),
        "nll_at_stored_T": round(nll(rows, stored_T), 4),
        "nll_at_0.005": round(at_lo, 4), "nll_at_50": round(at_hi, 4),
        "interior_optimum_in_range": bool(interior and not still_falling_at_50 and not still_falling_at_floor),
        "wall_claim_holds": bool(wall_holds)}
OUT["T14_extended_range_refit"] = t14

# ---------------------------------------------------------------- T15
# Split-half threshold transfer, both directions, seed 20261122 split.
# A form's fitted threshold has an operating point if the fitted rule
# (as specified) beats the plain 0.5 rule on the held half in BOTH
# directions.
t15 = {}
for (stage, form), (rows, fit) in SETS.items():
    idx = list(range(len(rows)))
    random.Random(20261122).shuffle(idx)
    half = len(idx) // 2
    halves = [[rows[i] for i in idx[:half]], [rows[i] for i in idx[half:]]]
    dirs = []
    for a in (0, 1):
        train, held = halves[a], halves[1 - a]
        T = fit_temp(train)
        thr, ba_in = fit_threshold(train, T)
        ba_fit_held = ba_at(held, T, thr)
        ba_plain_held = ba_at(held, 1.0, 0.5)
        dirs.append({"fit_T": round(T, 4), "fit_thr": round(thr, 4),
                     "ba_in_sample": round(ba_in, 4),
                     "ba_fitted_held": round(ba_fit_held, 4),
                     "ba_plain_held": round(ba_plain_held, 4),
                     "fitted_beats_plain": ba_fit_held > ba_plain_held})
    t15[f"{stage}_{form}"] = {
        "n_per_half": [len(halves[0]), len(halves[1])],
        "directions": dirs,
        "operating_point_holds": all(d["fitted_beats_plain"] for d in dirs)}
OUT["T15_split_half_threshold_transfer"] = t15

# ---------------------------------------------------------------- T18
# Artifact self-consistency: balanced accuracy recomputed from the
# stored (rounded) fit values must equal the reported one.
t18 = {}
for (stage, form), (rows, fit) in SETS.items():
    stored_T = fit["temperature"][form]
    stored_thr = fit["threshold"][form]
    reported = fit["bal_acc_at_threshold"][form]
    recomputed = ba_at(rows, stored_T, stored_thr)
    t18[f"{stage}_{form}"] = {"stored_T": stored_T, "stored_thr": stored_thr,
                              "reported_ba": reported,
                              "recomputed_ba_from_stored_values": round(recomputed, 4),
                              "matches": abs(recomputed - reported) < 1e-9}
OUT["T18_artifact_self_consistency"] = t18

# ---------------------------------------------------------------- T19
# EvidenceGate knob sweep on Arm W: fire(i) = P0 top-2 margin < knob OR
# P0 uncertain. Uncertain under the fitted accounting (THR_W as
# applied, score_wiki's primary view). Working range condition, set
# before computing: fire count at knob 0.50 minus fire count at knob
# 0.05 is at least 30 items.
WI = A.load_preds("preds_wiki_300.jsonl")
order = [json.loads(l)["id"] for l in open(V2 / "probe_items.jsonl")]
items = [i for i in order if i in WI["P0"]]
p0 = WI["P0"]
margins = {}
unc_fitted = {}
unc_plain = {}
for i in items:
    probs = p0[i]["probabilities"]
    top2 = sorted(probs.values(), reverse=True)
    margins[i] = (top2[0] - top2[1]) if len(top2) > 1 else 1.0
    _, unc_fitted[i] = A.verdict(p0[i], (0.5849, 0.2981))
    _, unc_plain[i] = A.verdict(p0[i], (0.5, 0.5))
knobs = [0.0, 0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.40, 0.45, 0.50]
sweep = {}
for k in knobs:
    sweep[str(k)] = {
        "fired_fitted_uncertain_leg": sum(1 for i in items if margins[i] < k or unc_fitted[i]),
        "fired_plain_uncertain_leg": sum(1 for i in items if margins[i] < k or unc_plain[i]),
        "margin_leg_only": sum(1 for i in items if margins[i] < k)}
ms = sorted(margins.values())
OUT["T19_armW_knob_sweep"] = {
    "margin_median": ms[len(ms) // 2], "margin_max": ms[-1],
    "n_margin_under_0.013": sum(1 for m in ms if m < 0.013),
    "sweep": sweep,
    "fire_0.50_minus_0.05_fitted": sweep["0.5"]["fired_fitted_uncertain_leg"] - sweep["0.05"]["fired_fitted_uncertain_leg"],
    "working_range_holds": (sweep["0.5"]["fired_fitted_uncertain_leg"] - sweep["0.05"]["fired_fitted_uncertain_leg"]) >= 30,
    "note": "Delivered-risk half untestable at desk: no gated mode is stored for Arm W (wiki_results.json carries per-arm accounting only)."}

print(json.dumps(OUT, indent=1))
Path(__file__).with_name("sweep_audit2_out.json").write_text(json.dumps(OUT, indent=1))
