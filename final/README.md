# Final notebooks

Three walkthroughs for the combined track. Each is executed, with saved outputs, and runs in seconds on a laptop CPU. They read saved results and do not retrain anything.

| Notebook | What it shows |
|---|---|
| `01_Exploratory_Data_Analysis.ipynb` | Dataset sizes, label balance, data quality checks, source-pair label purity |
| `02_Baseline_Evaluation.ipynb` | Six zero-shot runs against guessing references, per-label recall, effect of the image, source-name lookup, frozen-feature probe |
| `03_Fine_Tuning.ipynb` | The 12 training settings, winner chosen on tune only, one test scoring, calibration, verdicts on the five predictions |

Keep `data_summaries/` and `receipts/` next to the notebooks. Run each notebook from this folder.

The full training run, with its logs, is in `../finals/notebook/LAYA_MainRun_Executed.ipynb`.

## SARD submission materials

- [Poster PDF and editable PowerPoint](poster/)
- [Full report and two-page summary](report/)
- [Updated standalone abstract and TeX source](abstract/)
- [Five-slide rapid talk PDF and editable PowerPoint](rapid-talk/)
- [Revision and requirements checklists](checklists/)

The team-reviewed poster QR opens the team-reviewed full report. The standalone abstract uses the verified GenImage results. Pace's published A-15 remains the program record. Physical print proof and advisor approval are pending.
