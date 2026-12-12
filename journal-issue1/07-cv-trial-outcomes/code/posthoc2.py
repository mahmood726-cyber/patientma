"""Post hoc analysis (10 December 2026; counting rule corrected 12 December 2026): which listed concepts drive each condition's share.

Does not change the main analysis or the term list. Output: data/posthoc2.json.
For each condition and each patient-important concept: trials with a title matching the concept ("n_any") and
trials counted ONLY because of that concept ("n_sole": no other concept of any applicable list matched).
"""
import csv, gzip, json, sys
from collections import Counter

sys.dont_write_bytecode = True
from analyze import ROOT, PATTERNS, split  # noqa: E402

csv.field_size_limit(10 ** 8)
D = ROOT / "data"


def main():
    records = {}
    for name in ("ctgov_cardiovascular", "ctgov_condition_supplement"):
        with gzip.open(D / f"{name}.csv.gz", "rt", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                records[r["nct_id"]] = r
    with gzip.open(D / "classified_trials.csv.gz", "rt", encoding="utf-8") as f:
        trials = list(csv.DictReader(f))
    n_cond, any_c, sole_c = Counter(), Counter(), Counter()
    counted = Counter()
    for t in trials:
        conds = t["conditions"].split("|")
        r = records[t["nct_id"]]
        titles = split(r["primary_outcomes"]) + split(r["secondary_outcomes"])
        hits = {(c, name) for c in conds for name, _cat, pats in PATTERNS[c]["core"]
                if any(p.search(m) for p in pats for m in titles)}
        assert bool(hits) == (t["core"] == "1")
        for c in conds:
            n_cond[c] += 1
            mine = {h for h in hits if h[0] == c}
            for h in mine:
                any_c[h] += 1
            if len({n for _, n in hits}) == 1:  # one concept by name, even if two conditions list it
                for h in mine:
                    sole_c[h] += 1
            if hits:
                counted[c] += 1
    out = {}
    for c in n_cond:
        out[c] = {"n": n_cond[c], "counted": counted[c], "concepts": {}}
        for (cc, name), k in sorted(any_c.items(), key=lambda x: -x[1]):
            if cc == c:
                out[c]["concepts"][name] = {"n_any": k, "pct_any": round(100 * k / n_cond[c], 1),
                                            "n_sole": sole_c[(cc, name)],
                                            "pct_sole": round(100 * sole_c[(cc, name)] / n_cond[c], 1)}
    by_name = Counter()  # distinct trials counted on one concept only, pooled by concept name
    for t in trials:
        r = records[t["nct_id"]]
        titles = split(r["primary_outcomes"]) + split(r["secondary_outcomes"])
        names = {name for c in t["conditions"].split("|") for name, _cat, pats in PATTERNS[c]["core"]
                 if any(p.search(m) for p in pats for m in titles)}
        if len(names) == 1:
            by_name[next(iter(names))] += 1
    out["sole_by_concept_name"] = dict(by_name.most_common())
    (D / "posthoc2.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
    for c, v in out.items():
        if c == "sole_by_concept_name":
            print(c, v)
            continue
        print(c, v["n"], v["counted"])
        for name, d in v["concepts"].items():
            print("   ", name, d)


if __name__ == "__main__":
    main()
