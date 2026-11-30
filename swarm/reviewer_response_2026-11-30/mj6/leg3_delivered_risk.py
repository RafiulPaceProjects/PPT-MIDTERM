"""MJ6: the winner's arbitration restatement and its delivered risk.

Recomputes the restatement from the stored test predictions
(the test split stays closed: this reads the stored scoring
file, it does not rescore anything) under the study's
arbitration rule at (0.5, 0.5), then computes leg 3's
delivered risk (wrong answers as a share of decided items)
with a paired resampling interval over items.
"""
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
PREDS = Path.home() / (
    "workspace/misinfo_run/mainrun_artifacts/data/processed/midterm/"
    "trained_mmfakebench_test_v1/paired.predictions.jsonl"
)
SEED = 20261122
RESAMPLES = 10000


def main():
    rows = [json.loads(line) for line in open(PREDS)]
    ok = [r for r in rows if r["status"] == "ok"]
    n = len(ok)
    choice_fake = np.array([r["predicted_label"] != "original" for r in ok])
    screen_fake = np.array([r["fake_probability"] >= 0.5 for r in ok])
    correct = np.array([r["predicted_label"] == r["gold"] for r in ok])
    decided = choice_fake == screen_fake
    wrong_decided = decided & ~correct
    lost_correct = int((~decided & correct).sum())

    decided_n = int(decided.sum())
    headline_correct = int((decided & correct).sum())
    risk = float(wrong_decided.sum()) / decided_n

    rng = np.random.default_rng(np.random.PCG64(SEED))
    risks = np.empty(RESAMPLES)
    decided_fracs = np.empty(RESAMPLES)
    headlines = np.empty(RESAMPLES)
    for b in range(RESAMPLES):
        idx = rng.integers(0, n, n)
        d = decided[idx]
        risks[b] = wrong_decided[idx].sum() / d.sum()
        decided_fracs[b] = d.mean()
        headlines[b] = (d & correct[idx]).mean()

    def pct(a):
        return [round(float(np.percentile(a, 2.5)), 4), round(float(np.percentile(a, 97.5)), 4)]

    out = {
        "source": str(PREDS),
        "n_comparable": n,
        "forced_accuracy": round(float(correct.mean()), 4),
        "restatement": {
            "decided_fraction": round(float(decided.mean()), 4),
            "decided_interval": pct(decided_fracs),
            "decided_count": decided_n,
            "headline_accuracy": round(headline_correct / n, 4),
            "headline_interval": pct(headlines),
            "lost_correct": lost_correct,
        },
        "leg3_delivered_risk": {
            "wrong_decided": int(wrong_decided.sum()),
            "decided_count": decided_n,
            "risk": round(risk, 4),
            "paired_resampling_interval_95": pct(risks),
            "resamples": RESAMPLES,
            "seed": SEED,
            "target_from_draft": 0.40,
            "below_target_point": bool(risk <= 0.40),
            "interval_below_target": bool(np.percentile(risks, 97.5) <= 0.40),
        },
    }
    (HERE / "leg3_out.json").write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
