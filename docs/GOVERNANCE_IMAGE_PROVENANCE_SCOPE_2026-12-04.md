# Barnskoj — Director decision: 526 image-source research is not a repository-work prerequisite

**Decision date:** 2026-12-04  
**Authority:** Explicit Director instruction: remove the strict global provenance requirement; retain source citation as potentially relevant progressive research, not a prerequisite for working with the repository or its content.  
**Status:** EFFECTIVE — supersedes the global 526/Wiki prerequisite adopted 2026-11-20, while retaining historical ledger and provenance work.

## Allowed without completing the 526 reference-image register

- Repository development, commits, branches, reviews, work packages, tests, documentation and research.
- Creating, editing and analysing text, historical/cultural content, schemas, datasets, creative concepts and internally held drafts.
- Producing *original* illustrations and prototypes subject to ordinary originality/IP review before release.
- Adding or improving image source references gradually, for relevant assets, where this improves evidence and long-term quality.

**Neither all 526 source confirmations nor Wiki publication is a global prerequisite** for this work. `0/526` remains a valid research metric and must not be interpreted as a repository-work prohibition.

## Controls retained at the moment of actual usage or release

- Verify provenance, creators, origin and actual licensing **for the specific image or work used** if its identity, rights or source are relevant to the intended use.
- Protect third-party character, franchise, photograph, illustration and derivative rights.
- Keep publication and sale subject to existing `production/RELEASE_GATE.md`: rights, technical and accessibility QA, human review and documented source/asset ownership.
- Do not interpret approved internal work as permission to republish copied reference images.
- Existing fact-level HARP source checks and technical integrity checks remain intact.

## Implementation and observability

- `scripts/check_wp_prerequisites.py --require-ready` now tests **repository work readiness**; it does not demand 526/526 image provenance or a Wiki remote SHA.
- `devops/PRE_WP_STATUS.json` reports `READY_FOR_WORK` separately from `production_release_readiness=NOT_APPROVED`.
- `scripts/production_preflight.py` reports review status for activities without granting release authorization.
- `scripts/director_status.py` distinguishes research backlog from publication rights.
- `sourcing/provenance_acceptance_queue.csv`, `commons_candidate_registry.csv`, image registers and original object leads are preserved as research material. They are **not deleted or falsified**.
- Optional `scripts/audit_provenance_evidence.py --require-all-packages` can still measure a full-coverage research project but is never a mandatory precondition for repository work.

**Decision precedence:** This policy supersedes obsolete statements of a blanket 526/Wiki source gate in older checkpoints or exception memos; those documents retain their historical role.
