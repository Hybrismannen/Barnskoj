# Barnskoj — FFOS Director Experience pilot rollout record

**Date:** 2026-12-04  
**Source systems:** [FFOS Director Experience #139](https://github.com/Motherpher/FFOS/issues/139), [merged source PR #141](https://github.com/Motherpher/FFOS/pull/141)  
**Destination:** `Hybrismannen/Barnskoj`  
**Scope:** navigation and read-only source-status projection. This is a **repository-native** implementation, not import of the FFOS Next.js control plane.

## What was implemented

1. **Task-first repository home**: the main README now leads with a six-zone work/decision/risk/source/evidence orientation before deep catalogue architecture.
2. **Barnskoj Director entry**: [START_HERE.md](START_HERE.md) provides audience-specific workflows for researcher, editor, producer and source reviewer. All decisions link back to pre-existing canonical sources, without duplication of approval.
3. **Read-only status tool**: `python scripts/director_status.py [--json]` projects the checked-in source ledgers without writing, refreshing externally, asserting live state or creating a work package.
4. **Fail-closed tests**: `tests/test_director_workspace.py` asserts provenance/grade totals and prevents inconsistent readiness; it checks local links, exact source snapshot and presence of the six task zones. Existing `.github/workflows/catalog-validation.yml` runs all `tests/` on PRs, so this pilot needs no new automation authority.

## Why this repository needs an adaptation

FFOS has a protected Next.js Director shell and source-linked control-plane entry. Barnskoj does **not** presently have a deployed web interface, role-aware live source adapter or action server. Copying FFOS's React shell, credentials, operational counters, CDX actions or internal ProjectHub model would invent an application and authority not present in the Barnskoj architecture.

The source-based GitHub navigation is immediately usable when merged. The status command is locally runnable and its values are inspectable in the source files.

### No-go boundaries

- **No new content WP**. `devops/PRE_WP_STATUS.json` retains **BLOCKED** for prospective content/development work rounds until remote Wiki verification and complete provenance of 526 requested images. The pilot modifies neither source ledger.
- **No Wiki write or publication**. `wiki-src/`, the remote Wiki, Wiki workflow and attestation ledger remain unchanged.
- **No production publishing**. The three SVG prototypes stay unaccepted for public distribution; production and licensing statuses remain untouched.
- **No central CDX/FFOS control**. Existing local CDX anchor remains declared/unverified; FFOS/Pius commands are not imported.
- **No copy of the FFOS colour palette into Barnskoj**. The source docs are Markdown; Barnskoj has an independent T1 Brand House binding. No visual asset/style overrides.
- **No invented queue or role entitlements**. GitHub Issues/PRs are source-backed access-controlled work surfaces, not proofs of Director approval or current decisions.

## Source hierarchy

| Domain | Source of truth | What the pilot does |
| --- | --- | --- |
| Cultural reference | `catalog/source/`, evidence ledgers | Links, never edits |
| Creative motifs | `creative/*.json` | Links, never equates concepts with assets |
| Graph/status snapshot | `discovery/metrics.json` (generated) | Reads, never writes |
| WP readiness | `devops/PRE_WP_STATUS.json` (computed) | Reads exact state, rejects inconsistent READY claim |
| Rights/release | `rights/` and `production/RELEASE_GATE.md` | Links, does not authorise |
| Wiki | `wiki-src/`, separate remote Wiki repo | Links to process, no publishing |
| CDX | `.cdx/anchor.json`, central CDX owner | Explicit NOT_VERIFIED, no integration effect |

## Checks and acceptance

**Checks to run in PR CI:** the existing Barnskoj catalogue integrity workflow (all existing data, wiki, rights, production and test gates); Brand House guard (T1 source/document applicability); CDX anchor audit as configured. Independently validate the new script by `python scripts/director_status.py --json` and the new tests via `python -m unittest tests/test_director_workspace.py` or `python -m unittest discover -s tests -v`.

**Source-level success:** README and guide link correctly; all six task zones have exact source owners; JSON/Markdown status reflects canonical snapshots without rights or approval inflation; no new publication effects; all applicable CI checks pass.

**Not claimed:** usability observation by real contributors, GitHub Wiki remote publication, image rights resolution, new WP admission, production deployment, or live integrated FFOS dashboard.

**Rollout disposition:** this is a **pilot**, not an estate-wide template decision. Review real Barnskoj use before duplicating its form into other independent repositories.
