# Barnskoj – DevOps-runbook

## En kontrollkedja
```bash
python scripts/doctor.py
```
Kommandot kör femton read-only-grindar: synkning av katalogen, äldre integritetskontroller, fältevidens/paritet, discovery, SVG, facit, publiceringsrätt, CDX-deklaration och regressionstester. Ett FAIL stoppar ändringen. Inget steg publicerar, licensierar eller ändrar extern myndighet.

## Ändra entitetsfakta eller namn
1. Redigera [entities_base.csv](../catalog/source/entities_base.csv) (gemensamma attribut) eller [legacy_details.csv](../catalog/source/legacy_details.csv) (kategoriunika fält). Bevara beständiga ID.
2. För påståenden: uppdatera [claims.csv](../evidence/claims.csv) och [source registry](../sources/registry.csv). Ange endast **verifierade attributkopplingar** i [field_proofs.csv](../evidence/field_proofs.csv).
3. För taggar: ändra [assignments.csv](../tags/assignments.csv), efter kontroll mot [taxonomy.csv](../tags/taxonomy.csv).
4. Kör `python scripts/build_catalog.py` och därefter `python scripts/build_discovery.py`.
5. Kör `python scripts/doctor.py`. Commita källfiler och alla genererade vyer i samma ändring.

**Redigera aldrig direkt:** `catalog/entities.csv`, `characters.csv`, `celebrities.csv`, `universes.csv`, `records/*.md`, `evidence/attribute_evidence.csv`, `quality/entity_quality.csv`, `quality/entity_parity.csv`, `quality/RESEARCH_BACKLOG.csv` eller `discovery/*`. Alla är genererade.

## Ändra ett kreativt koncept
Redigera [motifs.json](../creative/motifs.json), [themes.json](../creative/themes.json) eller [formats.json](../creative/formats.json); kör `python scripts/build_discovery.py` och sedan `python scripts/doctor.py`.

## Ändra en A4-prick-till-prick-prototyp
Redigera [prototype_specs.json](../production/prototype_specs.json), kör `python scripts/build_prototypes.py`, `python scripts/validate_svg_prototypes.py` och `python scripts/doctor.py`. Om nya aktivitets-ID tillkommer: lägg till rätt rad i `activities.csv` samt primär- och facitasset i `assets.csv`, bygg om discovery och kör doctor.

## Publicering
Ändra aldrig `status` till `published` utan att [produktionsgrinden](../production/RELEASE_GATE.md) är uppfylld med verkliga mänskliga beslut, tillgänglighets-/tryckprov, licenser och innehållskontroll. Automatiskt passerad geometri-QA är **inte** ett sådant beslut.

## CDX
`.cdx/anchor.json` är bundet till central CDX 1.0.0-policy men står **ANCHOR_DECLARED / NOT_VERIFIED**. Lokal CI kan inte besluta central admission. Skyddad runtime kräver separat governance om konsekventa effekter tillförs.

## Bild- och Wiki-sourcing (långsiktigt kvalitetsarbete, inte WP-förkrav)
Redigera [wiki_sources.csv](../sourcing/wiki_sources.csv), [bildkravsregistret](../images/requirements.csv) och [staged-bildkraven](../images/staged_requirements.csv) när en verklig källa har hittats. Kontrollera upphov, originalfil, avsedd licens och underliggande figurrätt **för bild som faktiskt ska användas eller publiceras**. Källhänvisningar till samtliga 526 historiska referenser kan successivt kompletteras men är inte krav för repositoryarbete. Kör `python scripts/build_rights.py`, `python scripts/build_wiki.py`, `python scripts/check_wp_prerequisites.py`, sedan `python scripts/doctor.py`.

`python scripts/check_wp_prerequisites.py --require-ready` avser **arbete i repositoryt**, inte publicering. Från 2026-12-04 krävs varken 526/526 historisk bildproveniens eller färdig Wiki-publicering för fortsatt utveckling. Wiki-publishing styrs av [Wiki-runbook](../docs/WIKI_WORKFLOW.md). Källbevakningen ger PR för mänsklig granskning och har ännu inte ersatt någon kanonisk uppgift automatiskt.

## WP06 – revisionsbar förproduktionskontroll
`python scripts/production_preflight.py` visar aktuell Wiki-grind, bildproveniens, fyra human-reviewfält per aktivitet och antalet registrerade mänskliga rättighetsbeslut utan att skriva eller markera någon aktivitet som publicerad. `python scripts/production_preflight.py --require-ready` kontrollerar arbetsberedskap, inte produktutgivning. Komplett 526/526-bildproveniens är **inte** en förutsättning för arbete; produktutgivning kräver däremot rättighets-, tryck-, tillgänglighets- och human review för faktiskt använda tillgångar. En människa måste fortfarande besluta om rättigheter, tryck, tillgänglighet och release per asset.


### WP06 – körbar revisionskontroll
Kör `python scripts/production_preflight.py` lokalt eller starta `wp06-production-preflight.yml` manuellt från Actions på `main`. Arbetsflödet skriver ett JSON-artefakt och en sammanfattning, men ändrar inga kanoniska källposter. `--require-ready` får ge exit 0 för repositoryarbete även när historisk proveniens saknas; utgivning kräver separat produktgranskning. Båda fallen får endast avse mänsklig WP-prövning – aldrig automatisk release. Artefaktens retention är 30 dagar och relevant rapport bör arkiveras som evidens vid beslut.

## BDH-WX-WP02 — särskilt avgränsad infrastrukturtillämpning (2026-12-04)

Director har godkänt att **endast källbaserad, läsande dashboardutveckling** inom BDH-WX-WP02 genomförs som infrastrukturarbete före den ordinarie innehålls-WP-grinden. [Exakt beslut och begränsningar](../docs/director/BDH-WP02-INFRASTRUCTURE-EXCEPTION-2026-12-04.md). Direktiv 2026-12-04 har därefter generellt upphävt 526/Wiki-förgrinden för repositoryarbete. Den äldre undantagstexten bevaras som historiskt beslut; publicering och externa rättigheter kräver fortfarande sina separata kontroller. Read-only dashboard är inte en content-WP och ingen publicerings-/licensrätt.
