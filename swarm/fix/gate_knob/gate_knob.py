#!/usr/bin/env python3
"""FIX C: EvidenceGate knob sensitivity sweep (deep dream 5 survivor Y4,
avenue 055be768). Desk work, $0, stored outputs only.

The gated mode is rebuilt item by item with the same code path as the
stratified reads (List B desk test 3, swarm_tests/listb/stratified_reads/
stratified_reads.py: gate rebuild copied from score_stageb.py, verdicts
through v2_probe/audit_scorer.py). The rebuild is first verified at the
registered 0.20 margin knob against the stored evidencegate_modes in
stageb_results.json and stagea_results.json, field by field. If the
verification fails, the script stops and no sweep is reported.

The sweep then re-reads the gated mode across a grid of margin knobs
(0.05 to 0.50 in 0.05 steps), both stages, and reports per knob: fire
rate, fired and not-fired cell sizes, decided count of the gated mode,
and delivered selective risk (wrong among decided). This is a
sensitivity price on the gate's one named choice. The registered read
at 0.20 stands untouched; nothing here re-registers anything.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
V2 = Path.home() / "workspace/misinfo_run/v2_probe"
sys.path.insert(0, str(V2))
import audit_scorer as A  # noqa: E402

OUT = {}

# ---------------------------------------------------------------- items
probe = {}
order = []
for line in open(V2 / "probe_items.jsonl"):
    r = json.loads(line)
    probe[r["id"]] = r
    order.append(r["id"])

stageA = A.load_preds("preds_stageA_300.jsonl")
stageB = A.load_preds("preds_stageB_300.jsonl")

items = [i for i in order if i in stageA["P0"] and i in stageB["P0"]]
assert len(items) == 300, len(items)

# ---------------------------------------------------------------- scalars
asm = {}
for line in open(V2 / "assembled_probe_repaired.jsonl"):
    r = json.loads(line)
    asm[r["item_id"]] = r


def scalars(i):
    """Copied from score_stageb.py (S2.3 arbitration scalars), identical
    to the stratified reads copy."""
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

    for a in range(n):
        for b in range(a + 1, n):
            ta, tb = tokset(ps[a]), tokset(ps[b])
            j = len(ta & tb) / max(len(ta | tb), 1)
            if j >= 0.5:
                parent[find(a)] = find(b)
    clusters = {}
    for idx in range(n):
        clusters.setdefault(find(idx), []).append(idx)
    clist = list(clusters.values())
    binding_clusters = [c for c in clist
                        if any(ps[j]["ev_class"] == "BINDING" for j in c)]

    def cluster_stance(c):
        return ps[c[0]]["stance"]

    stances = [cluster_stance(c) for c in clist]
    agree = (stances.count("supports") - stances.count("contradicts")) / max(len(clist), 1)
    return {"binding_clusters": len(binding_clusters),
            "indep_clusters": len(clist),
            "agree_scalar": agree,
            "binding_stance": cluster_stance(binding_clusters[0]) if binding_clusters else None,
            "any_binding_contradicts": any(
                ps[j]["ev_class"] == "BINDING" and ps[j]["stance"] == "contradicts"
                for j in range(n)),
            "stratum": ("binding" if binding_clusters else
                        "corroboration_only" if n else "none")}


SC = {i: scalars(i) for i in items}

# P0 margins per stage, recorded once for context
MARGINS = {}
for name, rows_by_arm in (("stageA", stageA), ("stageB", stageB)):
    ms = []
    for i in items:
        probs = rows_by_arm["P0"][i]["probabilities"]
        top2 = sorted(probs.values(), reverse=True)
        ms.append((top2[0] - top2[1]) if len(top2) > 1 else 1.0)
    ms.sort()
    MARGINS[name] = {"min": ms[0], "median": ms[len(ms) // 2], "max": ms[-1],
                     "n_margin_under_0.05": sum(1 for m in ms if m < 0.05),
                     "n_margin_under_0.20": sum(1 for m in ms if m < 0.20)}
OUT["p0_margins"] = MARGINS


# ---------------------------------------------------------------- gate
def gated_mode(rows_by_arm, thrs, knob):
    """The stratified reads rebuild, with the margin knob as a parameter.
    At knob 0.20 this is the registered mode, unchanged."""
    p0, p1 = rows_by_arm["P0"], rows_by_arm["P1A"]
    trig_rows, gated_rows, fired_map = {}, {}, {}
    fired = flips = 0
    for i in items:
        probs = p0[i]["probabilities"]
        top2 = sorted(probs.values(), reverse=True)
        margin = (top2[0] - top2[1]) if len(top2) > 1 else 1.0
        _, p0_unc = A.verdict(p0[i], thrs)
        fire = margin < knob or p0_unc
        fired_map[i] = fire
        fired += int(fire)
        trig_rows[i] = p1[i] if fire else p0[i]
        base = trig_rows[i]
        blab, _bunc = A.verdict(base, thrs)
        p0lab, _ = A.verdict(p0[i], thrs)
        sc = SC[i]
        if fire and blab != p0lab:
            if blab == "pristine":
                allowed = sc["binding_clusters"] >= 1 and sc["binding_stance"] != "contradicts"
            else:
                allowed = sc["any_binding_contradicts"] or \
                    (sc["indep_clusters"] >= 2 and sc["agree_scalar"] <= -0.5)
            if allowed:
                gated_rows[i] = base
            else:
                flips += 1
                gated_rows[i] = {**base, "_gated_uncertain": True}
        else:
            gated_rows[i] = base
    allowed = allowed_ok = 0
    for i in items:
        blab, _ = A.verdict(trig_rows[i], thrs)
        p0lab, _ = A.verdict(p0[i], thrs)
        if trig_rows[i] is p1[i] and blab != p0lab and not gated_rows[i].get("_gated_uncertain"):
            allowed += 1
            allowed_ok += int(blab == gated_rows[i]["gold"])

    def acc_of(rows, ids, gated=False):
        ok = 0
        for i in ids:
            if gated and rows[i].get("_gated_uncertain"):
                continue
            lab, unc = A.verdict(rows[i], thrs)
            ok += int(lab == rows[i]["gold"] and not unc)
        return ok / len(ids) if ids else None

    check = {
        "fire_rate": fired / len(items),
        "triggered_acc_headline": acc_of(trig_rows, items),
        "gated_acc_headline": acc_of(gated_rows, items, gated=True),
        "flips_blocked_to_uncertain": flips,
        "flips_allowed": allowed,
        "flip_precision_allowed": (allowed_ok / allowed) if allowed else None,
    }

    def selective_risk(ids):
        dec = wrong = 0
        for i in ids:
            if gated_rows[i].get("_gated_uncertain"):
                continue
            lab, unc = A.verdict(gated_rows[i], thrs)
            if unc:
                continue
            dec += 1
            wrong += int(lab != gated_rows[i]["gold"])
        return {"n_items": len(ids), "n_decided": dec, "n_wrong_among_decided": wrong,
                "delivered_selective_risk": (wrong / dec) if dec else None}

    fired_ids = [i for i in items if fired_map[i]]
    notfired_ids = [i for i in items if not fired_map[i]]
    pooled = selective_risk(items)
    return {"knob": knob,
            "check": check,
            "n_fired": len(fired_ids),
            "n_not_fired": len(notfired_ids),
            "pooled": pooled,
            "gate_fired": selective_risk(fired_ids),
            "gate_not_fired": selective_risk(notfired_ids)}


# ------------------------------------------------------- verify at 0.20
storedB = json.loads((V2 / "stageb_results.json").read_text())["evidencegate_modes"]
storedA = json.loads((V2 / "stagea_results.json").read_text())["evidencegate_modes"]


def close(a, b, tol=1e-9):
    if a is None or b is None:
        return a is b
    return abs(a - b) <= tol


def verify(check, stored):
    trig, gated = stored["triggered"], stored["gated"]
    pairs = [
        ("fire_rate", check["fire_rate"], trig["fire_rate"]),
        ("triggered_acc_headline", check["triggered_acc_headline"], trig["acc_headline"]),
        ("gated_acc_headline", check["gated_acc_headline"], gated["acc_headline"]),
        ("flips_blocked_to_uncertain", check["flips_blocked_to_uncertain"],
         gated["flips_blocked_to_uncertain"]),
        ("flips_allowed", check["flips_allowed"], gated["flips_allowed"]),
        ("flip_precision_allowed", check["flip_precision_allowed"],
         gated["flip_precision_allowed"]),
    ]
    return {name: {"rebuild": a, "stored": b, "match": close(a, b) if not isinstance(a, int)
                   else a == b} for name, a, b in pairs}


regB = gated_mode(stageB, A.THR_B, 0.20)
regA = gated_mode(stageA, A.THR_A, 0.20)
verB = verify(regB["check"], storedB)
verA = verify(regA["check"], storedA)
OUT["verification_at_knob_0.20"] = {"stageB": verB, "stageA": verA}
all_match = all(v["match"] for v in verB.values()) and all(v["match"] for v in verA.values())
OUT["verification_all_match"] = all_match
if not all_match:
    (HERE / "gate_knob_results.json").write_text(json.dumps(OUT, indent=1))
    print("VERIFICATION FAILED at knob 0.20; sweep not run.")
    print(json.dumps(OUT["verification_at_knob_0.20"], indent=1))
    sys.exit(1)
print("Verification at knob 0.20: all fields match stored modes in both stages.")

# ---------------------------------------------------------------- sweep
GRID = [round(0.05 * k, 2) for k in range(1, 11)]
OUT["grid"] = GRID
OUT["sweep"] = {
    "stageB_THR_B_fitted": [gated_mode(stageB, A.THR_B, k) for k in GRID],
    "stageA_THR_A_0.5": [gated_mode(stageA, A.THR_A, k) for k in GRID],
}

# ------------------------------------------- supplementary fine grid
# The stated grid's smallest knob (0.05) sits far above every P0 top-2
# margin on this probe (max 0.0064 Stage A, 0.0128 Stage B), so a fine
# grid under the margin ceiling is added to locate where the knob
# starts to bite at all. Supplementary only; the headline read is the
# stated grid above.
FINE = [0.0, 0.001, 0.002, 0.004, 0.006, 0.008, 0.010, 0.013, 0.020, 0.030]
OUT["fine_grid"] = FINE
OUT["fine_sweep"] = {
    "stageB_THR_B_fitted": [gated_mode(stageB, A.THR_B, k) for k in FINE],
    "stageA_THR_A_0.5": [gated_mode(stageA, A.THR_A, k) for k in FINE],
}

(HERE / "gate_knob_results.json").write_text(json.dumps(OUT, indent=1))
for stage, rows in OUT["sweep"].items():
    print(f"\n{stage}")
    for r in rows:
        p = r["pooled"]
        print(f"knob {r['knob']:.2f}  fire {r['check']['fire_rate']:.4f}  "
              f"fired {r['n_fired']:3d}  not-fired {r['n_not_fired']:3d}  "
              f"decided {p['n_decided']:3d}  risk {p['delivered_selective_risk']}")
for stage, rows in OUT["fine_sweep"].items():
    print(f"\nfine {stage}")
    for r in rows:
        p = r["pooled"]
        print(f"knob {r['knob']:.3f}  fire {r['check']['fire_rate']:.4f}  "
              f"fired {r['n_fired']:3d}  not-fired {r['n_not_fired']:3d}  "
              f"decided {p['n_decided']:3d}  risk {p['delivered_selective_risk']}")
