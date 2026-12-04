# Director decision — narrow infrastructure exception for BDH WP02

> **Efterföljande överordnat Director-direktiv 2026-12-04:** Den tidigare generella 526-bilders/Wiki-förgrinden för arbete i Barnskoj-repositoryt har upphävts. Detta dokument bevaras som **historisk beslutsspårning** för det då avgränsade BDH-WX-WP02-undantaget; dess äldre text om fortsatt global utvecklingsspärr är inte längre gällande. Produkt-/bildpublicering kräver fortfarande produktspecifika rättighets- och kvalitetsbeslut. Aktuell styrning: [PRE_WP_STATUS](../../devops/PRE_WP_STATUS.json) och [release-grind](../../production/RELEASE_GATE.md).


**Decision date:** 2026-12-04  
**Decision authority:** Director, explicit acceptance in this conversation of the proposal to distinguish read-only workspace development from content and publication work  
**Scope:** only **BDH-WX-WP02 — Barnskoj dashboard** within the two-WP Brand & Design House Workspace Experience programme  
**State:** AUTHORISED FOR SOURCE-ONLY BUILD AND INTERNAL REVIEW; **NOT AUTHORISED FOR PUBLICATION OR EXTERNAL DEPLOYMENT**.

## Why this decision exists

The prospective source gate [PRE_WP_STATUS.json](../devops/PRE_WP_STATUS.json) was established for Wiki-first source and image-rights work before further Barnskoj content-production rounds. It currently reports BLOCKED because the remote Wiki has not been independently SHA-verified and no image-provenance demands are confirmed.

That HOLD **continues to govern new cultural-content research/production work, externally used illustrations, rights approvals and distribution.** The Director has explicitly accepted a narrower interpretation for *read-only development infrastructure* that improves the ability to inspect these very dependencies.

## One bounded authorisation

**Allowed:** implement and test the WP02 static-first dashboard on a feature branch using existing canonical metadata and pre-existing generated discovery indexes; source-backed search and filters; typed relationship browsing; rights/evidence/readiness inspection; inspect internal activity/prototype metadata; responsive keyboard-friendly interface; deterministic, public-safe *metadata-only* JSON generation and CI screenshots. It may show *links* to source-owned prototype assets on GitHub, but must not embed or reproduce rights-unapproved images in the public dashboard.

**Not allowed:** new cultural claims, new image sourcing or mass image download, using unverified image assets, reproducing protected cultural figures, changing licensing states, marking activities published, distributing assets, overriding the 526-image or Wiki gates, changing `PRE_WP_STATUS.json` to READY, granting private or commercial image permissions, enabling privileged runtime actions, performing user-data processing, or public deployment without separate rights/privacy/Director acceptance.

**Implementation governance:** BDH owns the shared UX/IX design and quality rules; Barnskoj owns the domain application and read-only data adapter. WP01's shared kit is an **unreleased candidate**; this implementation may apply its interface patterns, but must not claim to consume a published or formally approved package. Existing Barnskoj T1 BDH-R04–R09 anchor governs the result; no forced Form & Flöde corporate palette.

## Gate interpretation

- `python scripts/check_wp_prerequisites.py --require-ready` must **still fail** in the present content-release state; the machine status remains truthful.
- The exception is not `READY`. It is one source-owned **scope-specific authorisation** for non-consequential dashboard engineering only.
- Any work beyond WP02 or an interface involving publication, authenticated write, images, external rights or production effects is outside this decision and requires the original prerequisites and/or a new, explicit governing authorisation.
- CI, a PR merge, a browser preview or an interface showing unverified content **never** grants the right to sell, distribute or publish any activity/image.

## Acceptance

1. A reproducible read-only dashboard builds from registered source files and shows source SHA, data freshness and rights barriers.
2. Structural source validations, existing Barnskoj Doctor/CI and BDH UX/IX accessibility checks pass.
3. No image bytes or unauthorised assets enter dashboard exports; prototype preview links are explicitly marked internal/review pending.
4. The Director can see the exact Wiki and image prerequisites that remain blocked.
5. Formal public hosting, real-user usability acceptance and any future permissions are separate decisions.

**Linked programme:** [BDH-WX-DEVOPS-001](https://github.com/Motherpher/form-flode/pull/63).  
**Note:** This decision narrows an interpretation for one infrastructure deliverable; it does not retrospectively revise completed historical work packages or the machine image/Wiki ledger.
