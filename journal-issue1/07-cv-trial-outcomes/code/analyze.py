"""Re-analysis for 'What do cardiovascular trials register as outcomes?'.

Input : data/ctgov_cardiovascular.csv.gz (fetch.py: query.cond=cardiovascular, as in the original draft)
        data/ctgov_condition_supplement.csv.gz (fetch_supplement.py: condition-specific queries)
        code/original/ (unmodified copies of the original project code and keyword list)
Output: data/results.json, data/classified_trials.csv.gz
No random numbers. Standard library only.

Denominator rule (the point of the re-analysis): whether a trial registers a listed
outcome can only be judged for conditions that have a list. Trials outside the four
listed conditions are "not assessed", never "failed". Observational studies and
withdrawn studies (nobody enrolled) are not trials of the question and are excluded.
"""
import csv
import gzip
import json
import math
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "code" / "original" / "shared"))
import outcome_classifier as OC  # noqa: E402  unmodified original
from composite_detector import detect_composite, decompose_composite  # noqa: E402

csv.field_size_limit(10 ** 8)
TAX = json.loads((ROOT / "code" / "original" / "shared" / "comet_outcomes.json").read_text())
CONDS = ["heart_failure", "acute_coronary_syndrome", "atrial_fibrillation", "hypertension"]
CUTOFF_ORIGINAL = "2026-04-01"  # retrieval date of the original draft

# ---------------------------------------------------------------- corrected rules
SPELL = [("hospitalisation", "hospitalization"), ("ischaemic", "ischemic"), ("haemorrhage", "hemorrhage"),
         ("dyspnoea", "dyspnea"), ("oedema", "edema"), ("revascularisation", "revascularization"),
         ("remodelling", "remodeling")]
WHOLE_WORD = {"mi", "qol", "saq", "mace", "pci", "cabg", "hfh", "bnp", "ehra", "nyha", "sbp", "dbp", "pwv",
              "abpm", "kccq", "mlhfq", "lvef", "lvedv", "lvesv", "esrd", "6mwt", "6mwd", "afeqt", "eq5d",
              "sf36", "hstnt", "la size", "ef change", "af effect"}


def norm(text):
    text = text.lower()
    for a, b in SPELL:
        text = text.replace(a, b)
    return text


def compile_kw(keyword):
    k = norm(keyword.strip())
    tail = r"s?\b" if k in WHOLE_WORD else ""
    return re.compile(r"\b" + re.escape(k) + tail)


PATTERNS = {c: {kind: [(o["name"], o["category"], [compile_kw(k) for k in o["keywords"]])
                       for o in TAX[c][kind + "_outcomes"]] for kind in ("core", "surrogate")}
            for c in CONDS}

QOL_KW = ["quality of life", "qol", "kccq", "kansas city cardiomyopathy", "eq-5d", "eq5d", "euroqol", "mlhfq",
          "minnesota living", "saq", "seattle angina", "sf-36", "sf36", "afeqt", "af effect"]
QOL = [compile_kw(k) for k in QOL_KW]
BROAD_DEATH = re.compile(r"\b(mortality|death|deaths|died|survival)\b")

COND_RULES = {
    "heart_failure": r"\b(heart failure|cardiac failure|hfref|hfpef|hfmref)",
    "acute_coronary_syndrome": r"\b(acute coronary|myocardial infarction|unstable angina|nstemi\b|stemi\b|"
                               r"coronary artery disease|coronary heart disease|ischemic heart|"
                               r"coronary disease|coronary (artery )?(stenos[ie]s|occlusion|atherosclerosis|"
                               r"arteriosclerosis|chronic total occlusion)|myocardial ischemia|angina pectoris|"
                               r"(stable|refractory|microvascular) angina|angina, stable)",
    "atrial_fibrillation": r"\b(atrial fibrillation|atrial flutter|af\b|afib)",
    "hypertension": r"\b(hypertension|high blood pressure|elevated blood pressure)",
}
COND_RE = {k: re.compile(v) for k, v in COND_RULES.items()}
NOT_SYSTEMIC = re.compile(r"\b(pulmonary(\s+arter\w+)?|portal|ocular|intra-?ocular|intra-?cranial|intra-?abdominal)"
                          r"\s+hypertension|hypertension,?\s+(pulmonary|portal|ocular|intracranial)")


def conditions_corrected(conditions_text):
    out = []
    items = [norm(x) for x in conditions_text.split("|")]
    for c in CONDS:
        for item in items:
            if c == "hypertension":
                item = NOT_SYSTEMIC.sub(" ", item)
            if COND_RE[c].search(item):
                out.append(c)
                break
    return out


MESH = {
    "heart_failure": {"Heart Failure", "Heart Failure, Systolic", "Heart Failure, Diastolic"},
    "acute_coronary_syndrome": {"Acute Coronary Syndrome", "Myocardial Infarction", "Angina, Unstable",
                                "Coronary Artery Disease", "Coronary Disease", "Myocardial Ischemia",
                                "ST Elevation Myocardial Infarction", "Non-ST Elevated Myocardial Infarction",
                                "Anterior Wall Myocardial Infarction", "Inferior Wall Myocardial Infarction"},
    "atrial_fibrillation": {"Atrial Fibrillation", "Atrial Flutter"},
    "hypertension": {"Hypertension", "Essential Hypertension", "Hypertensive Crisis", "Masked Hypertension",
                     "White Coat Hypertension", "Hypertension, Malignant", "Hypertension, Renovascular"},
}


def conditions_mesh(mesh_text):
    terms = set(mesh_text.split("|"))
    return [c for c in CONDS if terms & MESH[c]]


def classify(measures, conds):
    """measures: list of normalised strings. Returns (set of (name, category) listed
    patient-important outcomes, set of listed surrogate names). Every list entry is
    tested against every measure, so one measure can match several outcomes."""
    core, surr = set(), set()
    for c in conds:
        for m in measures:
            for name, cat, pats in PATTERNS[c]["core"]:
                if any(p.search(m) for p in pats):
                    core.add((name, cat))
            for name, _cat, pats in PATTERNS[c]["surrogate"]:
                if any(p.search(m) for p in pats):
                    surr.add(name)
    return core, surr


def split(text):
    return [norm(x.strip()) for x in text.split("|") if x.strip()]


def wilson(k, n, z=1.959963984540054):
    if n == 0:
        return (None, None)
    p = k / n
    d = 1 + z * z / n
    mid = (p + z * z / (2 * n)) / d
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (100 * (mid - half), 100 * (mid + half))


def era(start):
    if not start:
        return "Not stated"
    y = int(start[:4])
    for hi, label in ((1999, "Before 2000"), (2004, "2000-2004"), (2009, "2005-2009"), (2014, "2010-2014"),
                      (2019, "2015-2019")):
        if y <= hi:
            return label
    return "2020 onwards"


def share(rows, key):
    n = len(rows)
    k = sum(1 for r in rows if r[key])
    return {"n": n, "k": k, "pct": round(100 * k / n, 1) if n else None}


MEASURES = ["core", "core_primary", "surrogate_only", "neither", "qol", "hard"]


def summarise(rows):
    return {"n": len(rows), **{m: share(rows, m) for m in MEASURES}}


def original_run(rows):
    """Apply the unmodified original classifier exactly as analyze_gaps.py does."""
    tally = Counter()
    by = {}
    for t in rows:
        det = OC._detect_condition(t["conditions"])
        res = OC.classify_trial(t["primary_outcomes"], t["secondary_outcomes"], det or t["conditions"])
        cond = det or "other"
        g = by.setdefault(cond, Counter())
        for c in (tally, g):
            c["n"] += 1
            c["core"] += res["core_count"] > 0
            c["pro"] += res["has_PRO"]
            c["gap_x1e4"] += round(res["gap_score"] * 1e4)

    def fin(c):
        n = c["n"]
        return {"n": n, "core": c["core"], "pct_core": round(100 * c["core"] / n, 1), "pro": c["pro"],
                "pct_pro": round(100 * c["pro"] / n, 1), "mean_gap": round(c["gap_x1e4"] / 1e4 / n, 4)}

    mapped = Counter()
    for k, c in by.items():
        if k != "other":
            mapped.update(c)
    return {"all": fin(tally), "mapped_only": fin(mapped), "by_condition": {k: fin(v) for k, v in by.items()}}


def original_composites(rows):
    tot = mixed = core = surr = 0
    trials = 0
    for t in rows:
        det = OC._detect_condition(t["conditions"])
        hit = False
        for m in t["primary_outcomes"].split("|"):
            m = m.strip()
            if not m or not detect_composite(m)["is_composite"]:
                continue
            tot += 1
            hit = True
            if det:
                d = decompose_composite(m, det)
                if d["mixed_relevance"]:
                    mixed += 1
                else:
                    s = {c["classification"] for c in d["components"] if c["classification"] != "unclassified"}
                    core += s == {"core"}
                    surr += s == {"surrogate"}
        trials += hit
    return {"composite_measures": tot, "trials_with_composite_primary": trials, "mixed": mixed,
            "pure_core": core, "pure_surrogate": surr}


def build(rows, cond_fn):
    out = []
    for t in rows:
        conds = cond_fn(t)
        if not conds:
            continue
        prim, sec = split(t["primary_outcomes"]), split(t["secondary_outcomes"])
        if not prim and not sec:
            continue
        core, surr = classify(prim + sec, conds)
        core_p, _ = classify(prim, conds)
        allm = prim + sec
        out.append({
            "nct_id": t["nct_id"], "conds": conds,
            "core": bool(core), "core_primary": bool(core_p),
            "surrogate_only": not core and bool(surr), "neither": not core and not surr,
            "qol": any(p.search(m) for p in QOL for m in allm),
            "hard": any(cat in ("survival", "hospitalization", "clinical_event", "composite", "safety")
                        for _, cat in core),
            "core_broad": bool(core) or any(BROAD_DEATH.search(m) for m in allm),
            "names": sorted({n for n, _ in core}),
            "phase": t["phases"] or "Not stated", "sponsor": t["sponsor_class"] or "Not stated",
            "era": era(t["start_date"]), "itypes": t["intervention_types"].split("|") if t["intervention_types"] else [],
            "t": t,
        })
    return out


def strata(rows, field, multi=False):
    groups = {}
    for r in rows:
        for key in (r[field] if multi else [r[field]]):
            groups.setdefault(key, []).append(r)
    return {k: summarise(v) for k, v in sorted(groups.items(), key=lambda kv: -len(kv[1]))}


def main():
    with gzip.open(ROOT / "data" / "ctgov_cardiovascular.csv.gz", "rt", encoding="utf-8") as f:
        records = list(csv.DictReader(f))
    with gzip.open(ROOT / "data" / "ctgov_condition_supplement.csv.gz", "rt", encoding="utf-8") as f:
        extra = list(csv.DictReader(f))
    cv_ids = {r["nct_id"] for r in records}
    assert not cv_ids & {r["nct_id"] for r in extra}
    res = {"retrieval": json.loads((ROOT / "data" / "fetch_meta.json").read_text()),
           "retrieval_supplement": json.loads((ROOT / "data" / "fetch_supplement_meta.json").read_text())}

    old = [r for r in records if r["first_post"] and r["first_post"] <= CUTOFF_ORIGINAL]
    res["original_code"] = {"all_records_2026_12": original_run(records), "posted_by_2026_04_01": original_run(old)}
    res["original_composites"] = {"all_records_2026_12": original_composites(records),
                                  "posted_by_2026_04_01": original_composites(old)}

    # ----- flow (primary population: both extracts together)
    n_cv_records = len(records)
    records = records + extra
    types = Counter(r["study_type"] or "Not stated" for r in records)
    interventional = [r for r in records if r["study_type"] == "INTERVENTIONAL"]
    trials = [r for r in interventional if r["status"] != "WITHDRAWN"]
    mapped = [r for r in trials if conditions_corrected(r["conditions"])]
    with_outcomes = [r for r in mapped if split(r["primary_outcomes"]) or split(r["secondary_outcomes"])]
    res["flow"] = {"records_cardiovascular_query": n_cv_records, "records_added_by_condition_queries": len(extra),
                   "analysed_from_supplement": sum(r["nct_id"] not in cv_ids for r in with_outcomes),
                   "records": len(records), "study_types": dict(types), "interventional": len(interventional),
                   "withdrawn": len(interventional) - len(trials), "trials": len(trials),
                   "not_in_listed_conditions": len(trials) - len(mapped), "mapped": len(mapped),
                   "mapped_without_outcomes": len(mapped) - len(with_outcomes), "analysed": len(with_outcomes)}

    # ----- primary analysis
    main_rows = build(trials, lambda t: conditions_corrected(t["conditions"]))
    assert len(main_rows) == len(with_outcomes)
    res["primary"] = summarise(main_rows)
    res["by_condition"] = strata(main_rows, "conds", multi=True)
    res["multi_condition_trials"] = sum(len(r["conds"]) > 1 for r in main_rows)
    res["by_phase"] = strata(main_rows, "phase")
    res["by_sponsor"] = strata(main_rows, "sponsor")
    res["by_era"] = strata(main_rows, "era")
    res["by_intervention_type"] = strata(main_rows, "itypes", multi=True)
    res["by_condition_era"] = {c: strata([r for r in main_rows if c in r["conds"]], "era") for c in CONDS}
    res["outcome_names"] = {c: Counter(n for r in main_rows if c in r["conds"]
                                       for n, _ in classify(split(r["t"]["primary_outcomes"]) +
                                                            split(r["t"]["secondary_outcomes"]), [c])[0])
                            for c in CONDS}

    # ----- sensitivity analyses (share with >=1 listed patient-important outcome)
    def line(label, rows, key="core"):
        d = {"analysis": label, "overall": share(rows, key)}
        for c in CONDS:
            d[c] = share([r for r in rows if c in r["conds"]], key)
        return d

    strict = [r for r in main_rows
              if r["t"]["allocation"] == "RANDOMIZED" and r["t"]["primary_purpose"] in ("TREATMENT", "PREVENTION")
              and r["t"]["phases"] not in ("EARLY_PHASE1", "PHASE1")]
    mesh_rows = build(trials, lambda t: conditions_mesh(t["mesh_conditions"]))
    old_rows = [r for r in main_rows if r["t"]["first_post"] <= CUTOFF_ORIGINAL]
    sens = [line("Primary analysis", main_rows),
            line("Primary outcomes only", main_rows, "core_primary"),
            line("Also counting any mention of mortality, death or survival", main_rows, "core_broad"),
            line("Randomised treatment or prevention trials, excluding phase 1", strict),
            line("Conditions assigned from registry MeSH terms", mesh_rows),
            line("Records first posted by 1 April 2026", old_rows),
            line("Cardiovascular query only (original retrieval)", [r for r in main_rows if r["nct_id"] in cv_ids])]
    # original matching rules on the corrected study population, original single-condition assignment
    orig_rows = []
    for t in trials:
        det = OC._detect_condition(t["conditions"])
        if not det or not (t["primary_outcomes"] or t["secondary_outcomes"]):
            continue
        r = OC.classify_trial(t["primary_outcomes"], t["secondary_outcomes"], det)
        orig_rows.append({"conds": [det], "core": r["core_count"] > 0})
    sens.append(line("Original matching code, same study population", orig_rows))
    res["sensitivity"] = sens

    not_mapped = [r for r in trials if not conditions_corrected(r["conditions"])]
    res["not_assessed_top_conditions"] = Counter(
        c.strip().lower() for r in not_mapped for c in r["conditions"].split("|") if c.strip()).most_common(25)
    pah = [r for r in trials if "hypertension" in (OC._detect_condition(r["conditions"]) or "")
           and "hypertension" not in conditions_corrected(r["conditions"])]
    res["original_hypertension_rows_removed_by_correction"] = len(pah)

    (ROOT / "data" / "results.json").write_text(json.dumps(res, indent=2))
    cols = ["nct_id", "conditions", "core", "core_primary", "surrogate_only", "neither", "qol", "hard",
            "core_broad", "outcomes_matched"]
    with gzip.open(ROOT / "data" / "classified_trials.csv.gz", "wt", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(cols)
        for r in main_rows:
            w.writerow([r["nct_id"], "|".join(r["conds"])] + [int(r[k]) for k in cols[2:-1]] + ["|".join(r["names"])])

    print(json.dumps({k: res[k] for k in ("flow", "primary", "multi_condition_trials",
                                          "original_hypertension_rows_removed_by_correction")}, indent=1))
    print(json.dumps(res["original_code"], indent=1))
    print(json.dumps(res["original_composites"]))
    for s in sens:
        print(s["analysis"], {k: (v["pct"], v["n"]) for k, v in s.items() if k != "analysis"})
    for key in ("by_condition", "by_phase", "by_sponsor", "by_era", "by_intervention_type"):
        print("==", key)
        for k, v in res[key].items():
            print(f"  {k:28s} n={v['n']:6d} " + " ".join(f"{m}={v[m]['pct']}" for m in MEASURES))
    print(res["not_assessed_top_conditions"])


if __name__ == "__main__":
    main()
