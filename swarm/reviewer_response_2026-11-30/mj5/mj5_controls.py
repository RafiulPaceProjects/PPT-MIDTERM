"""MJ5 constructed controls on the MMFakeBench winner's confirmation 300.

Registration: REGISTRATION.md beside this file, committed before
this script was run. Reads only the stored validation predictions
of the winner; computes C1 to C4, the registered leg 2 for every
control, and the excess over random at matched coverage.
"""
import json
import math
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
PREDS = Path.home() / (
    "workspace/misinfo_run/mainrun_artifacts/data/processed/midterm/"
    "trained_mmfakebench_val_v1/paired.predictions.jsonl"
)
SEED = 20261122
DRAWS = 1000


def margin(row):
    probs = sorted(row["probabilities"].values(), reverse=True)
    return probs[0] - probs[1]


def leg1_zone(gap_points):
    if gap_points <= 2.00:
        return "A"
    if gap_points <= 12.00:
        return "B"
    if gap_points < 15.67:
        return "C"
    return "D"


def main():
    rows = [json.loads(line) for line in open(PREDS)]
    conf = [r for r in rows if r["partition"] == "confirmation" and r["status"] == "ok"]
    n = len(conf)
    assert n == 300, n

    gold = [r["gold"] for r in conf]
    forced = [r["predicted_label"] for r in conf]
    correct = np.array([f == g for f, g in zip(forced, gold)])
    forced_acc = float(correct.mean())
    anchor_ok = abs(forced_acc - 0.6067) < 5e-5

    # Native arbitration read: uncertain when the choice-side call
    # and the screen call disagree at (0.5, 0.5).
    native_unc = np.array(
        [
            (r["predicted_label"] != "original") != (r["fake_probability"] >= 0.5)
            for r in conf
        ]
    )
    native_decided_frac = 1.0 - float(native_unc.mean())
    native_lost = int((correct & native_unc).sum())

    def leg2(lost):
        return {"lost_correct": int(lost), "fires": bool(lost >= math.ceil(0.01 * n))}

    def leg1(decided_frac):
        gap = abs(decided_frac - native_decided_frac) * 100.0
        return {"gap_points": round(gap, 2), "zone": leg1_zone(gap)}

    wrong_idx = np.where(~correct)[0]
    k = int(len(wrong_idx))

    # C1 oracle: abstain exactly on the wrong items.
    c1_abstain = np.zeros(n, dtype=bool)
    c1_abstain[wrong_idx] = True
    c1_lost = int((correct & c1_abstain).sum())
    assert c1_lost == 0, "hard condition failed: oracle lost a correct label"

    # C2 random at matched count.
    rng = np.random.default_rng(np.random.PCG64(SEED))
    rand_lost = np.empty(DRAWS, dtype=int)
    for d in range(DRAWS):
        pick = rng.choice(n, size=k, replace=False)
        rand_lost[d] = int(correct[pick].sum())
    rand_mean = float(rand_lost.mean())
    rand_p2_5 = float(np.percentile(rand_lost, 2.5))
    rand_p97_5 = float(np.percentile(rand_lost, 97.5))
    rand_fire_rate = float((rand_lost >= math.ceil(0.01 * n)).mean())

    def excess(lost):
        return {
            "excess_over_random_mean": round(lost - rand_mean, 2),
            "interval": [
                round(lost - rand_p97_5, 2),
                round(lost - rand_p2_5, 2),
            ],
        }

    matched_decided_frac = 1.0 - k / n

    # C4 margin policy: abstain on the k smallest margins.
    margins = np.array([margin(r) for r in conf])
    order = np.argsort(margins, kind="stable")
    c4_abstain = np.zeros(n, dtype=bool)
    c4_abstain[order[:k]] = True
    c4_lost = int((correct & c4_abstain).sum())

    # C3 collapse ladder: force gold non-original items, in file
    # order, to the label original and decided.
    nonorig = [i for i, g in enumerate(gold) if g != "original"]
    F = len(nonorig)
    ladder = []
    for step in range(11):
        f = step / 10.0
        cnt = int(math.floor(f * F + 0.5))
        forced_labels = list(forced)
        decided = ~native_unc.copy()
        for i in nonorig[:cnt]:
            forced_labels[i] = "original"
            decided[i] = True
        rung_correct = np.array([fl == g for fl, g in zip(forced_labels, gold)])
        # lost-correct against the rung's own forced read: items
        # correct under the rung's forced labels that the rung
        # leaves undecided.
        rung_lost = int((rung_correct & ~decided).sum())
        ladder.append(
            {
                "f": f,
                "forced_count": cnt,
                "decided_fraction": round(float(decided.mean()), 4),
                "leg1": leg1(float(decided.mean())),
                "leg2": leg2(rung_lost),
            }
        )

    out = {
        "population": "winner validation predictions, confirmation partition, status ok",
        "n": n,
        "sanity_anchor": {
            "forced_accuracy": round(forced_acc, 4),
            "ledger_value": 0.6067,
            "reproduced": anchor_ok,
        },
        "native_arbitration_read": {
            "uncertain": int(native_unc.sum()),
            "decided_fraction": round(native_decided_frac, 4),
            "leg2": leg2(native_lost),
        },
        "matched_count_k": k,
        "random_distribution": {
            "draws": DRAWS,
            "seed": SEED,
            "mean_lost": round(rand_mean, 2),
            "p2_5": rand_p2_5,
            "p97_5": rand_p97_5,
            "leg2_fire_rate": rand_fire_rate,
        },
        "C1_oracle": {
            "leg1": leg1(matched_decided_frac),
            "leg2": leg2(c1_lost),
            "excess": excess(c1_lost),
        },
        "C2_random": {
            "leg1": leg1(matched_decided_frac),
            "leg2_mean": leg2(int(round(rand_mean))),
            "excess": excess(int(round(rand_mean))),
        },
        "C4_margin_policy": {
            "median_margin_all": round(float(np.median(margins)), 4),
            "leg1": leg1(matched_decided_frac),
            "leg2": leg2(c4_lost),
            "excess": excess(c4_lost),
        },
        "C3_collapse_ladder": ladder,
        "pass_condition": {
            "statement": "C4 lost-correct below random's 2.5th percentile at matched coverage",
            "c4_lost": c4_lost,
            "random_p2_5": rand_p2_5,
            "passed": bool(c4_lost < rand_p2_5),
        },
    }
    (HERE / "mj5_controls_out.json").write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
