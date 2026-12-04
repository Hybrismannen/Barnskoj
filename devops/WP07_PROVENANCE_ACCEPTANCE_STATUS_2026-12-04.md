# Barnskoj – Pre-gate image provenance acceptance readiness
**Date:** 2026-12-04  
**Source-of-truth:** `images/requirements.csv`, `images/staged_requirements.csv`, `sourcing/provenance_acceptance_queue.csv`, `sourcing/commons_candidate_registry.csv`, `devops/PRE_WP_STATUS.json`  
**Scope:** Evidence readiness / pre-gate maintenance. This is **not** a newly admitted production WP.

## Completed
- [PR #7](https://github.com/Hybrismannen/Barnskoj/pull/7) implemented source-evidence acceptance infrastructure and was merged into main.
- Exactly **526 of 526** stable requirement IDs have an individually defined acceptance queue row, explicit missing-evidence reasons and source-lead linkage.
- Twelve 2026-12-04 Commons discovery artifacts were preserved in `sourcing/commons_candidate_registry.csv`: **993 unverified candidate file references**, 28 no-hits, 1,021 source result rows; every candidate preserves original run ID and remains identity=NO, provenance=NO, rights=NO.
- Reproducible filename-only triage on the archived file classified 19 non-images, 30 possible derivatives and 944 other candidate search hits requiring exact-image examination. The older investigative 23/44 heuristic tallies in WP05 are based on a different flagging policy and must not be interchanged with this deterministic archive.
- Eight precise museum/archival object-level leads were recorded as leads, not photographic original or reproduction licences.
- `scripts/audit_provenance_evidence.py` checks 526-target coverage, exact original file references, creator/archive reference, visual identity, dated examined sources and two distinct reviewers; it never grants release rights or updates canonical statuses.
- [WP07 on-main evidence audit](https://github.com/Hybrismannen/Barnskoj/actions/runs/47257051230) **SUCCESS**, with structured evidence report.
- [Commons archive execution](https://github.com/Hybrismannen/Barnskoj/actions/runs/47256930001) **SUCCESS**.

## Measured blockers
- Original-image provenance approved in canonical registry: **0 / 526**.
- Evidence submission packages satisfying structural acceptance: **0 / 526**.
- Missing creators, source/identity examinations and image-specific archive references remain substantive, not just missing fields in a software system.
- Human image-source examination and separately documented licence/IP permissions are required; neither the Commons search results nor museum-object records demonstrate these.
- Under the superseding 2026-12-04 Director decision, `devops/PRE_WP_STATUS.json` now reports `readiness=READY_FOR_WORK`. The Wiki remote publication is verified, and 526-source provenance is a **progressive, optional research backlog**. No automatic production/release authority.

## Exact path to progression
1. Inspect a real original image and its authoritative archive/publisher metadata for one target.
2. Enter evidence into `sourcing/provenance_evidence_submissions.csv` using the requirements in [the acceptance manual](../docs/ORIGINAL_IMAGE_PROVENANCE_ACCEPTANCE.md).
3. Have a separate examiner independently review the file/source and attest with a distinct identity and timestamp.
4. Run the evidence audit, examine each source record and only then promote an individually supported canonical image status to `SOURCE_CONFIRMED` in a reviewed change.
5. Seek and document item- and product-specific licensing for any reproduction; separate source confirmation from `APPROVED_FOR_DESIGN`.
6. Regenerate/validate the canonical gate and preserve HOLD until all source and human conditions pass.

**Conclusion:** Review infrastructure and durable research corpus are ready; 526 independent source examinations remain uncompleted but are **not prerequisites for repository/content work**. The research counter must remain 0/526 until actual supporting evidence is verified. Publication requires separate product-specific rights approval.
