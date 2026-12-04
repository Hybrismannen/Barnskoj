#!/usr/bin/env python3
"""Validate external primary-source leads without promoting any image or rights statuses."""
import csv
import json
from pathlib import Path
from urllib.parse import urlparse
ROOT=Path(__file__).resolve().parents[1]
def read(path):
    with (ROOT/path).open(encoding="utf-8-sig",newline="") as f: return list(csv.DictReader(f))
def main():
    allowed={r["target_id"] for p in ("images/requirements.csv","images/staged_requirements.csv") for r in read(p)}
    leads=read("sourcing/provenance_research_leads.csv")
    errors=[]
    seen=set()
    for r in leads:
        key=(r["target_id"],r["source_url"])
        if key in seen: errors.append("Duplicate lead "+str(key))
        seen.add(key)
        if r["target_id"] not in allowed: errors.append("Unknown target "+r["target_id"])
        u=urlparse(r["source_url"])
        if u.scheme!="https" or not u.netloc: errors.append("Unsafe URL "+r["target_id"])
        if r["review_status"]!="SOURCE_LEAD_ONLY" or r["rights_status"]!="HOLD":
            errors.append("Unreviewed source was falsely promoted: "+r["target_id"])
    print(json.dumps({"result":"PASS" if not errors else "FAIL","source_leads":len(leads),
                      "targets_with_leads":len(set(r["target_id"] for r in leads)),
                      "verified_images_from_leads":0,"errors":errors},ensure_ascii=False,indent=2))
    return bool(errors)
if __name__=="__main__": raise SystemExit(main())
