#!/usr/bin/env python3
"""Fix 4 battery: the map's named desk tests, run 2026-11-29.

T1 (failure 5.3): drill intervals rerun at 10,000 resamples, one
   continuing stream, from the stored captures; verdict sides compared
   with the recorded 2,000-resample screen and Phase 3 eval outputs.
T2 (failure 5.8): phi and effective votes under a within-marginal
   permutation null, beside the recorded values.
T3 (failure 6.2): temperature refit on a log-spaced grid 0.005 to 50
   for both calib files, all four forms.
T4 (failure 6.3): split-half threshold transfer on the Stage B calib
   slice, fitted rule against the plain 0.5 rule on held halves.
T5 (failure 6.5): balanced accuracy recomputed from the stored
   (original, pre-adoption) fit files against their reported values.
T6 (failure 7.5): EvidenceGate knob sweep extended to Arm W.
T7 (failure 7.8): the race's detection limit from stored scale-probe
   predictions (286 failures against 14 decided-correct).
"""
import importlib.util
import json
import math
import random
import sys
from pathlib import Path

HOME = Path.home()
V2 = HOME / "workspace/misinfo_run/v2_probe"
OUT = {}

def load_jsonl(p):
    return [json.loads(l) for l in open(p) if l.strip()]

def sigmoid(x):
    return 0.5 * (1 + math.tanh(x / 2))

def apply_temp(p, t):
    p = min(max(p, 1e-9), 1 - 1e-9)
    return sigmoid(math.log(p / (1 - p)) / t)

# ---------------------------------------------------------------- T1
sys.path.insert(0, str(V2))
spec = importlib.util.spec_from_file_location("drill", V2 / "drill_score2.py")
drill = importlib.util.module_from_spec(spec)
spec.loader.exec_module(drill)
sys.modules["drill"] = drill
ORIG_CI = drill.paired_delta_ci

class Args: pass

def run_screen(ds, capture, patch=None):
    drill.paired_delta_ci = patch if patch is not None else ORIG_CI
    a = Args(); a.capture = str(capture); a.dataset = ds
    a.out = "/tmp/screen_out.json"
    import io, contextlib
    with contextlib.redirect_stdout(io.StringIO()):
        drill.screen(a)
    return json.loads(Path(a.out).read_text())

def side(ci):
    lo, hi = ci
    if lo > 0: return "excludes_zero_positive"
    if hi < 0: return "excludes_zero_negative"
    return "includes_zero"

def screen_verdicts(res):
    v = {k: side(res["variants"][k]["view_T1_tau0.5"]["delta_ci95"]) for k in res["variants"]}
    return v, res["deployed_phase1"]["form"]

t1 = {}
for ds in ("ncp", "verite", "mmf"):
    folder = V2 / "runs/noul_drilldown" / ds
    recorded = json.loads((folder / "screen_result.json").read_text())
    cands = [p for p in sorted(folder.glob("capture_*.jsonl"))
             if sum(1 for r in load_jsonl(p) if r.get("status") == "ok") == recorded["n"]]
    src = None
    for c in cands:
        try:
            got = run_screen(ds, c)
        except Exception:
            continue
        if set(got["variants"]) != set(recorded["variants"]):
            continue
        if all(abs(got["variants"][k]["view_T1_tau0.5"]["delta_vs_W0"]
                   - recorded["variants"][k]["view_T1_tau0.5"]["delta_vs_W0"]) < 1e-12
               for k in recorded["variants"]):
            src = c
            orig = got
            break
    assert src is not None, ds
    # confirm the original 2,000-resample CIs reproduce on the identified capture
    ci_match = all(orig["variants"][k]["view_T1_tau0.5"]["delta_ci95"]
                   == recorded["variants"][k]["view_T1_tau0.5"]["delta_ci95"]
                   for k in recorded["variants"])
    stream = random.Random(20261122)
    def ci10k(calls_a, calls_b, ys, n_res=10000):
        n = len(ys)
        da = [1 if c == y else 0 for c, y in zip(calls_a, ys)]
        db = [1 if c == y else 0 for c, y in zip(calls_b, ys)]
        point = sum(da) / n - sum(db) / n
        deltas = []
        for _ in range(n_res):
            idx = [stream.randrange(n) for _ in range(n)]
            deltas.append(sum(da[i] for i in idx) / n - sum(db[i] for i in idx) / n)
        deltas.sort()
        return point, [deltas[int(0.025 * n_res)], deltas[int(0.975 * n_res)]]
    rerun = run_screen(ds, src, patch=ci10k)
    rv, rd = screen_verdicts(recorded)
    nv, nd = screen_verdicts(rerun)
    t1[ds] = {"capture": src.name, "original_ci_reproduced": ci_match,
              "recorded_sides": rv, "rerun10k_sides": nv,
              "sides_unchanged": rv == nv,
              "recorded_deployed": rd, "rerun10k_deployed": nd}
    drill.paired_delta_ci = ORIG_CI

# Phase 3 eval delta at 10k
folder = V2 / "runs/noul_drilldown/ncp"
recorded_eval = json.loads((folder / "phase3_noul_eval.json").read_text())
stream = random.Random(20261122)
def ci10k_eval(calls_a, calls_b, ys, n_res=10000):
    n = len(ys)
    da = [1 if c == y else 0 for c, y in zip(calls_a, ys)]
    db = [1 if c == y else 0 for c, y in zip(calls_b, ys)]
    point = sum(da) / n - sum(db) / n
    deltas = []
    for _ in range(n_res):
        idx = [stream.randrange(n) for _ in range(n)]
        deltas.append(sum(da[i] for i in idx) / n - sum(db[i] for i in idx) / n)
    deltas.sort()
    return point, [deltas[int(0.025 * n_res)], deltas[int(0.975 * n_res)]]
drill.paired_delta_ci = ci10k_eval
a = Args(); a.capture = str(folder / "capture_probe_B.jsonl"); a.dataset = "ncp"
a.frozen = str(folder / "frozen_phase3.json"); a.baseline_noul = str(folder / "preds_probe_B.jsonl")
a.out = "/tmp/eval_out.json"
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    drill.evalmode(a)
ev = json.loads(Path(a.out).read_text())
t1["phase3_eval"] = {
    "recorded_delta": recorded_eval["vs_baseline_noul_at_0.5"]["delta"],
    "rerun10k_delta": ev["vs_baseline_noul_at_0.5"]["delta"],
    "recorded_ci": recorded_eval["vs_baseline_noul_at_0.5"]["delta_ci95"],
    "rerun10k_ci": ev["vs_baseline_noul_at_0.5"]["delta_ci95"],
    "side_unchanged": side(recorded_eval["vs_baseline_noul_at_0.5"]["delta_ci95"])
                      == side(ev["vs_baseline_noul_at_0.5"]["delta_ci95"]),
}
OUT["T1_drill_intervals_10k"] = t1

# ---------------------------------------------------------------- T2
def phi_eff(calls_a, calls_b):
    n = len(calls_a)
    ma, mb = sum(calls_a) / n, sum(calls_b) / n
    cov = sum((x - ma) * (y - mb) for x, y in zip(calls_a, calls_b)) / n
    va = sum((x - ma) ** 2 for x in calls_a) / n
    vb = sum((y - mb) ** 2 for y in calls_b) / n
    if va == 0 or vb == 0:
        return None, None
    phi = cov / math.sqrt(va * vb)
    return phi, 2 / (1 + phi)

def arm_calls(rows_by_id, items):
    ch, sc = [], []
    for i in items:
        r = rows_by_id[i]
        ch.append(1 if r["predicted_label"] == "falsified" else 0)
        sc.append(1 if (r.get("fake_probability") is not None and r["fake_probability"] >= 0.5) else 0)
    return ch, sc

def load_arms(p):
    by = {}
    for r in load_jsonl(p):
        if r["arm"] != "TIER1":
            by.setdefault(r["arm"], {})[r["id"]] = r
    return by

order = [json.loads(l)["id"] for l in open(V2 / "probe_items.jsonl")]
t2 = {}
for name, path, arm, recorded_eff in (
        ("scale_probe_P0", V2 / "uplift/preds_scale_probe_300.jsonl", "P0", 1.953),
        ("stageA_P1A", V2 / "preds_stageA_300.jsonl", "P1A", 1.448)):
    arms = load_arms(path)
    items = [i for i in order if i in arms[arm]]
    ch, sc = arm_calls(arms[arm], items)
    phi, eff = phi_eff(ch, sc)
    rng = random.Random(20261122)
    null_effs = []
    for _ in range(2000):
        perm = sc[:]
        rng.shuffle(perm)
        _, e = phi_eff(ch, perm)
        if e is not None:
            null_effs.append(e)
    null_effs.sort()
    t2[name] = {"n": len(items), "phi": phi, "effective_votes": eff,
                "recorded_effective": recorded_eff,
                "null_mean_effective": sum(null_effs) / len(null_effs),
                "null_p95_effective": null_effs[int(0.95 * len(null_effs))],
                "pairing_part": eff - sum(null_effs) / len(null_effs)}
OUT["T2_phi_permutation_null"] = t2

# ---------------------------------------------------------------- T3/T4/T5
sys.path.insert(0, str(V2))
import fit_calib as FC

def calib_forms(p):
    forms = {}
    for r in load_jsonl(p):
        if r.get("status") != "ok" or r.get("fake_probability") is None:
            continue
        form = r["arm"].replace("CALIB_", "")
        y = 1 if r["gold"] == "falsified" else 0
        forms.setdefault(form, []).append((r["fake_probability"], y))
    return forms

def nll(rows, t):
    tot = 0.0
    for p, y in rows:
        q = min(max(apply_temp(p, t), 1e-12), 1 - 1e-12)
        tot += -(y * math.log(q) + (1 - y) * math.log(1 - q))
    return tot / len(rows)

t3 = {}
for label, preds, origfit in (
        ("stageB", V2 / "preds_calib_stageb.jsonl", V2 / "stageb_calib_fit.json.orig"),
        ("armW", V2 / "preds_calib_wiki.jsonl", V2 / "wiki_calib_fit.json.orig")):
    forms = calib_forms(preds)
    orig = json.loads(origfit.read_text())
    t3[label] = {}
    for form, rows in forms.items():
        grid = [0.005 * (10000 ** (i / 199)) for i in range(200)]  # 0.005..50 log-spaced
        vals = [(nll(rows, t), t) for t in grid]
        best_nll, best_t = min(vals)
        interior = grid.index(best_t) not in (0, len(grid) - 1)
        t3[label][form] = {
            "n": len(rows), "extended_best_T": best_t, "extended_best_nll": best_nll,
            "interior_on_extended_grid": interior,
            "nll_at_stored_T": nll(rows, orig["temperature"][form]),
            "stored_T": orig["temperature"][form],
            "nll_at_T50": nll(rows, 50.0), "nll_at_T0.02": nll(rows, 0.02),
        }
OUT["T3_extended_temperature_refit"] = t3

# T4: split-half transfer, Stage B slice, both forms, both directions
t4 = {}
forms_b = calib_forms(V2 / "preds_calib_stageb.jsonl")
for form, rows in forms_b.items():
    idx = list(range(len(rows)))
    random.Random(20261122).shuffle(idx)
    half = len(rows) // 2
    res = {}
    for tag, tri, tei in (("half1_to_half2", idx[:half], idx[half:]),
                          ("half2_to_half1", idx[half:], idx[:half])):
        tr_rows = [rows[i] for i in tri]
        te_rows = [rows[i] for i in tei]
        T = FC.fit_temp(tr_rows)
        thr, ba_in = FC.fit_threshold(tr_rows, T)
        def bal_acc(rs, T_, thr_):
            tp = sum(1 for p, y in rs if apply_temp(p, T_) >= thr_ and y == 1)
            fn = sum(1 for p, y in rs if apply_temp(p, T_) < thr_ and y == 1)
            tn = sum(1 for p, y in rs if apply_temp(p, T_) < thr_ and y == 0)
            fp = sum(1 for p, y in rs if apply_temp(p, T_) >= thr_ and y == 0)
            return 0.5 * (tp / max(tp + fn, 1) + tn / max(tn + fp, 1))
        res[tag] = {"fit_T": T, "fit_thr": thr, "ba_insample": ba_in,
                    "ba_held_fitted_rule": bal_acc(te_rows, T, thr),
                    "ba_held_plain_rule": bal_acc(te_rows, 1.0, 0.5)}
    t4[form] = res
OUT["T4_split_half_threshold_transfer"] = t4

# T5: assertion on the original stored fit files (.orig since adoption)
t5 = {}
for label, preds, origfit in (
        ("stageB", V2 / "preds_calib_stageb.jsonl", V2 / "stageb_calib_fit.json.orig"),
        ("armW", V2 / "preds_calib_wiki.jsonl", V2 / "wiki_calib_fit.json.orig")):
    forms = calib_forms(preds)
    orig = json.loads(origfit.read_text())
    t5[label] = {}
    for form, rows in forms.items():
        T = orig["temperature"][form]
        thr = orig["threshold"][form]
        tp = sum(1 for p, y in rows if apply_temp(p, T) >= thr and y == 1)
        fn = sum(1 for p, y in rows if apply_temp(p, T) < thr and y == 1)
        tn = sum(1 for p, y in rows if apply_temp(p, T) < thr and y == 0)
        fp = sum(1 for p, y in rows if apply_temp(p, T) >= thr and y == 0)
        ba = 0.5 * (tp / max(tp + fn, 1) + tn / max(tn + fp, 1))
        t5[label][form] = {"recomputed_bal_acc_from_stored_file": round(ba, 4),
                           "reported_bal_acc": orig["bal_acc_at_threshold"][form],
                           "delta": round(ba - orig["bal_acc_at_threshold"][form], 4)}
OUT["T5_fit_file_self_consistency"] = t5

# ---------------------------------------------------------------- T6
wiki = load_arms(V2 / "preds_wiki_300.jsonl")
items_w = [i for i in order if i in wiki["P0"]]
margins = []
disagree = 0
thr_w = (0.8483175205932542, 0.013400965492898907)  # adopted raw THR_W (pair, evidence)
for i in items_w:
    r = wiki["P0"][i]
    ps = sorted(r["probabilities"].values(), reverse=True)
    margins.append(ps[0] - ps[1])
    sc_fake = r.get("fake_probability") is not None and r["fake_probability"] >= thr_w[0]
    if (r["predicted_label"] == "falsified") != sc_fake:
        disagree += 1
margins_sorted = sorted(margins)
sweep = {}
for knob in (0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.40, 0.45, 0.50):
    margin_fire = sum(1 for m in margins if m < knob)
    sweep[str(knob)] = {"fire_margin_leg": margin_fire,
                        "fire_rate_margin_leg": margin_fire / len(items_w),
                        "fire_rate_with_disagreement_leg": len({j for j in range(len(items_w)) if margins[j] < knob or True}) and (sum(1 for j in range(len(items_w)) if margins[j] < knob) + 0) / len(items_w)}
# disagreement leg is item-level; compute combined properly:
combined = {}
for knob in (0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.40, 0.45, 0.50):
    c = 0
    for j, i in enumerate(items_w):
        r = wiki["P0"][i]
        sc_fake = r.get("fake_probability") is not None and r["fake_probability"] >= thr_w[0]
        dis = (r["predicted_label"] == "falsified") != sc_fake
        if margins[j] < knob or dis:
            c += 1
    combined[str(knob)] = c / len(items_w)
OUT["T6_armW_knob_sweep"] = {
    "n": len(items_w), "margin_median": margins_sorted[len(margins_sorted) // 2],
    "margin_min": margins_sorted[0], "margin_max": margins_sorted[-1],
    "disagreement_share_at_adopted_thrW": disagree / len(items_w),
    "fire_rate_margin_leg_only": {k: v["fire_rate_margin_leg"] for k, v in sweep.items()},
    "fire_rate_margin_or_disagreement": combined,
}

# ---------------------------------------------------------------- T7
sp = load_arms(V2 / "uplift/preds_scale_probe_300.jsonl")
items_s = [i for i in order if i in sp["P0"]]
fail, sig_margin, sig_dis = [], [], []
for i in items_s:
    r = sp["P0"][i]
    unc = r.get("fake_probability") is not None and ((r["predicted_label"] == "falsified") != (r["fake_probability"] >= 0.5))
    decided_correct = (r["predicted_label"] == r["gold"]) and not unc
    fail.append(0 if decided_correct else 1)
    ps = sorted(r["probabilities"].values(), reverse=True)
    sig_margin.append(ps[0] - ps[1])
    choice_fake = r["probabilities"].get("falsified", 0.0)
    sig_dis.append(abs(choice_fake - (r.get("fake_probability") or 0.5)))

def auc(scores, ys):
    pos = [s for s, y in zip(scores, ys) if y == 1]
    neg = [s for s, y in zip(scores, ys) if y == 0]
    wins = sum(1.0 if a > b else 0.5 if a == b else 0.0 for a in pos for b in neg)
    return wins / (len(pos) * len(neg))

a_m = auc([-s for s in sig_margin], fail)   # low margin predicts failure
a_d = auc(sig_dis, fail)                    # high disagreement predicts failure
rng = random.Random(20261122)
diffs, aucs_m, aucs_d = [], [], []
n = len(items_s)
for _ in range(2000):
    idx = [rng.randrange(n) for _ in range(n)]
    ys = [fail[i] for i in idx]
    if sum(ys) in (0, n):
        continue
    am = auc([-sig_margin[i] for i in idx], ys)
    ad = auc([sig_dis[i] for i in idx], ys)
    aucs_m.append(am); aucs_d.append(ad); diffs.append(ad - am)
diffs.sort(); aucs_m.sort(); aucs_d.sort()
OUT["T7_race_detection_limit"] = {
    "n": n, "n_failure": sum(fail), "n_decided_correct": n - sum(fail),
    "auc_low_margin_predicts_failure": a_m,
    "auc_disagreement_predicts_failure": a_d,
    "auc_margin_ci95": [aucs_m[int(0.025 * len(aucs_m))], aucs_m[int(0.975 * len(aucs_m))]],
    "auc_disagreement_ci95": [aucs_d[int(0.025 * len(aucs_d))], aucs_d[int(0.975 * len(aucs_d))]],
    "auc_difference_point": a_d - a_m,
    "auc_difference_ci95": [diffs[int(0.025 * len(diffs))], diffs[int(0.975 * len(diffs))]],
    "smallest_certifiable_auc_difference": (diffs[int(0.975 * len(diffs))] - diffs[int(0.025 * len(diffs))]) / 2,
}

print(json.dumps(OUT, indent=1))
Path("/tmp/map_sweep_out.json").write_text(json.dumps(OUT, indent=1))
