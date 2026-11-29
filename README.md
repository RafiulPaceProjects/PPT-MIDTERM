# CS 668 Midterm — Three-Track Baseline and Paper

Working repository for the CS 668 Analytics Capstone midterm.

## Contents

- `paper/` — LaTeX source, compiled PDF (10 pages), and build notes for *Three Modalities, Three Tracks*.
- `01_PROJECT_SYNTHESIS.md` — how the pretrained baseline maps to POS Objective 5.
- `03_DEFENSE_QA.md` — prepared defence questions and answers.
- `reports/` — baseline, transfer probe, and planning records.
- `data_summaries/` — public aggregate JSON used by the dashboards.
- `figures/`, `presentation/` — midterm deck assets (PPTX, PDF, build script).
- `reference/` — POS PDF and ontology reference.
- `notebooks/` — analysis notebooks (the original EDA notebook with embedded dataset images is excluded).

## Build the paper

```bash
cd paper
tectonic -X compile three_track_paper.tex
```

## Data terms

No raw benchmark images or row-level predictions are included. MMFakeBench forbids redistribution of images or derived data; NewsCLIPpings/VisualNews terms are unresolved; VERITE images are gated. This repository is public and shared for coursework and portfolio purposes.

## Status — 2026-11-22

Midterm baseline complete and verified. Final phase in progress — see
[`finals/`](finals/) for the situation log, the verified baseline paper
draft, the staged run notebook, and the results scaffold. The main training
run is in progress; trained results land in `finals/results/` on completion.

## Authors

Rafiul Haider (combined track), Harika Etikela (text track), Ananya (image track).

**TODO:** add Ananya's full surname in `paper/three_track_paper.tex` before public submission.


## Independent reviewer-style audit — November 29, 2026

Start with the [research review and accountable repair plan](reviews/2026-11-29/REVIEW_AND_REPAIR_PLAN.md). It records 25 prioritized findings, evidence limits, proposed owners, repair dependencies, and closure criteria. Companion documents provide [code and data findings](reviews/2026-11-29/CODE_AND_DATA_FINDINGS.md) and [verification, benchmarks, and grading](reviews/2026-11-29/VERIFICATION_AND_GRADING.md).

This is an AI-assisted review. Repairs and proposed experiments remain open unless explicitly verified; adding this documentation does not certify the existing results or change runtime code.
