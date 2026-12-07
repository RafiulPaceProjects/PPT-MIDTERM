# Final notebooks

Three walkthroughs for the combined track. Each is executed, with saved outputs, and runs in seconds on a laptop CPU. They read saved results and do not retrain anything.

| Notebook | What it shows |
|---|---|
| `01_Exploratory_Data_Analysis.ipynb` | Dataset sizes, label balance, data quality checks, source-pair label purity |
| `02_Baseline_Evaluation.ipynb` | Six zero-shot runs against guessing references, per-label recall, effect of the image, source-name lookup, frozen-feature probe |
| `03_Fine_Tuning.ipynb` | The 12 training settings, winner chosen on tune only, one test scoring, calibration, verdicts on the five predictions |

Keep `data_summaries/` and `receipts/` next to the notebooks. Run each notebook from this folder.

The full training run, with its logs, is in `../finals/notebook/LAYA_MainRun_Executed.ipynb`.
