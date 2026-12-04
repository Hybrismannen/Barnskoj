# Barnskoj Workspace · BDH-WX-WP02

**Status:** source-controlled, read-only, static dashboard **implementation candidate**. **Not deployed, accepted for publication, or authorised for external distribution.**

**Owner distinction:** Brand & Design House owns UX/IX design governance; Barnskoj owns metadata, dashboard code, source projections, licence and publication status. Barnskoj's T1 identity is independent. The reusable WP01 kit is a separately owned, unreleased BDH candidate. WP02 follows its six-destination and BRIEF/MAP/AUDIT interaction patterns but **does not claim to import a published WP01 runtime package**.

## What this actually does

Open a real, responsive task-first dashboard over 528 registered search objects (485 cultural-reference entities, 32 original motifs, eight planned collections and three prototypes). Objects are searchable by name/ID/theme and filterable by era/research grade. Each object has contextual **BRIEF** (meaning and current state), **MAP** (typed source-backed relationships; editorial connections are labelled), and **AUDIT** (source revision, evidence and rights restrictions) views. Views have copyable deep links, mobile navigation, a selected-object inspector, and no rights-changing commands.

The home page displays existing source-backed metrics, Q-grade distributions, actual Wiki status, optional historical image-provenance research backlog, repository work readiness and explicit publication HOLD. This dashboard does **not** solve those gates, grant reproduction rights or clear a prototype.

## Reproducible source

The generated [data.json](data.json) is a **dated, pinned repository snapshot**, not live GitHub telemetry. Its data comes from:

- `discovery/search.csv`, `discovery/nodes.csv`, `discovery/edges.csv`
- `creative/motifs.json`
- `production/activities.csv`, `production/assets.csv`
- `discovery/metrics.json`, `devops/PRE_WP_STATUS.json`

The deterministic [builder](build_data.py) validates counts, separates repository work readiness from asset publication restrictions, and checks output:

```bash
python dashboard/build_data.py --check
python -m unittest tests.test_bdh_dashboard -v
python scripts/doctor.py
```

If canonical data changes, rerun `python dashboard/build_data.py` and review/commit `dashboard/data.json` in the same source PR. The `source_revision` field identifies the **pinned source baseline used for links**; it is not a claim that the current dashboard source is deployed or up-to-the-minute.

## Run locally

```bash
python -m http.server 8765
# Open http://localhost:8765/dashboard/
```

The dashboard uses browser-native JavaScript and CSS; no external script, image host, credentials or application server is required. The application cannot be reliably opened as `file://` because `data.json` is fetched by HTTP. CI independently builds/checks the data and may attach a preview artifact, but publishing the site through GitHub Pages requires a separate approval after data/privacy/rights review.

## Governance

The [Director infrastructure decision](../docs/director/BDH-WP02-INFRASTRUCTURE-EXCEPTION-2026-12-04.md) authorises only read-only dashboard engineering and internal review. `devops/PRE_WP_STATUS.json` now records `READY_FOR_WORK`, with 0/526 complete *optional historical provenance research* and a verified Wiki remote SHA. Production publication remains `NOT_APPROVED`: this is independent of permission to continue repository/content development. Do not copy third-party pictures, inline unapproved SVGs, embed commercial/protected characters, modify image rights/production status, or turn the UI into a publication endpoint. Existing `production/RELEASE_GATE.md`, CDX and BDH guards still apply.

## Acceptance and limits

A technically passing UI and independent UX/IX review are distinct. Required checks: factual dataset integrity, stable object selection, filters, source URLs, keyboard/mobile navigation, contrast, screen-reader support, accurate HOLD labels and explicit nondeployment. No generic performance claims, WCAG certification, user-usability acceptance or public deployment are implied by existence of this code.

**Next stage after source CI:** screenshot/manual keyboard/assisted-technology review, verify House identity/UX guards, and record a Director acceptance and separate hosting decision. No additional build WP is opened.
