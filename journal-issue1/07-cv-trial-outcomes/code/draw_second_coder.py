"""Draw the fresh condition-stratified sample for independent human coding (see SECOND_CODER.md).

Frame: analysed trials (data/classified_trials.csv.gz) with exactly ONE of the four conditions, excluding the 100
trials of AI-checked sample A. 100 trials per condition, seed 20261211, sorted by NCT ID before drawing.
Writes (UTF-8 with BOM for Excel):
  data/second_coder_sheet_blank.csv  what coders receive: registered conditions and full outcome titles; NO matcher result
  data/second_coder_key.csv          matcher result per trial; keep away from coders until both have finished
Run once. Re-running with the same data reproduces identical files.
"""
import csv, gzip, json, random
from analyze import ROOT, CONDS

csv.field_size_limit(10 ** 8)
D = ROOT / "data"
SEED, N = 20261211, 100


def safe(s):  # spreadsheet formula-injection guard
    return "'" + s if s[:1] in ("=", "+", "@", "\t", "\r") else s


def main():
    records = {}
    for name in ("ctgov_cardiovascular", "ctgov_condition_supplement"):
        with gzip.open(D / f"{name}.csv.gz", "rt", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                records[r["nct_id"]] = r
    with gzip.open(D / "classified_trials.csv.gz", "rt", encoding="utf-8") as f:
        trials = list(csv.DictReader(f))
    used = set(json.loads((D / "handcheck_ai_labels.json").read_text())["A_ids"])
    rows, key = [], []
    for c in CONDS:
        frame = sorted((t for t in trials if t["conditions"] == c and t["nct_id"] not in used), key=lambda t: t["nct_id"])
        assert len(frame) >= N, (c, len(frame))
        for t in random.Random(f"{SEED}-{c}").sample(frame, N):
            rows.append((c, t))
    random.Random(SEED).shuffle(rows)  # coders should not see conditions in blocks
    head = ["no", "nct_id", "assigned_condition", "registered_conditions", "primary_outcome_titles",
            "secondary_outcome_titles"]
    coder = ["condition_ok_0_1", "concept_present_0_1", "concepts_found_list", "counted_only_on_setting_0_1", "notes"]
    with open(D / "second_coder_sheet_blank.csv", "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(head + [f"coder1_{x}" for x in coder] + [f"coder2_{x}" for x in coder] + ["consensus_concept_present_0_1"])
        for i, (c, t) in enumerate(rows, 1):
            r = records[t["nct_id"]]
            w.writerow([i, t["nct_id"], c, safe(r["conditions"]), safe(r["primary_outcomes"]),
                        safe(r["secondary_outcomes"])] + [""] * (2 * len(coder) + 1))
    with open(D / "second_coder_key.csv", "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["no", "nct_id", "assigned_condition", "matcher_listed_concept_0_1", "matcher_concepts"])
        for i, (c, t) in enumerate(rows, 1):
            w.writerow([i, t["nct_id"], c, t["core"], t["outcomes_matched"]])
    print("rows", len(rows))


if __name__ == "__main__":
    main()
