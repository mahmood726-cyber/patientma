"""Post hoc analyses added at peer review (8 December 2026), after the main results were known.

They do not change the main analysis or the term list. Output: data/posthoc.json.
1. Narrow list: the main share with six contestable concepts removed.
2. Trials counted only through "AF burden" (listed as both patient-important and surrogate) or PCI/CABG strings.
3. Trials not counted although a title holds wording the list lacks (unvalidated pattern counts).
4. The AI sample check broken down by condition (very small numbers).
"""
import csv
import gzip
import json
import re
import sys
from collections import Counter

sys.dont_write_bytecode = True
from analyze import ROOT, CONDS, PATTERNS, compile_kw, split, wilson  # noqa: E402

csv.field_size_limit(10 ** 8)
D = ROOT / "data"
NARROW_DROP = {("heart_failure", "NYHA functional class"), ("acute_coronary_syndrome", "Revascularization"),
               ("acute_coronary_syndrome", "MACE"), ("atrial_fibrillation", "AF recurrence"),
               ("hypertension", "Renal outcomes"), ("hypertension", "Medication side effects")}
BURDEN = {compile_kw("af burden").pattern}
PCI = {compile_kw(k).pattern for k in ("pci", "percutaneous coronary", "cabg", "coronary artery bypass")}
AF_REC = re.compile(r"(recurrence|recurrent|freedom|free)\b.{0,40}\b(atrial (fibrillation|tachyarrhythmia|arrhythmia|"
                    r"flutter|tachycardia)|af\b)|atrial (fibrillation|arrhythmia|tachyarrhythmia)[^|]{0,20}\brecurren")
CV_STROKE = re.compile(r"\b(cardiovascular|cardiac|cv)[ -](death|mortality)|\bstroke")


def main():
    records = {}
    for name in ("ctgov_cardiovascular", "ctgov_condition_supplement"):
        with gzip.open(D / f"{name}.csv.gz", "rt", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                records[r["nct_id"]] = r
    with gzip.open(D / "classified_trials.csv.gz", "rt", encoding="utf-8") as f:
        trials = list(csv.DictReader(f))

    n, narrow, only = Counter(), Counter(), Counter()
    af_missed = cad_missed = 0
    for t in trials:
        conds = t["conditions"].split("|")
        r = records[t["nct_id"]]
        titles = split(r["primary_outcomes"]) + split(r["secondary_outcomes"])
        hits = {(c, name, p.pattern) for c in conds for name, _cat, pats in PATTERNS[c]["core"]
                for p in pats if any(p.search(m) for m in titles)}
        assert bool(hits) == (t["core"] == "1")
        keep = any((c, name) not in NARROW_DROP for c, name, _ in hits)
        for g in ["all"] + conds:
            n[g] += 1
            narrow[g] += keep
        if hits:
            only["af_burden"] += all(p in BURDEN for *_, p in hits)
            only["pci_cabg"] += all(p in PCI for *_, p in hits)
        if "atrial_fibrillation" in conds and not hits:
            af_missed += any(AF_REC.search(m) for m in titles)
        if "acute_coronary_syndrome" in conds and not hits:
            cad_missed += any(CV_STROKE.search(m) for m in titles)

    lab = json.loads((D / "handcheck_ai_labels.json").read_text())
    yes = set(lab["A_listed_concept_yes"])
    by_id = {t["nct_id"]: t for t in trials}
    cells = {c: Counter() for c in CONDS}
    for i in lab["A_ids"]:
        for c in by_id[i]["conditions"].split("|"):
            key = ("t" if (by_id[i]["core"] == "1") == (i in yes) else "f") + ("p" if by_id[i]["core"] == "1" else "n")
            cells[c][key] += 1
    check = {}
    for c, v in cells.items():
        pos = v["tp"] + v["fn"]
        check[c] = {**{k: v[k] for k in ("tp", "fp", "fn", "tn")},
                    "sensitivity_pct": round(100 * v["tp"] / pos, 1),
                    "sensitivity_ci95": [round(x, 1) for x in wilson(v["tp"], pos)]}

    out = {"narrow_list": {g: {"k": narrow[g], "n": n[g], "pct": round(100 * narrow[g] / n[g], 1)} for g in n},
           "counted_only_by": dict(only), "af_not_counted_with_recurrence_wording": af_missed,
           "coronary_not_counted_with_cv_death_or_stroke": cad_missed, "check_by_condition": check}
    (D / "posthoc.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
