"""Add studies that condition-specific queries retrieve but query.cond=cardiovascular does not.
Writes data/ctgov_condition_supplement.csv.gz (only the studies absent from the first extract)."""
import csv, gzip, json, time, urllib.parse, datetime
from pathlib import Path
import importlib.util

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("fetch_mod", HERE / "fetch.py")
src = (HERE / "fetch.py").read_text(encoding="utf-8").replace("\nmain()\n", "\n")
ns = {"__file__": str(HERE / "fetch.py")}
exec(compile(src, "fetch.py", "exec"), ns)
get, row, BASE, OUT = ns["get"], ns["row"], ns["BASE"], ns["OUT"]
TERMS = ["heart failure", "coronary artery disease", "myocardial infarction", "acute coronary syndrome",
         "atrial fibrillation", "atrial flutter", "hypertension"]

with gzip.open(OUT / "ctgov_cardiovascular.csv.gz", "rt", encoding="utf-8") as f:
    csv.field_size_limit(10**8)
    have = {r["nct_id"] for r in csv.DictReader(f)}
extra, totals = {}, {}
for term in TERMS:
    token = None
    while True:
        q = {"query.cond": term, "pageSize": "1000", "countTotal": "true", "format": "json"}
        if token: q["pageToken"] = token
        d = get(BASE + "?" + urllib.parse.urlencode(q))
        totals.setdefault(term, d.get("totalCount"))
        for s in d.get("studies", []):
            r = row(s)
            if r["nct_id"] not in have:
                extra[r["nct_id"]] = r
        token = d.get("nextPageToken")
        if not token: break
        time.sleep(0.3)
    print(term, totals[term], len(extra), flush=True)
rows = [extra[k] for k in sorted(extra)]
with gzip.open(OUT / "ctgov_condition_supplement.csv.gz", "wt", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
meta = {"retrieved_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "api_version": get("https://clinicaltrials.gov/api/v2/version"), "queries": totals, "added": len(rows)}
(OUT / "fetch_supplement_meta.json").write_text(json.dumps(meta, indent=2))
print(json.dumps(meta))
