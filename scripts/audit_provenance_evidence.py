#!/usr/bin/env python3
"""Read-only evidence-package validation for 526 original-image provenance targets.

Does not edit canonical images, grant licence rights or publish media.
Submission fields carry human attestations; passing structural validation is
not proof that source truth has been independently verified by this script.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
from collections import Counter
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
FIELDS = (
    "evidence_id","target_id","source_page_url","exact_original_file_url",
    "creator_or_photographer","archive_object_reference",
    "visual_identity_evidence_url","visual_identity_notes",
    "source_examination_notes","original_creation_or_capture_date",
    "reviewer","independent_verifier","reviewed_at","verified_at",
    "original_image_identity_attested","source_document_examined",
    "rights_review_status","rights_document_url","human_decision_ref"
)
NON_AUTHORISING = {"PENDING","HOLD","UNREVIEWED","NOT_REQUESTED"}
def read(path):
    with path.open(encoding="utf-8-sig",newline="") as fp:
        return list(csv.DictReader(fp))

def https(value):
    p=urlparse(value.strip())
    return p.scheme=="https" and bool(p.hostname) and not p.username and not p.password

def timestamp(value):
    try:
        x=dt.datetime.fromisoformat(value.replace("Z","+00:00"))
        return x.tzinfo is not None
    except ValueError:
        return False

def evidence_check(row):
    miss=[]
    for field in ("evidence_id","source_page_url","exact_original_file_url",
                  "creator_or_photographer","archive_object_reference",
                  "visual_identity_evidence_url","visual_identity_notes",
                  "source_examination_notes","reviewer","independent_verifier",
                  "reviewed_at","verified_at"):
        if not (row.get(field) or "").strip():
            miss.append(field)
    for field in ("source_page_url","exact_original_file_url","visual_identity_evidence_url"):
        if row.get(field) and not https(row[field]):
            miss.append(field+":invalid_https")
    for field in ("reviewed_at","verified_at"):
        if row.get(field) and not timestamp(row[field]):
            miss.append(field+":invalid_timestamp")
    if row.get("reviewer") and row["reviewer"] == row.get("independent_verifier"):
        miss.append("independent_verifier_must_differ")
    if row.get("original_image_identity_attested")!="YES":
        miss.append("original_image_identity_not_attested")
    if row.get("source_document_examined")!="YES":
        miss.append("source_document_not_examined")
    if row.get("rights_review_status","HOLD") not in {"HOLD","NOT_REQUESTED","IN_REVIEW","CLEARED_WITH_DECISION"}:
        miss.append("invalid_rights_review_status")
    if row.get("rights_review_status")=="CLEARED_WITH_DECISION" and not (
        row.get("rights_document_url") and https(row["rights_document_url"])
        and row.get("human_decision_ref")):
        miss.append("rights_clearance_lacks_documented_decision")
    # Rights have an independent legal process and NEVER contribute to provenance package readiness.
    return sorted(set(miss))

def audit(root=ROOT):
    canonical = read(root/"images/requirements.csv")+read(root/"images/staged_requirements.csv")
    submissions = read(root/"sourcing/provenance_evidence_submissions.csv")
    ids=[r["target_id"] for r in canonical]
    duplicate_targets=[k for k,n in Counter(ids).items() if n>1]
    ids_set=set(ids)
    submissions_ids=[r["evidence_id"] for r in submissions]
    duplicate_evidence=[k for k,n in Counter(submissions_ids).items() if n>1 or not k]
    unknown=sorted({r["target_id"] for r in submissions if r["target_id"] not in ids_set})
    issues={}
    packages={}
    for record in submissions:
        target=record["target_id"]
        eid=record["evidence_id"]
        if target not in ids_set:
            continue
        missing=evidence_check(record)
        issues[eid or "(blank)"]=missing
        packages.setdefault(target,[]).append((eid,missing))
    eligible={tid: next((eid for eid,problems in entries if not problems),None)
              for tid,entries in packages.items()}
    passed=sorted(tid for tid,eid in eligible.items() if eid is not None)
    canonical_qualified=sum(r["image_status"] in
        {"SOURCE_CONFIRMED","RIGHTS_REVIEWED","APPROVED_FOR_DESIGN"}
        and r["identity_confirmation"]=="CONFIRMED"
        and r["source_examination"]=="VERIFIED"
        and all(r[k] for k in ("image_page_url","creator","source_archive_reference"))
        for r in canonical)
    return {
        "schema":"barnskoj.provenance-evidence-audit/v1",
        "read_only":True,
        "total_targets":len(ids),
        "unique_target_ids":len(ids_set),
        "evidence_submissions":len(submissions),
        "evidence_packages_structurally_complete":len(passed),
        "canonical_original_provenance_confirmed":canonical_qualified,
        "source_requirements_remaining":len(ids)-canonical_qualified,
        "reviewable_target_ids":passed,
        "duplicate_target_ids":sorted(duplicate_targets),
        "duplicate_evidence_ids":sorted(duplicate_evidence),
        "unknown_evidence_target_ids":unknown,
        "submitted_evidence_issues":issues,
        "production_release_authorized":False,
        "automatic_canonical_promotion":False,
        "limitations":"Evidence checks validate human attestations and URLs structurally only. Every original and license must still be examined by authorised reviewers."
    }

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root",type=Path,default=ROOT)
    parser.add_argument("--require-all-packages",action="store_true")
    parser.add_argument("--require-coverage",action="store_true")
    args=parser.parse_args()
    state=audit(args.root)
    print(json.dumps(state,indent=2,ensure_ascii=False))
    if state["duplicate_target_ids"] or state["duplicate_evidence_ids"] or state["unknown_evidence_target_ids"]:
        return 1
    if args.require_coverage and state["unique_target_ids"]!=526:
        return 1
    if args.require_all_packages and state["evidence_packages_structurally_complete"]!=state["total_targets"]:
        return 2
    return 0
if __name__=="__main__":
    raise SystemExit(main())
