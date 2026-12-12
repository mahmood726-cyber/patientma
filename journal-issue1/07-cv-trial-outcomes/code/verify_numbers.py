"""Check the headline numbers in manuscript.md against the saved result files. Exit status 1 on any mismatch."""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
D = ROOT / "data"
MD = (ROOT / "manuscript.md").read_text(encoding="utf-8")
read = lambda n: json.loads((D / n).read_text(encoding="utf-8"))
R, H, P, P2 = (read(n) for n in ("results.json", "handcheck_results.json", "posthoc.json", "posthoc2.json"))
n_ok, bad = 0, []


def true(cond, label):
    global n_ok
    if cond:
        n_ok += 1
    else:
        bad.append(label)


def has(fragment, label):
    true(fragment in MD, f"{label}: not found: {fragment}")


k = lambda x: f"{x['k']:,} ({x['pct']:.1f}%)"
fl, pr, bc = R["flow"], R["primary"], R["by_condition"]
C = ["acute_coronary_syndrome", "heart_failure", "atrial_fibrillation", "hypertension"]
pct = lambda c: f"{bc[c]['core']['pct']:.1f}"

# abstract
has(f"Of {fl['records']:,} records, {fl['analysed']:,} trials were analysed", "flow")
has(f"was detected in {k(pr['core']).replace('%', '%')}, including {k(pr['core_primary'])} among primary", "primary")
has(f"{k(pr['surrogate_only'])} matched surrogate terms only and {k(pr['neither'])} neither", "surrogate")
has(f"{pct('heart_failure')}% in heart failure, {pct('acute_coronary_syndrome')}% in coronary disease, "
    f"{pct('atrial_fibrillation')}% in atrial fibrillation and {pct('hypertension')}% in hypertension", "by condition")
se, sp = H["sensitivity"], H["specificity"]
has(f"sensitivity was {se['pct']}% (95% CI {se['ci95'][0]} to {se['ci95'][1]}) and specificity {sp['pct']:.1f}% ({sp['ci95'][0]} to {sp['ci95'][1]})", "accuracy")
has(f"lowered the overall share to {P['narrow_list']['all']['pct']}%", "narrow")
top = list(P2["sole_by_concept_name"])[:4]
true(top == ["Quality of life", "MACE", "Symptom burden", "Medication side effects"], f"abstract ranking: {top}")
has("Quality of life, major adverse events, symptoms and medicine side effects were the concepts most often", "ranking text")

# Table 2
for c, label in zip(C, ["Coronary disease", "Heart failure", "Atrial fibrillation or flutter", "Systemic hypertension"]):
    b = bc[c]
    cells = [f"{b[x]['k']:,} ({b[x]['pct']:.1f})" for x in ("core", "core_primary", "surrogate_only", "neither", "qol")]
    has(f"| {label} | {b['n']:,} | " + " | ".join(cells) + " |", "Table 2 " + c)

# Table 7: every cell of both numeric columns, in row order
names = {"Quality of life": "Quality of life", "NYHA functional class": "NYHA functional class", "6-minute walk distance": "6-minute walk distance",
         "Symptom burden": "Symptom burden", "All-cause mortality": "All-cause mortality", "Heart failure hospitalisation": "Heart failure hospitalization",
         "Cardiovascular mortality": "Cardiovascular mortality", "Myocardial infarction": "Myocardial infarction", "Major adverse events": "MACE",
         "Revascularisation": "Revascularization", "Stent thrombosis": "Stent thrombosis", "Angina frequency": "Angina frequency",
         "Major bleeding": "Major bleeding", "Stroke or systemic embolism": "Stroke/systemic embolism", "Atrial fibrillation recurrence": "AF recurrence",
         "Medicine side effects": "Medication side effects", "Renal outcomes": "Renal outcomes", "Cardiovascular events": "Cardiovascular events"}
heads = {"Heart failure": "heart_failure", "Coronary disease": "acute_coronary_syndrome",
         "Atrial fibrillation or flutter": "atrial_fibrillation", "Systemic hypertension": "hypertension"}
table = MD.split("| Condition (trials) | Concept |")[1].split('"Counted only on this concept"')[0]
cond, rows = None, 0
for line in table.strip().split("\n")[2:]:
    cells = [x.strip() for x in line.strip().strip("|").split("|")]
    if not line.startswith("|"):
        continue
    if cells[0]:
        cond = heads[cells[0].split(" (")[0]]
    v = P2[cond]["concepts"][names[cells[1]]]
    true(cells[2] == f"{v['n_any']:,} ({v['pct_any']:.1f})" and cells[3] == f"{v['n_sole']:,} ({v['pct_sole']:.1f})", f"Table 7 {cond} {cells[1]}: {cells}")
    rows += 1
true(rows == 26, f"Table 7 rows {rows}")

# Table 7 text
g = lambda c, n: P2[c]["concepts"][n]
hf, cad, af, ht = "heart_failure", "acute_coronary_syndrome", "atrial_fibrillation", "hypertension"
has(f"accounted for {g(hf,'Quality of life')['n_sole']} heart failure trials ({g(hf,'Quality of life')['pct_sole']:.1f}%", "HF quality of life")
has(f"for {g(cad,'MACE')['n_sole']}, {g(cad,'Quality of life')['n_sole']} and {g(cad,'Revascularization')['n_sole']} coronary trials", "coronary")
for n in ("Medication side effects", "Quality of life", "Renal outcomes"):
    has(f"({g(ht,n)['n_sole']}{' trials' if n.startswith('Med') else ''}, {g(ht,n)['pct_sole']:.1f}%)", "HT " + n)
has(f"alone accounted for {g(ht,'All-cause mortality')['n_sole']} ({g(ht,'All-cause mortality')['pct_sole']:.1f}%)", "HT mortality")
three = [g(af, n)["n_sole"] for n in ("Stroke/systemic embolism", "Quality of life", "Symptom burden")]
has(f"each accounted for {min(three)} to {max(three)} trials and recurrence for {g(af,'AF recurrence')['n_sole']}", "AF")
acm = [P2[c]["concepts"]["All-cause mortality"]["pct_sole"] for c in heads.values()]
has(f"only reason for {min(acm):.1f}% to {max(acm):.1f}% of trials", "discussion mortality range")

# post hoc settings, sample check
o = P["counted_only_by"]
has(f"{o['pci_cabg']} were counted only because", "PCI")
has(f"{P['af_not_counted_with_recurrence_wording']} had a title with recurrence", "AF recurrence wording")
has(f"{P['coronary_not_counted_with_cv_death_or_stroke']} mentioned cardiovascular death or stroke", "CV death")
s = P["hypertension_counted_only_on_setting_wording"]
has(f"{s['stroke_volume_or_work']} hypertension trials were counted only because \"stroke\"", "stroke volume")
has(f"and {s['renal_setting_wording']} only because \"renal\"", "renal wording")
a, b = H["reader_share"], H["matcher_share"]
has(f"at {a['pct']:.0f}% (95% CI {a['ci95'][0]:.0f} to {a['ci95'][1]:.0f}), against {b['pct']:.0f}%", "reader share")

# prior review (external source: PubMed abstract of PMID 21041324, read 12 December 2026)
has("413 cardiovascular randomised trials published in 10 journals from 2005 to 2008", "Rahimi design")
has("in 93 (23%) and that 65 (16%) used", "Rahimi results")

abstract = MD.split("## Abstract")[1].split("## Introduction")[0]
words = len(re.sub(r"\*\*[A-Za-z]+:\*\*", "", abstract).split())
true(words <= 350, f"abstract {words} words")
body, refs = MD.split("## References")
nums = [int(x) for x in re.findall(r"^(\d+)\. ", refs, re.M)]
true(nums == list(range(1, 14)), "13 references in order")
first = []
for grp in re.findall(r"\[(\d[\d,\-]*)\]", body):
    for part in grp.split(","):
        lo, _, hi = part.partition("-")
        first += [i for i in range(int(lo), int(hi or lo) + 1) if i not in first]
true(first == list(range(1, 14)), f"citation order {first}")
for banned in ["SECOND_CODER", "REVIEW.md", "posthoc2.py", "at the review stage", "probably underestimate"]:
    true(banned not in MD, "banned text present: " + banned)

print(f"abstract words {words}; checks passed {n_ok}; mismatches {len(bad)}")
for x in bad:
    print("  ", x[:300])
sys.exit(1 if bad else 0)
