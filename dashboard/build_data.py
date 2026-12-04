#!/usr/bin/env python3
"""Deterministic read-only Barnskoj dashboard snapshot; no image bytes or content mutations."""
import argparse
import csv
import json
from pathlib import Path
from collections import defaultdict

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"dashboard/data.json"

def rows(p):
    with (ROOT/p).open(encoding="utf-8-sig",newline="") as file:
        return list(csv.DictReader(file))

def load(p):
    return json.loads((ROOT/p).read_text(encoding="utf-8"))

def split(x):
    return x.split(";") if x else []

def build(existing):
    search=rows("discovery/search.csv")
    nodes={x["node_id"]:x for x in rows("discovery/nodes.csv")}
    edges=defaultdict(list)
    for edge in rows("discovery/edges.csv"):
        edges[edge["from_id"]].append(edge)
    acts={x["activity_id"]:x for x in rows("production/activities.csv")}
    assets={x["asset_id"]:x for x in rows("production/assets.csv")}
    motifs={x["id"]:x for x in load("creative/motifs.json")}
    objects=[]
    for o in search:
        oid=o["node_id"]
        typ=o["node_type"]
        node=nodes.get(oid,{})
        act=acts.get(oid)
        motif=motifs.get(oid)
        relations=[]
        for r in edges.get(oid,[]):
            if r["relation"] in ("CATALOG_TOPIC","CATALOG_ERA_ASSOCIATION"):
                continue
            if len(relations)>=20:
                break
            relations.append({"relation":r["relation"],"to":r["to_id"],
                "provenance":r["provenance"],"rights_boundary":r["rights_boundary"]})
        activity=None
        if act:
            files=[]
            for asset_id in (act["asset_id"],act["solution_asset_id"]):
                if not asset_id:
                    continue
                asset=assets.get(asset_id)
                if asset:
                    files.append({"id":asset["asset_id"],"kind":asset["asset_kind"],
                        "path":asset["source_path"],"rights":asset["rights_status"],
                        "technical":asset["technical_qa"]})
            activity={"status":act["status"],"rights_review":act["rights_review"],
                "print_review":act["print_review"],
                "accessibility_review":act["accessibility_review"],
                "human_review":act["human_review"],"assets":files}
        objects.append({"id":oid,"name":o["name_sv"],"type":typ,
            "grade":o["research_grade"] or None,
            "stage":node.get("stage") or (motif.get("stage") if motif else None),
            "rights":node.get("rights_status") or (act.get("rights_review") if act else None) or (motif.get("rights_basis") if motif else None),
            "era":split(o["era_ids"]),"themes":split(o["theme_ids"]),
            "formats":split(o["format_ids"]),"collection":o["collection_id"] or None,
            "source":("records/"+oid+".md" if typ=="entity" else
                "creative/motifs.json" if typ=="original_motif_concept" else
                "production/activities.csv" if typ=="activity_prototype" else
                "catalog/decades/collections.csv" if typ=="book_collection" else
                "discovery/search.csv"),
            "relations":relations,"activity":activity,
            "warning":motif.get("identity_warning") if motif else None})
    metrics=load("discovery/metrics.json")
    gate=load("devops/PRE_WP_STATUS.json")
    if len([o for o in objects if o["type"]=="entity"])!=metrics["entities"]:
        raise ValueError("entity catalogue count mismatches metrics")
    if len([o for o in objects if o["type"]=="activity_prototype"])!=metrics["activity_prototypes"]:
        raise ValueError("prototypes mismatch metrics")
    if len([o for o in objects if o["type"]=="original_motif_concept"])!=metrics["original_motif_concepts"]:
        raise ValueError("motif count mismatches metrics")
    if gate["readiness"]=="READY" and (not gate["wiki_remote_publication_verified"] or gate["original_images_confirmed"]<gate["original_image_requirements"]):
        raise ValueError("false READY")
    return {"schema":"barnskoj.dashboard/v1",
        "source_revision":existing["source_revision"],
        "snapshot_date":existing["snapshot_date"],
        "source_kind":"REPOSITORY_SNAPSHOT","read_only":True,
        "public_deployment_authorised":False,
        "metrics":metrics,"gate":gate,"objects":objects}

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--check",action="store_true")
    args=parser.parse_args()
    existing=load("dashboard/data.json")
    if len(existing["source_revision"])!=40 or any(c not in "0123456789abcdef" for c in existing["source_revision"].lower()):
        raise SystemExit("invalid source revision")
    current=build(existing)
    if args.check:
        if current!=existing:
            raise SystemExit("Dashboard snapshot does not match canonical inputs; run dashboard/build_data.py after authorised source update")
        print("PASS — dashboard snapshot matches canonical source and read-only state")
    else:
        OUT.write_text(json.dumps(current,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
        print("Generated",len(current["objects"]),"read-only objects")
if __name__=="__main__":
    main()
