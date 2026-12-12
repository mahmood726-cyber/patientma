"""Sample check of the matcher.

data/handcheck_sample_A.csv (100 analysed trials, seed 20261208) and _B_round1.csv (100 not-assessed, seed 20261209)
were drawn with the first version of the condition rules; their label columns are left blank for human coding.
draw : writes data/handcheck_sample_B_round2.csv (seed 20261210) after the rules were extended
score: reads data/handcheck_ai_labels.json and writes data/handcheck_results.json
"""
import csv, gzip, json, random, sys
from pathlib import Path
from analyze import ROOT, conditions_corrected, split, classify, wilson

csv.field_size_limit(10 ** 8)
D = ROOT / "data"


def load():
    rows = {}
    for name in ("ctgov_cardiovascular", "ctgov_condition_supplement"):
        with gzip.open(D / f"{name}.csv.gz", "rt", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                rows[r["nct_id"]] = r
    return rows


def draw_not_assessed(rows):
    trials = sorted((r for r in rows.values() if r["study_type"] == "INTERVENTIONAL" and r["status"] != "WITHDRAWN"
                     and (r["primary_outcomes"] or r["secondary_outcomes"])
                     and not conditions_corrected(r["conditions"])), key=lambda r: r["nct_id"])
    return random.Random(20261210).sample(trials, 100)


def draw():
    """Second not-assessed sample, drawn after the condition rules were extended."""
    with open(D / "handcheck_sample_B_round2.csv", "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["no", "nct_id", "conditions", "should_be_included"])
        for i, r in enumerate(draw_not_assessed(load()), 1):
            c = r["conditions"]
            w.writerow([i, r["nct_id"], "'" + c if c.startswith(("=", "+", "@")) else c, ""])


def prop(k, n):
    lo, hi = wilson(k, n)
    return {"k": k, "n": n, "pct": round(100 * k / n, 1) if n else None,
            "ci95": [round(lo, 1), round(hi, 1)] if n else None}


def score():
    rows = load()
    lab = json.loads((D / "handcheck_ai_labels.json").read_text())
    yes_a, yes_c = set(lab["A_listed_concept_yes"]), set(lab["A_condition_wrong"])
    tp = fp = fn = tn = 0
    disagree = {"matcher_only": [], "reader_only": []}
    for i, r in enumerate((rows[x] for x in lab["A_ids"]), 1):
        conds = conditions_corrected(r["conditions"])
        auto = bool(classify(split(r["primary_outcomes"]) + split(r["secondary_outcomes"]), conds)[0])
        ref = r["nct_id"] in yes_a
        tp += auto and ref; fp += auto and not ref; fn += (not auto) and ref; tn += (not auto) and not ref
        if auto and not ref: disagree["matcher_only"].append([i, r["nct_id"]])
        if ref and not auto: disagree["reader_only"].append([i, r["nct_id"]])
    out = {"table": {"tp": tp, "fp": fp, "fn": fn, "tn": tn},
           "sensitivity": prop(tp, tp + fn), "specificity": prop(tn, tn + fp), "ppv": prop(tp, tp + fp),
           "npv": prop(tn, tn + fn), "reader_share": prop(tp + fn, 100), "matcher_share": prop(tp + fp, 100),
           "condition_label_correct": prop(100 - len(yes_c), 100),
           "not_assessed_missed_round1": prop(len(lab["B_round1_should_be_included"]), 100),
           "round1_missed_now_included": sum(bool(conditions_corrected(rows[x]["conditions"]))
                                             for x in lab["B_round1_should_be_included"]),
           "not_assessed_missed_round2": prop(len(lab["B_round2_should_be_included"]), 100), "disagreements": disagree}
    (D / "handcheck_results.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    {"draw": draw, "score": score}[sys.argv[1]]()
