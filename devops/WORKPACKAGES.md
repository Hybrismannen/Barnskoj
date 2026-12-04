# Barnskoj DevOps — tre genomförda arbetspaket

**Omfattning:** 2026-11-20 · Repository `Hybrismannen/Barnskoj` · branch `main` · inga ytterligare WP i denna iteration.

| WP | Leverans | Automatiserad acceptans | Mänsklig kvarstående grind |
| --- | --- | --- | --- |
| **WP01** – kanonisk data | 485 entiteter i `catalog/source/entities_base.csv`, 485 kategoriunika tillägg och 6 verifikationsankare; genererade register, QA-vyer och exakt synkroniserade 485 datakort | `build_catalog.py --check`, `validate_catalog.py`, `validate_parity.py`, mutationstest | Verifiera fortsatta forskningsluckor och redaktionella dossierer |
| **WP02** – DevOps-kvalitet | Samordnade CI-grindar för register, graf, SVG, publiceringsspärr och CDX; adversarialtester för källmanipulering och felaktig publicering; ett lokalt driftkommando | `python scripts/doctor.py`; GitHub Actions kräver PASS | Central CDX-admission och oberoende governance-verifikation sker separat |
| **WP03** – fungerande aktivitetskedja | 3 originala, reproducerbara A4-punktblad (55/48/47 punkter) samt 3 facit; 6 registrerade SVG-assets; aktivitet→motiv→format→asset i grafen | `build_prototypes.py --check`, `validate_svg_prototypes.py`, `validate_production.py`, `build_discovery.py --check` | Verklig pappersutskrift, test med användare, licens-/ägarbeslut, tillgänglighets- och human review |

## Acceptance state
- **Tekniska leverabler:** Implementerade i GitHub, automatiska regressionstester. [Katalogens CI-status](https://github.com/Hybrismannen/Barnskoj/actions/workflows/catalog-validation.yml).
- **Forskningsnivå:** Q0=191, Q1=257, Q2=37, Q3=0. Ingen kvalitetsuppblåsning.
- **Kreativt arbete:** 32 idékoncept; **3 produktionsprototyper**, 6 SVG-filer; **0 publicerade**.
- **Graph:** 689 noder, 3 085 relationer, 704 redaktionella korskopplingar.
- **CDX:** `ANCHOR_DECLARED / NOT_VERIFIED`. CDX-ankaret är lokalt CI-granskat men ännu inte centralt upptaget/verifierat; ingen consequential runtime.

## Förändringsgräns
Detta är max **tre** WP, inte en ny arkitekturplan. WP01 migrerar kompatibilitetsvyer men raderar inte historiska redaktionella dossierer eller deras källspår. WP02 kör defensiva tester men gör ingen automatisk extern distribution. WP03 levererar faktisk prototyp, inte en godkänd bok/PDF.

**Nästa möjliga beslut efter denna iteration:** påbörja mänskligt test och rättighetsgranskning för WP03-prototyper. Detta kräver separat publiceringsbeslut – inte ytterligare WP inom denna leverans.

## Reviderad styrning genom Director-direktiv 2026-12-04
Den tidigare generella spärren (Wiki + 526/526 originalbildsproveniens före nytt repo-/innehållsarbete) **är upphävd**. Barnskoj får utveckla repositoryt, forskning, dokumentation, kreativa koncept, illustrationer och prototyper utan att först verifiera hela det historiska bildreferensbiblioteket. Provenienssourcing av alla 526 mål är en **frivillig, långsiktig forsknings- och kvalitetsambition**; redan insamlade källor och evidens bevaras. För konkret publicering/utgivning/sälj gäller däremot [produktionsgrinden](../production/RELEASE_GATE.md): licens och originalitet kontrolleras för **faktiskt använda** bilder/verk, med mänsklig rättighets-, kvalitets- och tillgänglighetsgranskning. Wiki-publicering är ett separat dokumentationsflöde, ingen generell utvecklingsspärr. [Aktuell maskinstatus](PRE_WP_STATUS.json).
