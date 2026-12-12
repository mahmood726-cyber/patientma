"""Fetch ClinicalTrials.gov records for query.cond=cardiovascular (same query as the original draft),
keeping the fields needed to define denominators. Public API v2; generic client name."""
import csv, gzip, json, time, urllib.parse, urllib.request, datetime, pathlib

OUT = pathlib.Path(__file__).resolve().parent.parent / "data"
BASE = "https://clinicaltrials.gov/api/v2/studies"

def get(url):
    for i in range(6):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "registry-audit/1.0"})
            with urllib.request.urlopen(req, timeout=120) as r:
                return json.load(r)
        except Exception as e:
            print("retry", i, e, flush=True); time.sleep(5 * (i + 1))
    raise SystemExit("API failed")

def row(s):
    p = s.get("protocolSection", {}); d = p.get("designModule", {}); st = p.get("statusModule", {})
    di = d.get("designInfo", {}); om = p.get("outcomesModule", {})
    ivs = p.get("armsInterventionsModule", {}).get("interventions", [])
    cb = s.get("derivedSection", {}).get("conditionBrowseModule", {})
    j = lambda xs: "|".join(x.replace("|", "/") for x in xs if x)
    return {
        "nct_id": p.get("identificationModule", {}).get("nctId", ""),
        "study_type": d.get("studyType", ""),
        "primary_purpose": di.get("primaryPurpose", ""),
        "allocation": di.get("allocation", ""),
        "phases": j(d.get("phases", [])),
        "status": st.get("overallStatus", ""),
        "first_submit": st.get("studyFirstSubmitDate", ""),
        "first_post": st.get("studyFirstPostDateStruct", {}).get("date", ""),
        "start_date": st.get("startDateStruct", {}).get("date", ""),
        "enrollment": d.get("enrollmentInfo", {}).get("count", ""),
        "sponsor_class": p.get("sponsorCollaboratorsModule", {}).get("leadSponsor", {}).get("class", ""),
        "conditions": j(p.get("conditionsModule", {}).get("conditions", [])),
        "mesh_conditions": j([m.get("term", "") for m in cb.get("meshes", [])]),
        "primary_outcomes": j([o.get("measure", "") for o in om.get("primaryOutcomes", [])]),
        "secondary_outcomes": j([o.get("measure", "") for o in om.get("secondaryOutcomes", [])]),
        "intervention_types": j(sorted({i.get("type", "") for i in ivs})),
        "intervention_names": j([i.get("name", "") for i in ivs]),
    }

def main():
    ver = get("https://clinicaltrials.gov/api/v2/version")
    token, rows, total, pages = None, [], None, 0
    while True:
        q = {"query.cond": "cardiovascular", "pageSize": "1000", "countTotal": "true", "format": "json"}
        if token: q["pageToken"] = token
        data = get(BASE + "?" + urllib.parse.urlencode(q))
        total = total if total is not None else data.get("totalCount")
        rows += [row(s) for s in data.get("studies", [])]
        pages += 1
        if pages % 10 == 0: print(pages, len(rows), total, flush=True)
        token = data.get("nextPageToken")
        if not token: break
        time.sleep(0.3)
    assert len(rows) == total, (len(rows), total)
    assert len({r["nct_id"] for r in rows}) == len(rows)
    with gzip.open(OUT / "ctgov_cardiovascular.csv.gz", "wt", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    # Coverage check: how many records does a condition-specific query return?
    cov = {}
    for term in ["heart failure", "coronary disease", "atrial fibrillation", "hypertension"]:
        d = get(BASE + "?" + urllib.parse.urlencode({"query.cond": term, "pageSize": "1", "countTotal": "true"}))
        cov[term] = d.get("totalCount")
    meta = {"retrieved_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(), "api_version": ver,
            "query": {"query.cond": "cardiovascular"}, "n": total, "condition_specific_counts": cov}
    (OUT / "fetch_meta.json").write_text(json.dumps(meta, indent=2))
    print(json.dumps(meta))

main()
