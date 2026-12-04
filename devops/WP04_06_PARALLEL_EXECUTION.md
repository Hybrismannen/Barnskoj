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
- The canonical pre-WP gate remains 0/526 confirmed original-image provenance, with 517 `MISSING`, 9 `SOURCE_CANDIDATE`.
- Do not use any candidate file in a commercial design without the separate item-level rights decision.

## WP06 — Production review: implemented and verified on main
- [PR #4](https://github.com/Hybrismannen/Barnskoj/pull/4) was merged to `main` and provides `scripts/production_preflight.py`, contract tests and the `devops/RUNBOOK.md` usage guide.
- [WP06 on-main run #3](https://github.com/Hybrismannen/Barnskoj/actions/runs/47256015927) SUCCESS, with downloadable JSON evidence. Report: Wiki=true, images=0/526, activities missing human reviews=3/3, recorded rights decisions=0, canonical gate=BLOCKED, strict mode exit=2 (expected), publication granted=NO.
- `production_preflight.py` recomputes canonical upstream preconditions and inspects all prototype activities for four human review gates (rights, print, accessibility, human release review).
- The `--require-ready` strict mode returns exit 2 while the 526 provenance records remain unverified, independently of the already verified Wiki.
- The report must always keep `activity_publication_approved=false` and `central_CDX_admission_verified_by_this_script=false`.
- A `READY_FOR_HUMAN_WP_REVIEW` result, if reached after independent image provenance confirmation, is **only eligibility for a human review** and never constitutes publication permission.

## Next acceptance
1. Keep permanent source leads and candidate research separate from canonical confirmed-provenance rows.
2. Independently document per-original image, creator, archive reference, actual file identity, and any restrictions.
3. Rebuild and validate the derived status with `scripts/check_wp_prerequisites.py` and `scripts/doctor.py`; verify the preflight strict exit code.
4. Only after the verified source evidence and separate human decisions can a new WP or an activity be considered for approval.

**WP06 DevOps implementation:** COMPLETE; **production state:** HOLD. No publication or commercial licence implied by successfully running WP06 or CI.
