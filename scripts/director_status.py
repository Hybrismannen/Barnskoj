#!/usr/bin/env python3
"""Read-only Barnskoj Director status projection from existing canonical/derived snapshots.

This tool does not write or generate datasets, assess evidence quality, grant rights,
publish Wiki pages, create work orders, or confer CDX/Director authority.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def snapshot(root: Path = ROOT) -> dict:
    metrics = json.loads((root / "discovery/metrics.json").read_text(encoding="utf-8"))
    gate = json.loads((root / "devops/PRE_WP_STATUS.json").read_text(encoding="utf-8"))
    grades = metrics.get("research_grades", {})
    grade_total = sum(int(grades.get(k, 0)) for k in ("Q0", "Q1", "Q2", "Q3"))
    entities = int(metrics["entities"])
    if grade_total != entities:
        raise ValueError(f"Research grade total {grade_total} != entity count {entities}")
    provenance = int(gate["original_images_confirmed"])
    needed = int(gate["original_image_requirements"])
    if not 0 <= provenance <= needed:
        raise ValueError("Invalid image provenance counters")
    readiness = gate["readiness"]
    if readiness not in ("BLOCKED", "READY"):
        raise ValueError("Unrecognised pre-WP gate state")
    wiki_verified = bool(gate["wiki_remote_publication_verified"])
    if readiness == "READY" and (not wiki_verified or provenance != needed):
        raise ValueError("Inconsistent READY claim: Wiki or provenance gate incomplete")

    return {
        "schema": "barnskoj.director_status/v1",
        "scope": "read_only_source_snapshot_not_live_provider_state",
        "sources": ["discovery/metrics.json", "devops/PRE_WP_STATUS.json"],
        "as_of_source_date": gate.get("reference_date"),
        "overview": {
            "research_entities": entities,
            "original_motif_concepts": int(metrics["original_motif_concepts"]),
            "activity_prototypes": int(metrics["activity_prototypes"]),
            "registered_assets": int(metrics["assets_registered"]),
            "published_print_assets": int(metrics["print_assets_published"]),
            "research_grades": {k: int(grades.get(k, 0)) for k in ("Q0", "Q1", "Q2", "Q3")},
        },
        "risks": {
            "new_work_round_gate": readiness,
            "wiki_remote_publication_verified": wiki_verified,
            "image_provenance_confirmed": provenance,
            "image_provenance_needed": needed,
            "blockers": list(gate.get("blockers", [])),
        },
        "systems": {
            "cdx_source_label": metrics.get("cdx_standing"),
            "runtime_verified": False,
            "product_release_granted": False,
        },
        "limits": [
            "This is a snapshot from checked-in files, not a live operational queue.",
            "A research source is not evidence or an image licence.",
            "The status projection cannot admit WPs, publish material or permit writes.",
        ],
    }


def to_markdown(data: dict) -> str:
    o, risk = data["overview"], data["risks"]
    grades = o["research_grades"]
    return "\n".join([
        "# Barnskoj — Director status (read-only)",
        "",
        f"**Snapshot source date:** {data['as_of_source_date'] or 'not recorded'} · **NOT LIVE**",
        "",
        "| Observation | Source snapshot |",
        "| --- | ---: |",
        f"| Reference entities | {o['research_entities']} |",
        f"| Original motif concepts (not images) | {o['original_motif_concepts']} |",
        f"| Activity prototypes (not published) | {o['activity_prototypes']} |",
        f"| Registered assets | {o['registered_assets']} |",
        f"| Published print assets | {o['published_print_assets']} |",
        f"| Q0 / Q1 / Q2 / Q3 | {grades['Q0']} / {grades['Q1']} / {grades['Q2']} / {grades['Q3']} |",
        "",
        f"**Pre-new-WP gate:** {risk['new_work_round_gate']}",
        f"**Wiki remote verified:** {str(risk['wiki_remote_publication_verified']).lower()}",
        f"**Complete image provenance:** {risk['image_provenance_confirmed']} / {risk['image_provenance_needed']}",
        "",
        "**Open blockers from source:**",
        *[f"- {x}" for x in risk["blockers"]],
        "",
        "This read-only view makes no rights, publication or CDX admission decisions.",
        "Canonical inputs: discovery/metrics.json and devops/PRE_WP_STATUS.json.",
    ]) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="Print source snapshot as JSON")
    args = parser.parse_args()
    state = snapshot()
    print(json.dumps(state, ensure_ascii=False, indent=2) if args.json else to_markdown(state), end="" if not args.json else "\n")


if __name__ == "__main__":
    main()
