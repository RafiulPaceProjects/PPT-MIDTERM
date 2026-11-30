#!/usr/bin/env python3
"""Math Audit 1 (scoring): independent recompute from stored predictions.
Stdlib only. Definitions re-implemented from the study's own scorer docs,
not imported from the study code (except running audit_scorer.py itself
as a cross-check at the end)."""
import json, math, random, subprocess, sys
from collections import defaultdict
from pathlib import Path

V2 = Path.home() / "workspace/misinfo_run/v2_probe"
MR = Path.home() / "workspace/misinfo_run"

sys.path.insert(0, str(Path(__file__).resolve().parent))
from strict_check import preflight

# Fail-closed preflight (2026-11-29, revision plan M4, R09): with
# --strict, any missing required input exits 2 with a JSON
# unavailable line before anything is loaded. No-op otherwise.
_MID = MR / "mainrun_artifacts/data/processed/midterm"
preflight("recompute_scoring.py", [
    V2 / "stageb_calib_fit.json",
    V2 / "wiki_calib_fit.json",
    V2 / "probe_items.jsonl",
    V2 / "preds_stageA_300.jsonl",
    V2 / "preds_stageB_300.jsonl",
    V2 / "preds_wiki_300.jsonl",
    V2 / "uplift/preds_scale_probe_300.jsonl",
    V2 / "assembled_probe_repaired.jsonl",
    _MID / "trained_mmfakebench_val_v1/paired.predictions.jsonl",
    _MID / "baseline_mmfakebench_val_v1/paired.predictions.jsonl",
    _MID / "trained_mmfakebench_test_v1/paired.predictions.jsonl",
    MR / "mainrun_artifacts/data/reports/ablation_test_paired.predictions.jsonl",
    V2 / "runs/noul_drilldown/mmf/preds_val_S.jsonl",
    V2 / "runs/noul_drilldown/mmf/capture_val_S.jsonl",
    V2 / "verite_out/preds_base.jsonl",
    V2 / "verite_out/preds_transfer.jsonl",
    V2 / "verite_out/preds_evidence.jsonl",
    V2 / "verite_out/preds_adapted.jsonl",
])
OUT = {}

def load_jsonl(p):
    return [json.loads(l) for l in open(p) if l.strip()]

def by_arm(p):
    d = defaultdict(dict)
    for r in load_jsonl(p):
        if r.get("arm") != "TIER1":
            d[r["arm"]][r["id"]] = r
    return d

# ---------- probe verdict math (audit_scorer definitions, re-implemented)
def verdict(row, thrs):
    lab = row["predicted_label"]; fake = row.get("fake_probability"); unc = False
    if fake is not None:
        thr = thrs[0] if row.get("arm") in ("P0", "P3") else thrs[1]
        unc = (lab == "falsified") != (fake >= thr)
    return lab, unc

def acc(rows, items, thrs):
    ok = oki = unc = 0
    for i in items:
        lab, u = verdict(rows[i], thrs)
        ok += int(lab == rows[i]["gold"] and not u); oki += int(lab == rows[i]["gold"]); unc += int(u)
    n = len(items)
    return {"acc_headline": ok/n, "acc_incl_uncertain": oki/n, "n_uncertain": unc, "n": n}

def hcorr(rows, items, thrs):
    return [1.0 if (verdict(rows[i], thrs)[0] == rows[i]["gold"] and not verdict(rows[i], thrs)[1]) else 0.0 for i in items]

def boot_delta(ca, cb, rng, nres=10000):
    diffs = [a-b for a, b in zip(ca, cb)]; point = sum(diffs)/len(diffs); boots = []
    for _ in range(nres):
        boots.append(sum(diffs[rng.randrange(len(diffs))] for _ in diffs)/len(diffs))
    boots.sort()
    return {"delta": point, "ci95": [boots[250], boots[9750]]}

def auc_mw(pos, neg):
    w = 0.0
    for p in pos:
        for n in neg:
            w += 1.0 if p > n else 0.5 if p == n else 0.0
    return w/(len(pos)*len(neg))

def ece_intbin(pairs):  # score_noul.py binning: int(p*10), clamp 9
    bins = [[] for _ in range(10)]
    for p, y in pairs:
        p = min(max(p, 1e-9), 1-1e-9); bins[min(int(p*10), 9)].append((p, y))
    n = sum(len(b) for b in bins)
    return sum(abs(sum(x[0] for x in b)/len(b) - sum(x[1] for x in b)/len(b))*len(b)/n for b in bins if b)

def ece_rangebin(pairs):  # metrics.py binning: [low, high), last bin includes 1.0
    n = len(pairs); tot = 0.0
    for k in range(10):
        lo, hi = k/10, (k+1)/10
        m = [(p, y) for p, y in pairs if lo <= p < hi or (k == 9 and p == 1.0)]
        if m:
            tot += len(m)/n * abs(sum(x[0] for x in m)/len(m) - sum(x[1] for x in m)/len(m))
    return tot

THR_A = (0.5, 0.5)
FIT_B = json.load(open(V2/"stageb_calib_fit.json")); THR_B = (FIT_B["threshold"]["pair_only"], FIT_B["threshold"]["evidence"])
FIT_W = json.load(open(V2/"wiki_calib_fit.json")); THR_W = (FIT_W["threshold"]["pair_only"], FIT_W["threshold"]["evidence"])
order = [json.loads(l)["id"] for l in open(V2/"probe_items.jsonl")]
A = by_arm(V2/"preds_stageA_300.jsonl"); B = by_arm(V2/"preds_stageB_300.jsonl"); W = by_arm(V2/"preds_wiki_300.jsonl")
items = [i for i in order if i in A["P0"] and i in B["P0"]]
OUT["probe_items_n"] = len(items)

OUT["stageA_arms"] = {a: acc(A[a], items, THR_A) for a in A}
OUT["stageB_arms"] = {a: acc(B[a], items, THR_B) for a in B}
OUT["stageA_arms_under_B_thr"] = {a: acc(A[a], items, THR_B) for a in A}
rng = random.Random(20261122)
OUT["stageA_deltas"] = {a: boot_delta(hcorr(A[a], items, THR_A), hcorr(A["P0"], items, THR_A), rng) for a in ("P1A", "P2A", "P1B")}
rng = random.Random(20261122)
OUT["stageB_deltas"] = {a: boot_delta(hcorr(B[a], items, THR_B), hcorr(B["P0"], items, THR_B), rng) for a in ("P1A", "P2A", "P1B")}
# cross-stage AS STORED (score_stageb.py path: one rng, within-B deltas first, both stages at THR_B)
rng = random.Random(20261122)
for a in ("P1A", "P2A", "P1B"):
    boot_delta(hcorr(B[a], items, THR_B), hcorr(B["P0"], items, THR_B), rng)
OUT["cross_as_stored"] = {a: boot_delta(hcorr(B[a], items, THR_B), hcorr(A[a], items, THR_B), rng) for a in ("P1A", "P0")}
# cross-stage CORRECTED (audit path: fresh rng2, each stage native)
rng2 = random.Random(20261122)
OUT["cross_corrected"] = {a: boot_delta(hcorr(B[a], items, THR_B), hcorr(A[a], items, THR_A), rng2) for a in ("P1A", "P0")}
# decided-only accuracy for the headline arms
OUT["decided_only"] = {}
for nm, rows, th in (("A_P0", A["P0"], THR_A), ("B_P1A", B["P1A"], THR_B), ("B_P0", B["P0"], THR_B)):
    a = acc(rows, items, th); dec = a["n"] - a["n_uncertain"]
    OUT["decided_only"][nm] = {"decided": dec, "acc_among_decided": a["acc_headline"]*a["n"]/dec if dec else None}

# scale probe (Amendment 15)
SP = {r["id"]: r for r in load_jsonl(V2/"uplift/preds_scale_probe_300.jsonl") if r.get("status") == "ok" and r["arm"] == "P0"}
sp_items = [i for i in order if i in SP and i in A["P0"]]
def per_class(rows, its, th):
    o = {}
    for g in ("pristine", "falsified"):
        ids = [i for i in its if rows[i]["gold"] == g]
        ok = sum(1 for i in ids if verdict(rows[i], th)[0] == g and not verdict(rows[i], th)[1])
        o[g] = {"n": len(ids), "headline_acc": round(ok/len(ids), 4)}
    return o
OUT["scale_probe"] = {"acc": acc(SP, sp_items, THR_A), "per_class": per_class(SP, sp_items, THR_A),
                      "stageA_P0_per_class": per_class(A["P0"], sp_items, THR_A),
                      "delta": boot_delta(hcorr(SP, sp_items, THR_A), hcorr(A["P0"], sp_items, THR_A), random.Random(20261122))}

# Arm W
def fals_acc(rows, its, th):
    gf = [i for i in its if rows[i]["gold"] == "falsified"]
    ok = sum(1 for i in gf if verdict(rows[i], th)[0] == "falsified" and not verdict(rows[i], th)[1])
    return ok/len(gf)
OUT["armW"] = {}
for nm, th in (("fitted", THR_W), ("plain", (0.5, 0.5))):
    OUT["armW"][nm] = {a: {**acc(W[a], order, th), "falsified_acc": fals_acc(W[a], order, th)} for a in ("P0", "P1A")}
    OUT["armW"][nm]["delta_P1A_minus_P0"] = boot_delta(hcorr(W["P1A"], order, th), hcorr(W["P0"], order, th), random.Random(20261122))

# noul grid AUC / ECE (score_noul definitions)
OUT["noul_grid"] = {}
for stage, rows_by in (("stageA", A), ("stageB", B)):
    OUT["noul_grid"][stage] = {}
    for form, arm in (("pair_only", "P0"), ("evidence", "P1A")):
        rows = [rows_by[arm][i] for i in items if rows_by[arm][i].get("fake_probability") is not None]
        pos = [r["fake_probability"] for r in rows if r["gold"] == "falsified"]
        neg = [r["fake_probability"] for r in rows if r["gold"] == "pristine"]
        pairs = [(r["fake_probability"], 1 if r["gold"] == "falsified" else 0) for r in rows]
        OUT["noul_grid"][stage][form] = {"n": len(rows), "auc": round(auc_mw(pos, neg), 4), "ece_raw": round(ece_intbin(pairs), 4)}

# ---------- EvidenceGate selective risk (stratified_reads gated_mode, re-implemented)
asm = {}
for l in open(V2/"assembled_probe_repaired.jsonl"):
    r = json.loads(l); asm[r["item_id"]] = r
def scalars(i):
    ps = asm[i]["arms"]["A_headline"]["passages"]; n = len(ps); parent = list(range(n))
    def find(x):
        while parent[x] != x: parent[x] = parent[parent[x]]; x = parent[x]
        return x
    for a in range(n):
        for b in range(a+1, n):
            ta = set(ps[a]["snippet"].lower().split()); tb = set(ps[b]["snippet"].lower().split())
            if len(ta & tb)/max(len(ta | tb), 1) >= 0.5: parent[find(a)] = find(b)
    cl = {}
    for idx in range(n): cl.setdefault(find(idx), []).append(idx)
    clist = list(cl.values())
    bc = [c for c in clist if any(ps[j]["ev_class"] == "BINDING" for j in c)]
    stances = [ps[c[0]]["stance"] for c in clist]
    agree = (stances.count("supports") - stances.count("contradicts"))/max(len(clist), 1)
    return {"binding_clusters": len(bc), "indep_clusters": len(clist), "agree_scalar": agree,
            "binding_stance": ps[bc[0][0]]["stance"] if bc else None,
            "any_binding_contradicts": any(ps[j]["ev_class"] == "BINDING" and ps[j]["stance"] == "contradicts" for j in range(n))}
def gated(rows_by, th):
    p0, p1 = rows_by["P0"], rows_by["P1A"]; gated_rows = {}; fired = 0
    for i in items:
        probs = p0[i]["probabilities"]; top2 = sorted(probs.values(), reverse=True)
        margin = top2[0]-top2[1] if len(top2) > 1 else 1.0
        _, p0_unc = verdict(p0[i], th); fire = margin < 0.20 or p0_unc; fired += int(fire)
        base = p1[i] if fire else p0[i]; blab, _ = verdict(base, th); p0lab, _ = verdict(p0[i], th)
        sc = scalars(i)
        if fire and blab != p0lab:
            allowed = (sc["binding_clusters"] >= 1 and sc["binding_stance"] != "contradicts") if blab == "pristine" else \
                      (sc["any_binding_contradicts"] or (sc["indep_clusters"] >= 2 and sc["agree_scalar"] <= -0.5))
            gated_rows[i] = base if allowed else {**base, "_gated_uncertain": True}
        else: gated_rows[i] = base
    dec = wrong = 0
    for i in items:
        if gated_rows[i].get("_gated_uncertain"): continue
        lab, unc = verdict(gated_rows[i], th)
        if unc: continue
        dec += 1; wrong += int(lab != gated_rows[i]["gold"])
    return {"fire_rate": fired/len(items), "n_decided": dec, "n_wrong": wrong,
            "selective_risk": wrong/dec if dec else None}
OUT["gated_selective_risk"] = {"stageA": gated(A, THR_A), "stageB": gated(B, THR_B)}

# ---------- MMFakeBench paired files (metrics.py formulas, re-implemented)
LABELS = ["original", "textual_veracity_distortion", "visual_veracity_distortion", "mismatch"]
def mmf_metrics(rows):
    rows = [r for r in rows if r.get("status", "ok") == "ok" and r.get("predicted_label") in LABELS and r.get("gold") in LABELS]
    M = {g: {p: 0 for p in LABELS} for g in LABELS}
    for r in rows: M[r["gold"]][r["predicted_label"]] += 1
    f1s = {}; correct = 0
    for lab in LABELS:
        tp = M[lab][lab]; sup = sum(M[lab].values()); pred = sum(M[g][lab] for g in LABELS)
        prec = tp/pred if pred else 0.0; rec = tp/sup if sup else 0.0
        f1s[lab] = 2*prec*rec/(prec+rec) if prec+rec else 0.0
        correct += tp
    if not rows: return {"n": 0, "note": "no rows with MMF labels"}
    out = {"n": len(rows), "accuracy": correct/len(rows), "macro_f1": sum(f1s.values())/4, "per_class_f1": f1s}
    scored = [r for r in rows if r.get("fake_probability") is not None]
    if scored:
        pos = [r["fake_probability"] for r in scored if r["gold"] != "original"]
        neg = [r["fake_probability"] for r in scored if r["gold"] == "original"]
        out["noul_auc"] = auc_mw(pos, neg)
        out["noul_acc_0.5"] = sum(1 for r in scored if (r["fake_probability"] >= 0.5) == (r["gold"] != "original"))/len(scored)
        pairs = [(r["fake_probability"], 1 if r["gold"] != "original" else 0) for r in scored]
        out["noul_ece_intbin"] = ece_intbin(pairs); out["noul_ece_rangebin"] = ece_rangebin(pairs)
        cpairs = [(max(r["probabilities"].values()), 1 if r["predicted_label"] == r["gold"] else 0) for r in scored if r.get("probabilities")]
        out["topconf_ece_intbin"] = ece_intbin(cpairs); out["topconf_ece_rangebin"] = ece_rangebin(cpairs)
    return out
P = MR/"mainrun_artifacts/data/processed/midterm"
OUT["mmf_val_trained"] = mmf_metrics(load_jsonl(P/"trained_mmfakebench_val_v1/paired.predictions.jsonl"))
OUT["mmf_val_baseline"] = mmf_metrics(load_jsonl(P/"baseline_mmfakebench_val_v1/paired.predictions.jsonl"))
OUT["mmf_test_trained"] = mmf_metrics(load_jsonl(P/"trained_mmfakebench_test_v1/paired.predictions.jsonl"))
OUT["mmf_test_ablation"] = mmf_metrics(load_jsonl(MR/"mainrun_artifacts/data/reports/ablation_test_paired.predictions.jsonl"))
def plain_acc(p):
    rs = [r for r in load_jsonl(p) if r.get("predicted_label") is not None and r.get("gold") is not None]
    return {"n": len(rs), "acc": sum(1 for r in rs if r["predicted_label"] == r["gold"])/len(rs)} if rs else {"n": 0}
OUT["ncp_val_trained_acc"] = plain_acc(P/"trained_newsclippings_val_v1/paired.predictions.jsonl")
OUT["ncp_val_baseline_acc"] = plain_acc(P/"baseline_newsclippings_val_v1/paired.predictions.jsonl")
ver = {}
for nm in ("baseline_verite_val_v1", "trained_verite_val_v1", "trained_verite_winner_v1"):
    ver[nm] = plain_acc(P/f"{nm}/paired.predictions.jsonl")
OUT["verite_val_accs"] = ver

# ---------- CAL-1 (winner val choice probabilities)
rows = [r for r in load_jsonl(P/"trained_mmfakebench_val_v1/paired.predictions.jsonl") if r.get("probabilities")]
def conf_ece(rs, T=1.0, binning="int"):
    pairs = []
    for r in rs:
        probs = dict(r["probabilities"])
        if T != 1.0:
            probs = {k: v**(1.0/T) for k, v in probs.items()}; s = sum(probs.values()); probs = {k: v/s for k, v in probs.items()}
        conf = max(probs.values()); pred = max(probs, key=probs.get)
        pairs.append((conf, 1 if pred == r["gold"] else 0))
    return ece_intbin(pairs) if binning == "int" else ece_rangebin(pairs)
OUT["cal1"] = {"n": len(rows), "ece_raw_intbin": conf_ece(rows), "ece_raw_rangebin": conf_ece(rows, binning="range"),
               "ece_T8.4214_intbin": conf_ece(rows, T=8.4214), "ece_T8.4214_rangebin": conf_ece(rows, T=8.4214, binning="range")}
# split-half: seed 20261122 shuffle, NLL grid fit on A, read on B
idx = list(range(len(rows))); random.Random(20261122).shuffle(idx)
halfA = [rows[i] for i in idx[:500]]; halfB = [rows[i] for i in idx[500:]]
def nll(rs, T):
    tot = 0.0
    for r in rs:
        probs = {k: v**(1.0/T) for k, v in r["probabilities"].items()}; s = sum(probs.values())
        tot += -math.log(max(probs[r["gold"]]/s, 1e-15))
    return tot/len(rs)
grid = [0.5 + 0.05*k for k in range(60)]
Tfit = min(grid, key=lambda T: nll(halfA, T))
Tfull = min(grid, key=lambda T: nll(rows, T))
OUT["cal1_splithalf"] = {"T_fit_A": Tfit, "T_fit_full": Tfull, "B_ece_raw": conf_ece(halfB), "B_ece_fitted": conf_ece(halfB, T=Tfit)}

# ---------- MMF Phase 3 (preds_val_S + capture_val_S)
MMF3 = V2/"runs/noul_drilldown/mmf"
p3 = load_jsonl(MMF3/"preds_val_S.jsonl")
OUT["phase3_choice"] = mmf_metrics(p3)
recalls = {}
for lab in LABELS:
    ids = [r for r in p3 if r["gold"] == lab]
    recalls[lab] = sum(1 for r in ids if r["predicted_label"] == lab)/len(ids)
OUT["phase3_recalls"] = recalls
from collections import Counter
OUT["phase3_pred_spread"] = dict(Counter(r["predicted_label"] for r in p3))
cap = {r["id"]: r for r in load_jsonl(MMF3/"capture_val_S.jsonl")}
T3 = 2.4616928358645493; TAU = 0.65
def sig(x): return 1/(1+math.exp(-x))
score_variants = {
    "preds_fake_probability": {r["id"]: r["fake_probability"] for r in p3},
    "capture_p_T1": {i: cap[i]["variants"]["1"]["p_T1"] for i in cap},
    "capture_sigmoid_gap_over_T": {i: sig(cap[i]["variants"]["1"]["gap"]/T3) for i in cap},
    "preds_1_minus_P_original": {r["id"]: 1 - r["probabilities"]["original"] for r in p3},
}
gold3 = {r["id"]: (r["gold"] != "original") for r in p3}
OUT["phase3_noul_variants"] = {}
for nm, sc in score_variants.items():
    ids = [i for i in sc if i in gold3]
    pos = [sc[i] for i in ids if gold3[i]]; neg = [sc[i] for i in ids if not gold3[i]]
    pairs = [(sc[i], 1 if gold3[i] else 0) for i in ids]
    OUT["phase3_noul_variants"][nm] = {
        "n": len(ids), "auc": auc_mw(pos, neg),
        "acc_at_0.65": sum(1 for i in ids if (sc[i] >= TAU) == gold3[i])/len(ids),
        "acc_at_0.5": sum(1 for i in ids if (sc[i] >= 0.5) == gold3[i])/len(ids),
        "alpha_at_0.65": sum(1 for i in ids if not gold3[i] and sc[i] >= TAU)/max(len(neg), 1),
        "alpha_at_0.5": sum(1 for i in ids if not gold3[i] and sc[i] >= 0.5)/max(len(neg), 1),
        "ece_intbin": ece_intbin(pairs), "ece_rangebin": ece_rangebin(pairs)}

# ---------- VERITE held-out 200 (sidearm)
OUT["verite_heldout"] = {}
vo = V2/"verite_out"
for nm, f in (("BASE", "preds_base.jsonl"), ("TRANSFER", "preds_transfer.jsonl"),
              ("EVIDENCE", "preds_evidence.jsonl"), ("ADAPTED", "preds_adapted.jsonl")):
    rs = load_jsonl(vo/f)
    OUT["verite_heldout"][nm] = {"n": len(rs), "acc": sum(1 for r in rs if r["predicted_label"] == r["gold"])/len(rs)}

print(json.dumps(OUT, indent=1))
(Path(__file__).parent/"recompute_out.json").write_text(json.dumps(OUT, indent=1))
