#!/usr/bin/env python3
"""Build a deterministic 526-target research manifest; source leads are not provenance."""
import argparse
import csv
import io
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"sourcing/provenance_research_manifest.csv"
COLS=["target_id","title","target_type","world_id","image_status","priority",
      "research_route","search_query","initial_source_url","review_status"]

def load(path):
    with (ROOT/path).open(encoding="utf-8-sig",newline="") as f:
        return list(csv.DictReader(f))

def build():
    rows=load("images/requirements.csv")+load("images/staged_requirements.csv")
    if len({r["target_id"] for r in rows})!=len(rows):
        raise ValueError("Duplicate image target IDs in canonical input")
    out=[]
    for r in rows:
        kind=r["target_type"]
        route=("HISTORICAL_PERIOD_OBJECT_REFERENCE" if kind=="original_motif"
               else "PUBLISHER_OR_ARCHIVE_ORIGINAL" if kind in
               {"fictional_character","character_collective","staged_character"}
               else "ORIGINAL_PHOTOGRAPH_ARCHIVE")
        query=(r["title"].strip()+" "+("period object historical catalog original photograph"
               if kind=="original_motif" else "original archival image creator photographer rights"))
        out.append({
            "target_id":r["target_id"],"title":r["title"],"target_type":kind,
            "world_id":r["world_id"],"image_status":r["image_status"],
            "priority":"0" if r["image_status"]=="SOURCE_CANDIDATE" else
                       "1" if kind=="original_motif" else "2",
            "research_route":route,"search_query":query,
            "initial_source_url":r["image_page_url"],
            "review_status":"MANUAL_REVIEW_REQUIRED"
        })
    output=io.StringIO(newline="")
    writer=csv.DictWriter(output,fieldnames=COLS,quoting=csv.QUOTE_ALL,lineterminator="\n")
    writer.writeheader()
    writer.writerows(out)
    return output.getvalue(), {"targets":len(rows),"unique_targets":len({r["target_id"] for r in rows}),
                               "unapproved":len(out),"route_breakdown":{
                                   k:sum(r["research_route"]==k for r in out)
                                   for k in sorted({r["research_route"] for r in out})}}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--check",action="store_true")
    args=p.parse_args()
    content,metrics=build()
    if args.check:
        ok=OUT.exists() and OUT.read_text(encoding="utf-8")==content
    else:
        OUT.parent.mkdir(exist_ok=True,parents=True)
        OUT.write_text(content,encoding="utf-8")
        ok=True
    print(json.dumps({"result":"PASS" if ok else "FAIL","metrics":metrics},ensure_ascii=False))
    return 0 if ok else 1

if __name__=="__main__":
    raise SystemExit(main())
