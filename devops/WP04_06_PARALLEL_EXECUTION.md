# WP04–WP06 — DevOps execution checkpoint

**Updated:** 2026-12-04
**Scope:** Repository maintenance and read-only preflight verification. This document confers no licence, production authorization or admission of new WPs.

## WP04 — Wiki publication: completed
- [PR #2](https://github.com/Hybrismannen/Barnskoj/pull/2) is merged to `main`.
- Wiki pages were published and Git remote commit independently compared in [successful run #18](https://github.com/Hybrismannen/Barnskoj/actions/runs/47247375329); source-of-truth attestation: `devops/WIKI_PUBLICATION.json`.
- Verified Wiki remote SHA: `9fcbd0d3aacd5aea901367bed3d94ddb811a3144`.
- The working publisher uses the repository-scoped GitHub Actions token with `contents: write`. No personal token is required.

## WP05 — Research-source discovery: completed, provenance HOLD
- [PR #3](https://github.com/Hybrismannen/Barnskoj/pull/3) merged the 526-target research manifest, source leads, audit tools, and batch candidate discovery workflow.
- On 2026-12-04, 12 GitHub Actions searches covered 526/526 targets and produced 993 **unverified** Wikimedia Commons file candidates; 28 targets had no Commons search hit. See `devops/WP05_COMMONS_DISCOVERY_2026-12-04.md` and per-run retained artifacts.
- Candidate matches, institutionally sourced leads, licence strings and images are **not** per-target confirmation of the correct original, photographer, institution or reproduction rights.
- Canonical provenance is 0/526 confirmed (517 `MISSING`, 9 `SOURCE_CANDIDATE`), now an **optional progressive research backlog**, not a prerequisite for developing the repository.
- Do not use any candidate file in a commercial design without the separate item-level rights decision.

## WP06 — Production review: implemented and verified on main
- [PR #4](https://github.com/Hybrismannen/Barnskoj/pull/4) was merged to `main` and provides `scripts/production_preflight.py`, contract tests and the `devops/RUNBOOK.md` usage guide.
- [WP06 on-main run #3](https://github.com/Hybrismannen/Barnskoj/actions/runs/47256015927) SUCCESS, with downloadable JSON evidence. Report: Wiki=true, images=0/526, activities missing human reviews=3/3, recorded rights decisions=0, canonical gate=BLOCKED, strict mode exit=2 (expected), publication granted=NO.
- `production_preflight.py` recomputes canonical upstream preconditions and inspects all prototype activities for four human review gates (rights, print, accessibility, human release review).
- The 2026-12-04 Director revision removed the all-library pre-WP gate. `--require-ready` assesses repository work readiness and no longer requires 526 verified sources.
- The report must always keep `activity_publication_approved=false` and `central_CDX_admission_verified_by_this_script=false`.
- `READY_FOR_WORK` permits repository/content development, **not** rights clearance, asset publishing or commercial distribution.

## Next acceptance
1. Keep permanent source leads and candidate research separate from canonical confirmed-provenance rows.
2. Independently document per-original image, creator, archive reference, actual file identity, and any restrictions.
3. Rebuild and validate the derived status with `scripts/check_wp_prerequisites.py` and `scripts/doctor.py`; verify the preflight strict exit code.
4. New repository work can be developed without full historic-library verification. Before actual publication/distribution, review the **images and assets used in that product** plus human QA and rights approvals.

**WP06 DevOps implementation:** COMPLETE. **Repository work:** READY_FOR_WORK. **Production/release state:** NOT_APPROVED pending product-specific review. No publication or commercial licence implied by successfully running WP06 or CI.
