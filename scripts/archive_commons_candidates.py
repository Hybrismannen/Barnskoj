#!/usr/bin/env python3
"""Consolidate dated Commons search artifacts into a durable, unapproved registry.

Input 12 GitHub Actions artifact CSVs, one per run. This tool NEVER writes to
canonical image requirements or makes identity/licensing assertions.
"""
import argparse
import csv
import io
import json
from collections import Counter
from pathlib import Path
from urllib.parse import urlparse

ROOT=Path(__file__).resolve().parents[1]
RUN_IDS=[
    "47248904881","47249012328","47249012716","47249012753",
    "47249182314","47249182435","47249182561","47249329065",
    "47249329435","47249329822","47249480480","47249480623"
]
FIELDS=("target_id","title","search_query","commons_file_title","file_page_url",
        "original_file_url","artist_raw","credit_raw","license_short_name",
        "license_url","attribution_required","restrictions","source_timestamp",
        "finding_status","error")
EXTRA=("source_action_run_id","automated_triage","image_identity_verified",
       "provenance_verified","rights_approved")
NON_IMAGE=(".pdf",".ogg",".ogv",".webm",".mp3",".wav",".svgz",".djvu",".tif.pdf")
DERIVATIVE=("cosplay","fan art","fanart","costume","comic con","comic-con",
            "masquerade","sculpture","fan-made","replica","figurine","statue")

def normalize_csv_safe(value):
    s=str(value or "").replace("\r"," ").replace("\n"," ").strip()
    if s and s.lstrip()[:1] in ("=","+","-","@"):
        s="'"+s
    return s

def triage(row):
    if row["finding_status"]=="NO_HIT": return "NO_MATCH"
    if row["finding_status"]!="UNVERIFIED_CANDIDATE":return "QUERY_ERROR"
    name=row["commons_file_title"].lower()
    if any(name.endswith(e) for e in NON_IMAGE):
        return "EXCLUDE_NON_IMAGE"
    if any(w in name for w in DERIVATIVE):
        return "POSSIBLE_DERIVATIVE_REVIEW"
    return "REQUIRES_EXACT_ORIGINAL_REVIEW"

def consolidate(artifact_root):
    allrows=[]
    for run in RUN_IDS:
        path=artifact_root/run/"commons-candidates.csv"
        if not path.is_file():
            raise ValueError(f"Missing archived search artifact for run {run}")
        with path.open(encoding="utf-8-sig",newline="") as fp:
            rd=csv.DictReader(fp)
            if set(rd.fieldnames or [])!=set(FIELDS):
                raise ValueError(f"Unexpected candidate CSV columns: {run}")
            for item in rd:
                status=item["finding_status"]
                if status not in {"NO_HIT","UNVERIFIED_CANDIDATE","SEARCH_ERROR"}:
                    raise ValueError(f"Unexpected row status {run}: {status}")
                if status=="UNVERIFIED_CANDIDATE":
                    u=urlparse(item["file_page_url"])
                    if u.scheme!="https" or u.hostname!="commons.wikimedia.org":
                        raise ValueError("Invalid Commons original search result origin")
                item["source_action_run_id"]=run
                item["automated_triage"]=triage(item)
                item["image_identity_verified"]="NO"
                item["provenance_verified"]="NO"
                item["rights_approved"]="NO"
                allrows.append(item)
    ids={r["target_id"] for r in allrows}
    if len(ids)!=526:raise ValueError(f"Expected 526 unique targets, got {len(ids)}")
    if len(allrows)!=1021:raise ValueError(f"Expected 1021 result rows, got {len(allrows)}")
    counts=Counter(r["finding_status"] for r in allrows)
    if counts["UNVERIFIED_CANDIDATE"]!=993 or counts["NO_HIT"]!=28 or counts["SEARCH_ERROR"]:
        raise ValueError("Unexpected search-result baseline; reconcile before archiving")
    allrows.sort(key=lambda r:(r["target_id"],r["finding_status"],r["commons_file_title"]))
    return allrows

def generate_csv(rows):
    out=io.StringIO(newline="")
    writer=csv.DictWriter(out,fieldnames=FIELDS+EXTRA,
        quoting=csv.QUOTE_ALL,lineterminator="\n",extrasaction="ignore")
    writer.writeheader()
    for row in rows:
        writer.writerow({k:normalize_csv_safe(row.get(k,"")) for k in FIELDS+EXTRA})
    return out.getvalue()

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--artifact-root",type=Path,required=True)
    p.add_argument("--output",type=Path,default=ROOT/"sourcing/commons_candidate_registry.csv")
    p.add_argument("--summary",type=Path,default=ROOT/"sourcing/commons_candidate_summary.json")
    args=p.parse_args()
    rows=consolidate(args.artifact_root)
    counts=Counter(r["automated_triage"] for r in rows)
    ids_with_hit={r["target_id"] for r in rows if r["finding_status"]=="UNVERIFIED_CANDIDATE"}
    summary={
        "schema":"barnskoj.commons-candidates-archive/v1",
        "source_date":"2026-12-04",
        "artifact_run_ids":RUN_IDS,
        "targets_total":526,
        "targets_with_candidate":len(ids_with_hit),
        "targets_without_candidate":526-len(ids_with_hit),
        "candidate_rows":993,
        "total_rows":len(rows),
        "automated_triage_counts":dict(sorted(counts.items())),
        "verified_originals":0,
        "licensed_images":0,
        "canonical_status_updates":0,
        "scope":"read-only unverified Commons search discovery, not original-image approval"
    }
    args.output.parent.mkdir(exist_ok=True,parents=True)
    args.output.write_text(generate_csv(rows),encoding="utf-8")
    args.summary.write_text(json.dumps(summary,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(summary,ensure_ascii=False))
if __name__=="__main__":
    main()
