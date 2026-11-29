#!/usr/bin/env python3
"""First-principles test sweep, part 4: audit 3 and dream desk legs.

T24 Race detection limit (audit 3, race power; board must-check row
    10; pipeline failure 7.8). From the stored scale probe pass-1
    read: disagreement trigger scores (PRD trigger 1: absolute
    difference between the choice form's falsified probability and
    the screen's fake probability) against failure labels (pass-1
    audited verdict not decided correct, THR_A). Claim under test:
    the win bar sits on 14 items, so a tie is the likely outcome
    across a wide range of true signal quality. Condition set in
    this pass, before computing: the claim HOLDS if the paired
    resampling half-width of an AUC difference on these items is at
    least 0.04 (the full spread of the record's screen AUC family,
    0.55 to 0.59); FAILS below that.
T26 Effective votes beside a marginal-matched control (audit 3,
    should-be-tested; tests Flag 7). Permute one form's calls within
    its own marginal (10,000 permutations, seed 20261122) and print
    the effective count under that null beside the observed.
    Condition set in this pass: the marginal-artifact claim HOLDS
    for an arm if the null (pairing destroyed, marginals kept)
    reproduces the observed count: null median within 10 percent
    of the observed value, or the observed value inside the null's
    central 95 percent. An observed count far under the null means
    the pairing itself carries the discount and the claim fails.
T27 X2 remaining slice: the Stage B gated mode's delivered
    selective risk scoped by evidence stratum and outlet (the desk
    debt pass scoped Stage A only). Rebuild verified against the
    stored pooled read (0.4798, 83 wrong of 173 decided) before any
    scoped count is taken. Condition set in this pass: the
    context-scoping claim HOLDS on Stage B if the binding stratum's
    risk is under the no-evidence stratum's risk and the spread
    across strata is at least 0.05; FAILS if the ordering reverses
    or the spread is under 0.02. Cells with decided base under 30
    are descriptive only (the desk debt rule).
"""
import json, random, sys
from pathlib import Path

V2 = Path.home() / "workspace/misinfo_run/v2_probe"
sys.path.insert(0, str(V2))
import audit_scorer as A

OUT = {}
THR_A = (0.5, 0.5)
THR_B = (0.5456, 0.52)
order = [json.loads(l)["id"] for l in open(V2 / "probe_items.jsonl")]
probe = {json.loads(l)["id"]: json.loads(l) for l in open(V2 / "probe_items.jsonl")}

# ---------------------------------------------------------------- T24
SP = A.load_preds("uplift/preds_scale_probe_300.jsonl")["P0"]
items = [i for i in order if i in SP]
fail = {}
dis = {}
marg_trig = {}
for i in items:
    lab, unc = A.verdict(SP[i], THR_A)
    fail[i] = 0 if (lab == SP[i]["gold"] and not unc) else 1
    dis[i] = abs(SP[i]["probabilities"]["falsified"] - SP[i]["fake_probability"])
    top2 = sorted(SP[i]["probabilities"].values(), reverse=True)
    marg_trig[i] = -(top2[0] - top2[1])


def auc(scores, labels, ids):
    pos = [scores[i] for i in ids if labels[i] == 1]
    neg = [scores[i] for i in ids if labels[i] == 0]
    wins = 0.0
    for s in pos:
        for t in neg:
            wins += 1.0 if s > t else 0.5 if s == t else 0.0
    return wins / (len(pos) * len(neg))


n_nonfail = sum(1 for i in items if fail[i] == 0)
auc_dis = auc(dis, fail, items)
auc_marg = auc(marg_trig, fail, items)
rng = random.Random(20261122)
boots_dis, boots_diff = [], []
for _ in range(10000):
    sample = [items[rng.randrange(len(items))] for _ in items]
    boots_dis.append(auc(dis, fail, sample))
    boots_diff.append(auc(dis, fail, sample) - auc(marg_trig, fail, sample))
boots_dis.sort()
boots_diff.sort()
diff_lo, diff_hi = boots_diff[250], boots_diff[9750]
half_width = (diff_hi - diff_lo) / 2
OUT["T24_race_detection_limit"] = {
    "n": len(items), "n_failures": sum(fail.values()), "n_nonfailures": n_nonfail,
    "disagreement_auc": round(auc_dis, 4),
    "disagreement_auc_ci95": [round(boots_dis[250], 4), round(boots_dis[9750], 4)],
    "margin_trigger_auc": round(auc_marg, 4),
    "paired_diff_dis_minus_margin": round(auc_dis - auc_marg, 4),
    "paired_diff_ci95": [round(diff_lo, 4), round(diff_hi, 4)],
    "paired_half_width": round(half_width, 4),
    "small_class_pair_mass_per_item": round(1 / n_nonfail, 4),
    "smallest_certifiable_auc_difference": round(half_width, 4),
    "claim_holds": bool(half_width >= 0.04)}

# ---------------------------------------------------------------- T26
def cells(rows, items, thrs):
    a = b = c = d = 0
    for i in items:
        choice_fake = rows[i]["predicted_label"] == "falsified"
        thr = thrs[0] if rows[i].get("arm") in ("P0", "P3") else thrs[1]
        screen_fake = rows[i]["fake_probability"] >= thr
        if choice_fake and screen_fake: a += 1
        elif choice_fake: b += 1
        elif screen_fake: c += 1
        else: d += 1
    return a, b, c, d


def phi_ev(a, b, c, d):
    import math
    den = math.sqrt((a + b) * (c + d) * (a + c) * (b + d))
    if den == 0:
        return None, None
    phi = (a * d - b * c) / den
    return phi, 2 / (1 + phi)


SA = A.load_preds("preds_stageA_300.jsonl")
WI = A.load_preds("preds_wiki_300.jsonl")
ARMS = {("stageA", "P0"): (SA["P0"], THR_A), ("stageA", "P1A"): (SA["P1A"], THR_A),
        ("scale_probe", "P0"): (SP, THR_A),
        ("armW", "P0"): (WI["P0"], (0.5849, 0.2981)),
        ("armW", "P1A"): (WI["P1A"], (0.5849, 0.2981))}
t26 = {}
for (stage, arm), (rows, thrs) in ARMS.items():
    its = [i for i in items if i in rows]
    a, b, c, d = cells(rows, its, thrs)
    phi, ev = phi_ev(a, b, c, d)
    if ev is None:
        t26[f"{stage}_{arm}"] = {"cells": [a, b, c, d], "phi": None}
        continue
    choice_calls = [rows[i]["predicted_label"] == "falsified" for i in its]
    screen_calls = []
    for i in its:
        thr = thrs[0] if rows[i].get("arm") in ("P0", "P3") else thrs[1]
        screen_calls.append(rows[i]["fake_probability"] >= thr)
    rng2 = random.Random(20261122)
    null_evs = []
    for _ in range(10000):
        perm = screen_calls[:]
        rng2.shuffle(perm)
        aa = sum(1 for x, y in zip(choice_calls, perm) if x and y)
        bb = sum(1 for x, y in zip(choice_calls, perm) if x and not y)
        cc = sum(1 for x, y in zip(choice_calls, perm) if not x and y)
        dd = sum(1 for x, y in zip(choice_calls, perm) if not x and not y)
        _, ev_n = phi_ev(aa, bb, cc, dd)
        if ev_n is not None:
            null_evs.append(ev_n)
    null_evs.sort()
    med = null_evs[len(null_evs) // 2]
    lo95, hi95 = null_evs[int(0.025 * len(null_evs))], null_evs[int(0.975 * len(null_evs))]
    # The artifact claim is that the marginals alone reproduce the
    # observed count: it holds when the null (pairing destroyed,
    # marginals kept) lands on the observed value, within 10 percent
    # at the median or with the observed inside the null's central
    # 95 percent. An observed count far under the null means the
    # pairing itself carries the discount and the claim fails.
    holds = (abs(med - ev) <= 0.1 * ev) or (lo95 <= ev <= hi95)
    t26[f"{stage}_{arm}"] = {
        "cells": [a, b, c, d], "phi": round(phi, 4), "effective_votes_observed": round(ev, 4),
        "null_median": round(med, 4), "null_central95": [round(lo95, 4), round(hi95, 4)],
        "marginal_artifact_claim_holds": bool(holds)}
OUT["T26_effective_votes_marginal_control"] = t26

# ---------------------------------------------------------------- T27
asm = {}
for line in open(V2 / "assembled_probe_repaired.jsonl"):
    r = json.loads(line)
    asm[r["item_id"]] = r


def scalars(i):
    ps = asm[i]["arms"]["A_headline"]["passages"]
    n = len(ps)
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def tokset(p):
        return set(p["snippet"].lower().split())

    for x in range(n):
        for y in range(x + 1, n):
            ta, tb = tokset(ps[x]), tokset(ps[y])
            if len(ta & tb) / max(len(ta | tb), 1) >= 0.5:
                parent[find(x)] = find(y)
    clusters = {}
    for idx in range(n):
        clusters.setdefault(find(idx), []).append(idx)
    clist = list(clusters.values())
    binding = [c for c in clist if any(ps[j]["ev_class"] == "BINDING" for j in c)]
    stances = [ps[c[0]]["stance"] for c in clist]
    agree = (stances.count("supports") - stances.count("contradicts")) / max(len(clist), 1)
    return {"binding_clusters": len(binding), "indep_clusters": len(clist),
            "agree_scalar": agree,
            "binding_stance": ps[binding[0][0]]["stance"] if binding else None,
            "any_binding_contradicts": any(
                ps[j]["ev_class"] == "BINDING" and ps[j]["stance"] == "contradicts"
                for j in range(n)),
            "stratum": ("binding" if binding else "corroboration_only" if n else "none")}


SB = A.load_preds("preds_stageB_300.jsonl")
SC = {i: scalars(i) for i in items}
p0, p1 = SB["P0"], SB["P1A"]
gated = {}
for i in items:
    probs = p0[i]["probabilities"]
    top2 = sorted(probs.values(), reverse=True)
    margin = (top2[0] - top2[1]) if len(top2) > 1 else 1.0
    _, p0_unc = A.verdict(p0[i], THR_B)
    fire = margin < 0.20 or p0_unc
    base = p1[i] if fire else p0[i]
    blab, _ = A.verdict(base, THR_B)
    p0lab, _ = A.verdict(p0[i], THR_B)
    sc = SC[i]
    if fire and blab != p0lab:
        if blab == "pristine":
            allowed = sc["binding_clusters"] >= 1 and sc["binding_stance"] != "contradicts"
        else:
            allowed = sc["any_binding_contradicts"] or \
                (sc["indep_clusters"] >= 2 and sc["agree_scalar"] <= -0.5)
        gated[i] = base if allowed else {**base, "_gated_uncertain": True}
    else:
        gated[i] = base


def risk(ids):
    dec = wrong = 0
    for i in ids:
        if gated[i].get("_gated_uncertain"):
            continue
        lab, unc = A.verdict(gated[i], THR_B)
        if unc:
            continue
        dec += 1
        wrong += int(lab != gated[i]["gold"])
    return {"n_items": len(ids), "n_decided": dec, "n_wrong": wrong,
            "risk": round(wrong / dec, 4) if dec else None,
            "descriptive_only": dec < 30}


pooled = risk(items)
by_stratum = {s: risk([i for i in items if SC[i]["stratum"] == s])
              for s in ("binding", "corroboration_only", "none")}
outlet_key = None
for k in ("outlet", "source", "publication"):
    if k in probe[items[0]]:
        outlet_key = k
        break
by_outlet = {}
if outlet_key:
    for o in sorted({probe[i][outlet_key] for i in items}):
        by_outlet[o] = risk([i for i in items if probe[i][outlet_key] == o])
spread = by_stratum["none"]["risk"] - by_stratum["binding"]["risk"]
OUT["T27_X2_stageB_scoped"] = {
    "pooled": pooled,
    "pooled_matches_stored": pooled["n_wrong"] == 83 and pooled["n_decided"] == 173,
    "by_stratum": by_stratum,
    "outlet_field": outlet_key, "by_outlet": by_outlet,
    "spread_none_minus_binding": round(spread, 4),
    "claim_holds": bool(by_stratum["binding"]["risk"] < by_stratum["none"]["risk"] and spread >= 0.05)}

print(json.dumps(OUT, indent=1))
Path(__file__).with_name("sweep_audit3_dreams_out.json").write_text(json.dumps(OUT, indent=1))
