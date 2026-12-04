# WP05 — Commons candidate research execution, 2026-12-04

**Mode:** Pre-gate research evidence. **Not** image provenance confirmation, licensing or production release.

## Completed run

- Canonical requirements searched: **526 of 526** unique `target_id` values
- GitHub Actions batches: **12**, all SUCCESS; no reported API search errors
- Wikimedia Commons file candidate rows: **993** (UNVERIFIED_CANDIDATE)
- Targets with at least one Commons file search hit: **498**
- Targets without a Commons file hit: **28**
- Automated lightweight triage of results: **23 non-image files** excluded from image examination; **44 suspected derivatives** flagged (keyword-based cosplay/fan-art/costume/statue etc.); **926 other candidates** still need exact-asset identity examination
- Original-image provenance accepted by canonical register: **0 / 526**
- Commercial/production image rights granted: **0**
- Canonical `images/requirements.csv` and `images/staged_requirements.csv` have **not** been auto-promoted or modified

The Wikimedia Commons API `generator=search` with `prop=imageinfo&iiprop=url|extmetadata` supplied file-page pointers, author/credit strings and licence metadata. Search matches may be different works, cosplay, fan-art or unrelated files; even a Commons licence does not clear franchise/IP rights. Therefore metadata extraction is evidence *for candidate triage only*, never sufficient for `SOURCE_CONFIRMED`.

## Job history and retained source artifacts

Each completed run has an independent downloadable CSV under **Actions > run > Artifacts**:

| Run number | GitHub Actions run | Target offset | Requested maximum |
| --- | --- | ---: | ---: |
| 1 | [47248904881](https://github.com/Hybrismannen/Barnskoj/actions/runs/47248904881) | 0 | 12 |
| 2 | [47249012328](https://github.com/Hybrismannen/Barnskoj/actions/runs/47249012328) | 12 | 50 |
| 3 | [47249012716](https://github.com/Hybrismannen/Barnskoj/actions/runs/47249012716) | 62 | 50 |
| 4 | [47249012753](https://github.com/Hybrismannen/Barnskoj/actions/runs/47249012753) | 112 | 50 |
| 5 | [47249182314](https://github.com/Hybrismannen/Barnskoj/actions/runs/47249182314) | 162 | 50 |
| 6 | [47249182435](https://github.com/Hybrismannen/Barnskoj/actions/runs/47249182435) | 212 | 50 |
| 7 | [47249182561](https://github.com/Hybrismannen/Barnskoj/actions/runs/47249182561) | 262 | 50 |
| 8 | [47249329065](https://github.com/Hybrismannen/Barnskoj/actions/runs/47249329065) | 312 | 50 |
| 9 | [47249329435](https://github.com/Hybrismannen/Barnskoj/actions/runs/47249329435) | 362 | 50 |
| 10 | [47249329822](https://github.com/Hybrismannen/Barnskoj/actions/runs/47249329822) | 412 | 50 |
| 11 | [47249480480](https://github.com/Hybrismannen/Barnskoj/actions/runs/47249480480) | 462 | 50 |
| 12 | [47249480623](https://github.com/Hybrismannen/Barnskoj/actions/runs/47249480623) | 512 | 50 (14 targets remaining) |

**Artifact retention:** 30 days from the respective run. A 1,021-row consolidated CSV and aggregate JSON were produced for the requesting conversation; the 993 candidates plus 28 no-hit records are not a licensable image catalogue.

## Next acceptance

For each candidate, identify the exact historic original, image creator/photographer and archival object or edition; verify its visual correspondence and original source. Maintain separate licence/IP review. Escalate only individually evidenced source rows to `SOURCE_CONFIRMED` and independently validate each transition. No automated source promotion, proxy licence inference, rights-clearance or publication.

**Guardrails:** `devops/PRE_WP_STATUS.json` remains `BLOCKED` until all 526 canonical provenance records pass the existing validator; Wiki publication was independently verified in WP04 and must not be re-gated by this research.
