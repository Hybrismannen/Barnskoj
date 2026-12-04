# Barnskoj – WP07: Acceptance pathway for 526 image-provenance targets

**Scope:** Technical/evidentiary preparation for qualified human approval. NOT approval of original-image provenance or commercial rights.

## Current evidence baseline

- Canonical requirement rows: 526 (485 reference entities + 32 original motifs + 9 staged candidates).
- Current canonical original-image provenance: **0 / 526**. Wiki remote verified.
- Per-target missing-data inventory: [provenance_acceptance_queue.csv](../sourcing/provenance_acceptance_queue.csv).
- 526 official/candidate research targets: [provenance_research_manifest.csv](../sourcing/provenance_research_manifest.csv).
- 993 Wikimedia Commons file search hits were retrieved across 12 Actions batches. They are **candidates, not confirmed originals**. All 12 artifacts were archived durably in [commons_candidate_registry.csv](../sourcing/commons_candidate_registry.csv), preserving individual source-run IDs, links, metadata and NO/NO/NO identity/provenance/rights markers. [Archive summary](../sourcing/commons_candidate_summary.json) records 526 targets, 993 leads, 28 no-hits, 19 filename-identified non-images and 30 possible derivatives. Original 30-day run artifacts are no longer the sole evidence copy; source log at [WP05 research report](../devops/WP05_COMMONS_DISCOVERY_2026-12-04.md).
- Specific institutional object/design leads: [provenance_primary_object_leads.csv](../sourcing/provenance_primary_object_leads.csv). Object identity is not photograph identity.

## What must be established for each image

1. **Specific original file**: HTTPS item page and the exact chosen image file, not just a character homepage or a search hit.
2. **Provenance**: credited photographer/artist, original object/edition, dated archive accession or catalog reference, and explanation of how the image matches the target.
3. **Human examination**: named examiner and a distinct independent verifier, with dated evidence of an actual source examination; links to the visual comparison and observations.
4. **Separate rights process**: licence holder, actual terms, character/franchise derivative restrictions, commercial and derivative authorization where relevant. These are recorded through the existing `rights/decisions.csv` and underlying approval process, not inferred from Commons metadata.

For museum records, distinguish rights in the *physical original object*, the *museum photograph*, and the underlying *character/franchise design*. Smithsonian notes that non-Open-Access collection images for commercial/publication use can require written permission: https://americanhistory.si.edu/collections/about/rights-and-reproductions . Even Open Access image status does not automatically settle third-party character rights.

## Evidence submission procedure

1. Work with [provenance_acceptance_queue.csv](../sourcing/provenance_acceptance_queue.csv): the `missing_evidence` field identifies gaps for each target; `official_lead_count` and `primary_lead_url` point to possible starting sources. Search results are not authoritative images.
2. After an original source has been *actually examined*, create a new **evidence** record in [provenance_evidence_submissions.csv](../sourcing/provenance_evidence_submissions.csv). A record requires a unique `evidence_id`, canonical `target_id`, exact original file URL, source page, image creator, archive reference, identity evidence URL, human notes, a reviewer and **different** independent verifier with ISO timestamps. Only actual, performed examinations may use `YES` attestations.
3. Run `python scripts/audit_provenance_evidence.py --require-coverage` and `python -m unittest discover -s tests -p test_wp07_evidence_acceptance.py -v`. The [WP07 Actions audit](../.github/workflows/wp07-evidence-audit.yml) runs the same checks. `--require-all-packages` exits **2** until 526 complete attested packages exist.
4. The validator's `evidence_packages_structurally_complete` is only a **review queue**, never a factual declaration that the original file/author or licence is authentic. An authorized reviewer must inspect files and the original source itself.
5. Where justified, a separate reviewed PR updates `images/requirements.csv` or `images/staged_requirements.csv`, preserving stable IDs and exact verified `image_page_url`, `creator`, `source_archive_reference`, `identity_confirmation=CONFIRMED`, `source_examination=VERIFIED`, `image_status=SOURCE_CONFIRMED`. This is a **provenance statement only**: `rights_review=HOLD` and no image in the public repo until independently licensed.
6. Re-run `scripts/validate_source_model.py`, `scripts/check_wp_prerequisites.py --check`, `scripts/audit_image_provenance.py --summary` and the read-only `scripts/production_preflight.py`. Do not bypass `--require-ready` or automatic rights gates.

## Acceptance and non-acceptance

- **Reject:** search hit, fan wiki image, cosplay, derivative reproduction, uncaptioned gallery photo, ambiguous author field, unlocated original, missing archive ID, unsupported claim of human review, self-validated attestation, mere licence metadata, or unverified rights assertion.
- **Evidence package complete:** structure + named independent review; subject to actual verification of all assertions.
- **SOURCE_CONFIRMED:** only after human evidence examination and matching the canonical record.
- **APPROVED_FOR_DESIGN:** requires distinct rights/licence and product-use review, human authorization, and applicable publisher/franchise permissions.
- **READY_FOR_HUMAN_WP_REVIEW:** only once existing pre-WP conditions pass; not release authority.

## Initial research leads already inspected

- Smithsonian original Sesame Street puppets: Cookie Monster, Elmo, Oscar, Bert, Ernie, Grover. The museum accession pages are traceable object-level references. Exact museum photo author, media-file identity and republication rights remain open.
- Jim Henson Company Archives: early Fraggle Five sketch (1981) and Doozer design (1981–82), attributed in original archival context to Michael Frith. Exact character-to-image identity and reuse rights remain open.

No canonical post has been prematurely promoted. Next required activity is source-by-source image identification and documentation by an authorized reviewer.
