# WP04–WP06 parallel DevOps execution checkpoint

**Execution scope:** Parallel pre-gate maintenance; no new WP admission or publishing authorization.

## WP04 — Wiki publication
- `ops/wp04-wiki-verify` / [PR #2](https://github.com/Hybrismannen/Barnskoj/pull/2): more precise missing-token diagnosis, no silent fallback to the default GitHub token, remote Git SHA validation and workflow summary.
- [2026-12-04 diagnostic](https://github.com/Hybrismannen/Barnskoj/actions/runs/47236810041): **FAIL** before Wiki clone; workflow reports `BARNSKOJ_WIKI_TOKEN is missing`.
- **External dependency:** repository owner must provide a valid Wiki Git write credential as the `BARNSKOJ_WIKI_TOKEN` GitHub Actions secret. No secret is to be inserted into source control, PRs or chat.
- **Release status:** `BLOCKED_AUTH`; remote Wiki commit SHA not attested.

## WP05 — Individual image provenance
- `ops/wp05-provenance-audit` / [PR #3](https://github.com/Hybrismannen/Barnskoj/pull/3): read-only per-image audit, deterministic 526-row research manifest, verified-source *lead* register with referential tests.
- 485 cultural reference entities + 32 original concept requirements + 9 staged candidates = **526 targets**.
- Official institutional records located for Sesame Street original puppets at the Smithsonian (Cookie Monster nmah_1449002, Oscar nmah_1182904, Bert nmah_1448973, Ernie nmah_1448974, Grover nmah_1444763); Jim Henson Company archives document early Michael Frith Fraggle design work. These are exact object/design-source **leads**, not proofs of rights to reproduce a particular photograph/illustration.
- Source records are deliberately left as `SOURCE_LEAD_ONLY`/`HOLD` until a specifically identified file, photographer/artist, archive ID and rights are independently examined.
- **Release status:** the canonical image gate remains **0/526 provenance complete** until verified records are promoted by evidence and `scripts/check_wp_prerequisites.py --require-ready` passes.

## WP06 — Production review
- `ops/wp06-release-preflight` / [PR #4](https://github.com/Hybrismannen/Barnskoj/pull/4): preflight diagnostics, tests and instructions.
- All three PRs remain **Draft**. `main` is not overwritten or marked ready.
- Automated integrity checks are distinct from source truth, Wiki-remote SHA attestation, per-image rights and human production approval.
- **Release status:** `BLOCKED`, both upstream prerequisites pending; no commercial licence or public activity release inferred.

## Strict next acceptance
1. Add Wiki write secret privately via GitHub Settings → Secrets and variables → Actions.
2. Run `wiki-publish.yml`, observe successful remote SHA, independently attest in `devops/WIKI_PUBLICATION.json`.
3. Individually investigate and confirm original-image provenance in all 526 canonical image records; regenerate rights/Wiki/readiness derived views, run `scripts/doctor.py`.
4. Only after external evidence and `--require-ready` passes request human WP approval. Copyright and activity publishing still require separate documented decisions.

**Integrity rule:** neither a sourced URL nor passing CI is an image licence or a valid remote publication attestation.
