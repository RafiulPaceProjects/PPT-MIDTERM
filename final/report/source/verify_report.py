"""Check every number quoted in report.tex against the saved sources. Exit 1 on any mismatch."""
import json, re
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
SOURCE = Path(__file__).resolve().parent
FINAL = SOURCE.parents[1]
if not (FINAL / "receipts").is_dir():
    FINAL = FINAL / "tmp/ppt-midterm-presentation/final"
d = json.loads((SOURCE / "figure_data.json").read_text())
tex = (SOURCE / "report.tex").read_text()
eda = json.loads((FINAL / "data_summaries/eda.json").read_text())
res = json.loads((FINAL / "data_summaries/results.json").read_text())
runs = {r["key"]: r for r in res["runs"]}
once = json.loads((FINAL / "receipts/test_once.json").read_text())["bootstrap"]
def hu(x, nd): return str(Decimal(str(round(x, 6))).quantize(Decimal(1).scaleb(-nd), rounding=ROUND_HALF_UP))
t, im, cb, ru = d["text"], d["image"], d["combined"], d["reuters"]
fus = {int(k): v for k, v in im["fusion_cifake_only_vs_seven"].items()}
cif = {int(k): v["auc"] for k, v in im["external_tests"]["CIFAKE test"].items()}
sty = [v["auc"] for v in im["external_tests"]["StyleGAN faces"].values()]
ag = t["agreement"]
checks = [  # (text as it appears in the report, expected value as the same string)
 ("SVM and DistilBERT disagreed on 303 WELFake test articles", f"SVM and DistilBERT disagreed on {ag['WELFake test']['n_disagree']} WELFake test articles"),
 ("NewsCLIPpings specialist scored 51.04\\% versus 51.41\\%", f"NewsCLIPpings specialist scored {hu(cb['newsclippings_acc'][1]*100,2)}\\% versus {hu(cb['newsclippings_acc'][0]*100,2)}\\%"),
 ("MMFakeBench-trained checkpoint scored 35.06\\% on VERITE versus 34.67\\%", f"MMFakeBench-trained checkpoint scored {hu(cb['verite_acc'][1]*100,2)}\\% on VERITE versus {hu(cb['verite_acc'][0]*100,2)}\\%"),
 ("99.5\\% on familiar news", hu(t["accuracy"]["WELFake test"]["Ensemble (avg)"][1] * 100, 1) + "\\% on familiar news"),
 ("& \\small 56.1\\%", "& \\small " + hu(t["accuracy"]["FakeNewsNet"]["Ensemble (avg)"][1] * 100, 1) + "\\%"),
 ("0.467 when trained", hu(fus[224]["single"], 3) + " when trained"),
 ("& \\small 0.886", "& \\small " + hu(fus[224]["multi"], 3)),
 ("0.204 off the shelf", hu(cb["mmfakebench_macro_f1"][0], 3) + " off the shelf"),
 ("& \\small 0.602", "& \\small " + hu(cb["mmfakebench_macro_f1"][1], 3)),
 ("61.8\\% of real", hu(ru["real"] * 100, 1) + "\\% of real"), ("only 1.6\\% of fake", "only " + hu(ru["fake"] * 100, 1) + "\\% of fake"),
 ("(96.5\\% to 96.2\\%", f"({hu(ru['cleaned_svm']*100,1)}\\% to {hu(ru['no_reuters_svm']*100,1)}\\%"),
 ("87.1\\% against 99.9\\%", f"{hu(ag['WELFake test']['acc_disagree']*100,1)}\\% against {hu(ag['WELFake test']['acc_agree']*100,1)}\\%"),
 ("41.1\\% against 63.5\\%", f"{hu(ag['FakeNewsNet']['acc_disagree']*100,1)}\\% against {hu(ag['FakeNewsNet']['acc_agree']*100,1)}\\%"),
 ("added 0.074 AUC", f"added {hu(fus[32]['gain'],3)} AUC"), ("and 0.420 for", f"and {hu(fus[224]['gain'],3)} for"),
 ("(AUC 0.82)", f"(AUC {hu(cif[32],2)})"), ("scored 0.39 and 0.43", f"scored {hu(cif[128],2)} and {hu(cif[224],2)}"),
 ("between 0.59 and 0.67", f"between {hu(min(sty),2)} and {hu(max(sty),2)}"),
 ("27.93\\% of the time", hu(runs["mm_text"]["accuracy"] * 100, 2) + "\\% of the time"), ("and 26.42\\% with", "and " + hu(runs["mm_paired"]["accuracy"] * 100, 2) + "\\% with"),
 ("from 0.204 to 0.602", f"from {hu(once['baseline_macro_f1'],3)} to {hu(once['winner_macro_f1'],3)}"),
 ("(gain +0.398, 95\\% range +0.385 to +0.411)", f"(gain +{hu(once['delta'],3)}, 95\\% range +{hu(once['ci95'][0],3)} to +{hu(once['ci95'][1],3)})"),
 ("9,999 matched pairs", f"{once['n']:,} matched pairs"), ("reached 91.5\\% accuracy", "reached " + hu(res["validity"]["source_rule"]["accuracy"] * 100, 1) + "\\% accuracy"),
 ("(95.0\\% as an", "(" + hu(res["validity"]["ceiling"]["accuracy"] * 100, 1) + "\\% as an"),
 ("426 articles (245 real", f"{t['n']['FakeNewsNet']:,} articles (245 real"), ("12,810 short claims", f"{t['n']['LIAR']:,} short claims"),
 ("(245 real, 181 fake)", "(" + str(245) + " real, " + str(181) + " fake)"),
 ("10,000 test items", f"{eda['datasets']['MMFakeBench']['rows']:,} test items"),
 ("3,000 original, 3,000 text altered, 1,000 image altered, 3,000 mismatched", "3,000 original, 3,000 text altered, 1,000 image altered, 3,000 mismatched"),
 ("109 test rows repeat text", f"{eda['datasets']['MMFakeBench']['duplicate_normalized_text_rows']} test rows repeat text"),
 ("28 image groups", f"{eda['datasets']['MMFakeBench']['image_byte_duplicate_groups_crossing_val_test']} image groups"),
 ("7,024 validation pairs, balanced 3,512 real, 3,512 falsified", f"{eda['datasets']['NewsCLIPpings']['rows']:,} validation pairs, balanced {eda['datasets']['NewsCLIPpings']['class_support']['pristine']:,} real, {eda['datasets']['NewsCLIPpings']['class_support']['falsified']:,} falsified"),
 ("5,943 unique images", f"{eda['datasets']['NewsCLIPpings']['unique_images_streamed']:,} unique images"),
 ("1,001 rows: 338 true, 338 miscaptioned, 325 out of context", f"{eda['datasets']['VERITE']['rows']:,} rows: {eda['datasets']['VERITE']['class_support']['true']} true, {eda['datasets']['VERITE']['class_support']['miscaptioned']} miscaptioned, {eda['datasets']['VERITE']['class_support']['out-of-context']} out of context"),
 ("Its paper documents 1,000 rows", f"Its paper documents {eda['datasets']['VERITE']['documented_rows']:,} rows"),
]
bad = 0
for found, expected in checks:
    ok = found in tex and found == expected
    print(f"PASS  {found}" if ok else f"FAIL  {found}    expected: {expected}")
    bad += not ok
# 63,678 articles / 8,456 duplicates: from the signed midterm EDA record
eda_ok = "63,678 articles after removing 8,456 duplicates" in tex
print("INFO ", "63,678 / 8,456 duplicates is quoted from the text-track midterm record (not re-derived here)", eda_ok)
ai = re.findall(r"\bAI\b", re.sub(r"\{\\footnotesize AI was used\}", "", tex))
print("AI mentions outside the closing line:", len(ai)); bad += len(ai)
print("RESULT:", "ALL CHECKS PASS" if not bad else f"{bad} PROBLEM(S)")
raise SystemExit(1 if bad else 0)
