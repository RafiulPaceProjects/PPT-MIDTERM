#!/usr/bin/env python3
"""FIX E desk debt: items 1 (X2 scoped read), 2 (X3 coherence census),
5 (D4 temporal census), 6 (E3 hygiene grading). Stored outputs only.
Gated-mode rebuild copied from stratified_reads.py (verified there
against stored stagea_results.json field by field)."""
import json, sys, collections
from pathlib import Path
V2 = Path.home() / "workspace/misinfo_run/v2_probe"
sys.path.insert(0, str(V2))
import audit_scorer as A

OUT = {}
probe = {}
order = []
for line in open(V2 / "probe_items.jsonl"):
    r = json.loads(line); probe[r["id"]] = r; order.append(r["id"])
stageA = A.load_preds("preds_stageA_300.jsonl")
stageB = A.load_preds("preds_stageB_300.jsonl")
items = [i for i in order if i in stageA["P0"]]
assert len(items) == 300
gold = {i: probe[i]["gold"] for i in items}

asm = {}
for line in open(V2 / "assembled_probe_repaired.jsonl"):
    r = json.loads(line); asm[r["item_id"]] = r

def scalars(i):
    ps = asm[i]["arms"]["A_headline"]["passages"]
    n = len(ps); parent = list(range(n))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]; x = parent[x]
        return x
    def tokset(p): return set(p["snippet"].lower().split())
    for a in range(n):
        for b in range(a + 1, n):
            ta, tb = tokset(ps[a]), tokset(ps[b])
            if len(ta & tb) / max(len(ta | tb), 1) >= 0.5:
                parent[find(a)] = find(b)
    clusters = {}
    for idx in range(n): clusters.setdefault(find(idx), []).append(idx)
    clist = list(clusters.values())
    binding = [c for c in clist if any(ps[j]["ev_class"] == "BINDING" for j in c)]
    stances = [ps[c[0]]["stance"] for c in clist]
    agree = (stances.count("supports") - stances.count("contradicts")) / max(len(clist), 1)
    return {"binding_clusters": len(binding), "indep_clusters": len(clist),
            "agree_scalar": agree,
            "binding_stance": ps[binding[0][0]]["stance"] if binding else None,
            "any_binding_contradicts": any(ps[j]["ev_class"] == "BINDING" and ps[j]["stance"] == "contradicts" for j in range(n)),
            "stratum": ("binding" if binding else "corroboration_only" if n else "none")}

def gated_rows_stageA():
    p0, p1 = stageA["P0"], stageA["P1A"]; thrs = A.THR_A
    gated = {}
    for i in items:
        probs = p0[i]["probabilities"]
        top2 = sorted(probs.values(), reverse=True)
        margin = (top2[0] - top2[1]) if len(top2) > 1 else 1.0
        _, p0_unc = A.verdict(p0[i], thrs)
        fire = margin < 0.20 or p0_unc
        base = p1[i] if fire else p0[i]
        blab, _ = A.verdict(base, thrs); p0lab, _ = A.verdict(p0[i], thrs)
        sc = scalars(i)
        if fire and blab != p0lab:
            if blab == "pristine":
                allowed = sc["binding_clusters"] >= 1 and sc["binding_stance"] != "contradicts"
            else:
                allowed = sc["any_binding_contradicts"] or (sc["indep_clusters"] >= 2 and sc["agree_scalar"] <= -0.5)
            gated[i] = base if allowed else {**base, "_gated_uncertain": True}
        else:
            gated[i] = base
    return gated

gated = gated_rows_stageA()
def risk(ids):
    dec = wrong = 0
    for i in ids:
        if gated[i].get("_gated_uncertain"): continue
        lab, unc = A.verdict(gated[i], A.THR_A)
        if unc: continue
        dec += 1; wrong += int(lab != gated[i]["gold"])
    return {"n_items": len(ids), "n_decided": dec, "n_wrong": wrong,
            "risk": (wrong / dec) if dec else None}
pooled = risk(items)
assert pooled["n_decided"] == 204 and pooled["n_wrong"] == 93, pooled

# ---- Item 1: X2 scoped read
by_stratum = collections.defaultdict(list); by_outlet = collections.defaultdict(list)
for i in items:
    by_stratum[scalars(i)["stratum"]].append(i)
    by_outlet[probe[i]["outlet"]].append(i)
OUT["x2"] = {"pooled": pooled,
             "by_evidence_stratum": {k: risk(v) for k, v in sorted(by_stratum.items())},
             "by_outlet": {k: risk(v) for k, v in sorted(by_outlet.items())}}

# ---- Item 2: X3 coherence census
def census(rows_by_arm):
    res = {}
    for arm, rows in sorted(rows_by_arm.items()):
        opp = line = sumbad = rangebad = n = 0
        worst = 0.0
        for i in items:
            if i not in rows: continue
            r = rows[i]; n += 1
            pf = r["probabilities"]["falsified"]; sf = r["fake_probability"]
            if (pf > 0.5 and sf < 0.5) or (pf < 0.5 and sf > 0.5): opp += 1
            if pf == 0.5 or sf == 0.5: line += 1
            s = sum(r["probabilities"].values()); worst = max(worst, abs(s - 1))
            if abs(s - 1) > 1e-3: sumbad += 1
            if not (0 <= pf <= 1) or not (0 <= sf <= 1): rangebad += 1
        res[arm] = {"n": n, "opposite_sides": opp, "opposite_share": opp / n if n else None,
                    "on_the_line": line, "sum_violations_tol_1e-3": sumbad,
                    "max_abs_sum_dev": worst, "range_violations": rangebad}
    return res
wiki = A.load_preds("preds_wiki_300.jsonl")
scale = {}
for line in open(V2 / "uplift/preds_scale_probe_300.jsonl"):
    r = json.loads(line); scale.setdefault(r["arm"], {})[r["id"]] = r
OUT["x3"] = {"stageA": census(stageA), "stageB": census(stageB),
             "wiki_armW": census(wiki), "scale_probe": census(scale)}

# ---- Item 5: D4 temporal census
years = collections.Counter()
for i in items:
    years[asm[i]["item_date"][:4]] += 1
blocks = {}
for blk in ["A_headline", "A_fc", "B_headline", "A_audit"]:
    dc = collections.Counter(p.get("date_class") for r in asm.values() for p in r["arms"][blk]["passages"])
    blocks[blk] = dict(dc)
sets_dated = sum(1 for r in asm.values() if any(p.get("date_iso") for p in r["arms"]["A_headline"]["passages"]))
OUT["d4"] = {"item_date_years": dict(sorted(years.items())),
             "item_date_min": min(asm[i]["item_date"] for i in items),
             "item_date_max": max(asm[i]["item_date"] for i in items),
             "passage_date_class_by_block": blocks,
             "sets_with_at_least_one_dated_passage_A_headline": sets_dated}

# ---- Item 6: E3 hygiene grading over the 193 non-empty A_headline sets
sets = [r for r in asm.values() if r["arms"]["A_headline"]["passages"]]
P = [p for r in sets for p in r["arms"]["A_headline"]["passages"]]
OUT["e3"] = {
  "n_sets": len(sets), "n_passages": len(P),
  "passage_class": dict(collections.Counter(p["class"] for p in P)),
  "factcheck_domain_true": sum(1 for p in P if p["factcheck_domain"]),
  "factcheck_of_this_claim_true": sum(1 for p in P if p["factcheck_of_this_claim"]),
  "verdict_content_true": sum(1 for p in P if p["verdict_content"]),
  "article_echo_true": sum(1 for p in P if p["article_echo"]),
  "same_source_exact_true": sum(1 for p in P if p["same_source_exact"]),
  "dated_passages": sum(1 for p in P if p["date_iso"]),
  "sets_with_dated_passage": sets_dated,
  "sets_all_undated": sum(1 for r in sets if not any(p["date_iso"] for p in r["arms"]["A_headline"]["passages"])),
  "sets_with_primary_reporting": sum(1 for r in sets if any(p["class"] == "primary_reporting" for p in r["arms"]["A_headline"]["passages"])),
  "sets_without_primary_reporting": sum(1 for r in sets if not any(p["class"] == "primary_reporting" for p in r["arms"]["A_headline"]["passages"])),
  "ev_class": dict(collections.Counter(p["ev_class"] for p in P)),
  "date_source": dict(collections.Counter(str(p["date_source"]) for p in P)),
}
Path(__file__).with_name("desk_debt_results.json").write_text(json.dumps(OUT, indent=1))
print(json.dumps(OUT, indent=1))
