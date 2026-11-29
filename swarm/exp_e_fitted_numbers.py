#!/usr/bin/env python3
"""Experiment E: the fitted-number inventory and the split-half
transfer test, 2026-11-29.

Part 1, inventory. Every fitted number that headlined a verdict
in the study, with its fit split size and its held-out fate, from
the audits on file (hand-built table, sources named per row).
Part 2, transfer test. The Stage B calib file
(preds_calib_stageb.jsonl, 200 pair-only rows) is split in half
by a fixed seed. The study's own fit procedure (fit_calib.py:
temperature by NLL grid plus golden-section, threshold by
balanced accuracy over tempered values) is fitted on one half
and applied, in tempered space as specified, to the other half;
both directions. The read: delivered balanced accuracy on the
held half, against the in-sample balanced accuracy of the full
fit and against the plain rule (T = 1, threshold 0.5) on the
same held half. This prices how much of a 100-item fit survives
contact with the next 100 items from the same slice.
"""
import json
import math
import random
from pathlib import Path

ROOT = Path.home() / "workspace/misinfo_run"
V2 = ROOT / "v2_probe"

INVENTORY = [
    {"number": "CAL-1 temperature 8.4214 (winner choice)",
     "fit_n": 210, "source": "runs/full_soft_ce_735_calibrated/"
     "calibration.json; math audit 1",
     "fate": "FAILED held out: ECE 0.1060 raw to 0.3955 tempered on "
             "the never-fitted validation read; the study shipped "
             "T = 1.0 instead"},
    {"number": "Split-half temperature near 1.65 (CAL-1 repair)",
     "fit_n": 105, "source": "math audit 1 cal1_splithalf; S1 test",
     "fate": "HELD on its split-half read (ECE 0.0994 to 0.021, "
             "same distribution); never headlined a verdict"},
    {"number": "THR_B 0.5456 / 0.52 with temperatures 0.0328 / 0.03",
     "fit_n": 100, "source": "stageb_calib_fit.json (n per form); "
     "math audit 2 Flag 3",
     "fate": "DEMOTED: fitted in tempered space, applied to raw "
             "scores; under the specified rule the favourable "
             "headline delta halves and the collapse grades move "
             "out of zone D"},
    {"number": "THR_W 0.5849 / 0.2981 with temperature 5.02",
     "fit_n": 100, "source": "wiki_calib_fit.json; math audit 2",
     "fate": "DEMOTED with THR_B: same space mismatch; the "
             "evidence threshold is the end of a flat ridge "
             "(balanced accuracy 0.51 from raw 0.0134 to 0.9951), "
             "so the fitted value is unidentified by its own fit"},
    {"number": "Phase 3 temperature 2.4617, tau 0.65",
     "fit_n": None, "source": "frozen_phase3.json; math audit 1",
     "fate": "HELD as a frozen point, with the score-variable "
             "caveat: alpha at tau reads 0.2556 on the captured "
             "score and 0.3889 on the stored fake_probability "
             "column; the verdict (fine-tune carries "
             "discrimination) holds under both"},
    {"number": "NCP pack temperature 3.857",
     "fit_n": None, "source": "S1 test per-number ledger",
     "fate": "HELD: held-out ECE cost 0.0007"},
    {"number": "Stage B fit NLL surface itself",
     "fit_n": 100, "source": "math audit 2",
     "fate": "CHANCE-LEVEL: raw NLL 0.6929 against the coin-flip "
             "ln 2 = 0.6931; total fitted gain 0.0032 to 0.0041 "
             "nats, so the fit had almost nothing to fit"},
]


def apply_temp(p, t):
    p = min(max(p, 1e-9), 1 - 1e-9)
    logit = math.log(p / (1 - p)) / t
    return 1 / (1 + math.exp(-logit))


def nll(rows, t):
    return sum(-(y * math.log(apply_temp(p, t))
                 + (1 - y) * math.log(1 - apply_temp(p, t)))
               for p, y in rows) / len(rows)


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


def bal_acc(rows, t, th):
    scored = [(apply_temp(p, t), y) for p, y in rows]
    tp = sum(1 for s, y in scored if s >= th and y == 1)
    fn = sum(1 for s, y in scored if s < th and y == 1)
    tn = sum(1 for s, y in scored if s < th and y == 0)
    fp = sum(1 for s, y in scored if s >= th and y == 0)
    return 0.5 * (tp / max(tp + fn, 1) + tn / max(tn + fp, 1))


def fit_threshold(rows, t):
    cand = sorted({0.0, 1.0} | {apply_temp(p, t) for p, _ in rows})
    best_th, best_ba = 0.5, -1.0
    for th in cand:
        ba = bal_acc(rows, t, th)
        if ba > best_ba:
            best_ba, best_th = ba, th
    return best_th, best_ba


def main():
    rows = []
    for l in open(V2 / "preds_calib_stageb.jsonl"):
        r = json.loads(l)
        if r.get("status") == "ok" and r.get("fake_probability") is not None:
            rows.append((r["fake_probability"],
                         1 if r["gold"] == "falsified" else 0))
    rng = random.Random(20261129)
    idx = list(range(len(rows)))
    rng.shuffle(idx)
    half = len(rows) // 2
    A = [rows[i] for i in idx[:half]]
    B = [rows[i] for i in idx[half:]]

    t_full = fit_temp(rows)
    th_full, ba_full_in = fit_threshold(rows, t_full)
    transfer = {"n_total": len(rows), "n_half": half,
                "full_fit": {"T": round(t_full, 4),
                             "threshold": round(th_full, 4),
                             "bal_acc_in_sample": round(ba_full_in, 4)}}
    for name, fit, held in (("A_to_B", A, B), ("B_to_A", B, A)):
        t = fit_temp(fit)
        th, ba_in = fit_threshold(fit, t)
        transfer[name] = {
            "T": round(t, 4), "threshold": round(th, 4),
            "bal_acc_in_sample": round(ba_in, 4),
            "bal_acc_held": round(bal_acc(held, t, th), 4),
            "plain_rule_held": round(bal_acc(held, 1.0, 0.5), 4),
            "full_fit_rule_held": round(bal_acc(held, t_full, th_full), 4)}
    out = {"inventory": INVENTORY, "transfer": transfer}
    print(json.dumps(out, indent=1))
    with open("exp_e_fitted_numbers_out.json", "w") as f:
        json.dump(out, f, indent=1)


if __name__ == "__main__":
    main()
