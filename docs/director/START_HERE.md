# Barnskoj — arbetsyta för ansvarig och redaktör

> **Pilot: uppgiftsstyrd ingång från FFOS Director Experience.** Denna sida är en navigationsyta över Barnskojs befintliga källor — **inte** ett produktionssystem, en publicerad webbtjänst eller ett nytt beslutsmandat. Allt arbete följer Barnskojs egna källregister, DevOps-kontrakt och rättighetsgrindar.

**Börja med vad du vill göra.** När ett beslutsunderlag behöver ändras, gå till dess kanoniska ägare; redigera inte härledda datavyer eller påstådda publiceringsstatusar från denna sida.

## Översikt — vad finns faktiskt?

| Område | Kanonisk källa | Fastställd läsning från källa |
| --- | --- | --- |
| Forskning | [Katalog](../../catalog/entities.csv), [evidens](../../evidence/claims.csv), [QA](../../quality/RESEARCH_PARITY.md) | 485 referensobjekt; Q0 191, Q1 257, Q2 37, Q3 0 i senast inläst snapshot |
| Idé- och motivbank | [Kreativt originalarbete](../../creative/README.md) | 32 originalmotivkoncept, inte 32 producerade bilder |
| Skapade aktivitetsblad | [Produktion](../../production/README.md) | 3 registrerade A4-prototyper + 3 facit; **0 publicerade** |
| Wiki | [Wiki-process](../WIKI_WORKFLOW.md) | `wiki-src/` är versionsstyrd källa, inte bevis för publicerad GitHub Wiki |
| Nya arbetsomgångar | [Aktuell förgrind](../../devops/PRE_WP_STATUS.json) | **READY_FOR_WORK**: repositoryarbete tillåtet; 526-källor är valfri forskningsbacklog, inte utvecklingsgrind |
| CDX | [Lokalt CDX-ankare](../../.cdx/README.md) | **ANCHOR_DECLARED / NOT_VERIFIED**, ingen central admission intygad |

**Färskhet:** Siffrorna ovan är en beskriven källsnapshot, inte automatisk realtid. För ett aktuellt maskinläst utdrag kör `python scripts/director_status.py` eller läs [discovery/metrics.json](../../discovery/metrics.json) och [förgrinden](../../devops/PRE_WP_STATUS.json). Scriptet är läsande och utfärdar ingen auktorisation.

## 1. Arbete — vad är nästa faktiska uppgift?

**Först:** [Issue-kön i Barnskoj](https://github.com/Hybrismannen/Barnskoj/issues) och [pågående PR-granskningar](https://github.com/Hybrismannen/Barnskoj/pulls). Där kan det finnas uppdrag och faktiska ändringar; en öppen eller stängd issue är inte ett publiceringsbeslut.

**Gör sedan rätt typ av arbete:**

- **Verifiera påståenden och taggar:** [Runbook](../../devops/RUNBOOK.md) → källregister och fältspecifika belägg. Det är skillnad mellan en källadress och ett kontrollerat faktapåstående.
- **Skaffa originalbildsproveniens:** [Bildkrav](../../images/README.md) och [sourcing](../../sourcing/README.md). Ett tänkbart bildursprung är inte dokumenterad licens eller rätt till figuråtergivning.
- **Förbered material för praktiskt test:** [Prototyprevision](../../production/PROTOTYPE_REPORT.md) och [release-grind](../../production/RELEASE_GATE.md). Prototyper ska inte kallas publicerade.
- **Håll befintlig datakedja frisk:** [DevOps-runbook](../../devops/RUNBOOK.md). De historiska WP01–WP03 är genomförda; de får inte räknas om till nya arbetsorder.

**Säker nästa åtgärd:** utveckla relevanta källägda uppgifter fritt inom repositoryts vanliga tekniska och redaktionella kvalitetssystem. Behåll `HOLD` för faktisk publicering av olicensierade bilder och produkter.

## 2. Beslut — vad behöver en människa avgöra?

Det finns **ingen verifierad livebeslutskö** här. Beslutspunkterna nedan är besluts**typer**, inte påstådda väntande uppdrag:

| Beslutsklass | Vad måste finnas först? | Vem/var dokumenterar? |
| --- | --- | --- |
| Aktivitets- och bildpublicering | [Rättighet, tryck, tillgänglighet och human review](../../production/RELEASE_GATE.md) | Ansvarig människa i ursprunglig produktions-/rättighetsjournal |
| Ny arbetsomgång | [Aktuella kod- och datakontroller](../../devops/PRE_WP_STATUS.json) | Ordinarie uppdragsbeslut; **inte** beroende av 526/526 historisk bildproveniens |
| Wiki-release | [Remote-push med oberoende SHA-verifikation](../WIKI_WORKFLOW.md) | Driftsansvarig enligt Wiki-publiceringsprocessen |
| CDX-admission | [Central oberoende verifikation](../../.cdx/README.md) | CDX ägarmiljö; inte lokalt deklarerat ankare |
| Projektets materiallicens | [Rättigheter](../RIGHTS.md) och [produktvision](../PRODUCT.md) | Ansvarig utgivare efter faktisk rättighetsprövning |

**Håll:** inget av dessa beslut fattas av denna arbetsyta.

## 3. Risker och hinder — vad stoppar utvecklingen?

1. **Repositoryarbete READY_FOR_WORK.** Wiki är fjärrverifierad. De 526 källposterna saknar full proveniens men utgör nu en **frivillig, långsiktig researchbacklog**, inte ett utvecklingshinder. [Maskinläst status](../../devops/PRE_WP_STATUS.json).
2. **Ingen tryck-/human-/rättighetsacceptans för de tre prototyperna.** [Produktionsgrind](../../production/RELEASE_GATE.md).
3. **Forskningsdjupet är lågt.** Q3=0 i det dokumenterade QA-underlaget; en hög mängd metadata ersätter inte belägg. [QA](../../quality/RESEARCH_PARITY.md).
4. **CDX inte centralt verifierat.** [Lokal status](../../.cdx/README.md).
5. **Ingen publik sök- eller nedladdningsapp.** [Systemarkitekturen](../SYSTEM_ARCHITECTURE.md) skiljer data- och publiceringslager.

Om ett privat ärende eller en extern Wiki inte går att öppna: behandla det som **åtkomst/remote-verifikation ej prövad**, inte som att uppgiften är klar.

## 4. System — vad kan användas nu?

| Yta | Användbar i dag | Inte belagt |
| --- | --- | --- |
| GitHub-källfiler, Issues och PR | Ja, inom användarens behörigheter | Ingen automatisk Director-approval |
| Katalog, graf, taggar, QA | Genererat / query-script finns | Inte Q3-faktagranskning eller licens |
| SVG-prototyper | Internt återbyggbara | Inte testad, rättighetsklarerad publicering |
| `wiki-src/` | Versionerad Markdown-källa; Wiki fjärrverifierad | Wiki är inte publiceringstillstånd för bilder |
| `scripts/doctor.py` | Read-only teknisk kontroll | Inte publicerings- eller CDX-admission |
| FFOS/Pius | Referenser och styrning i egna repos | Ingen importerad FFOS-runtime eller Pius-agent i Barnskoj |

## 5. Evidens — vad kan kontrolleras?

Gå från påståendet till exakt källdata:

- [Verifikationsgrad](../../quality/RESEARCH_PARITY.md) och [atomära belägg](../../evidence/claims.csv).
- [Bild- och rättighetskrav](../../rights/README.md) samt [förgrind](../../devops/PRE_WP_STATUS.json).
- [Katalogens verifieringsjobb](https://github.com/Hybrismannen/Barnskoj/actions/workflows/catalog-validation.yml).
- [Styrningsgrind](https://github.com/Hybrismannen/Barnskoj/actions/workflows/bdh-guard.yml).
- [Kanonisk systemkarta](../SYSTEM_ARCHITECTURE.md).

En körning med `PASS` för kod, dataparitet eller SVG-geometri ger **inte** automatiskt faktakvalitet, reproduktionsrätt, tillgänglighetsgodkännande eller utgivningsbeslut.

## 6. Arbeta säkert — snabb sekvens

1. Välj område från **Arbete** och identifiera den **kanoniska indatafilen** enligt runbooken.
2. Läs **Risker** och **Beslut** så att en spärr inte misstolkas som en startorder.
3. Gör en avgränsad ändring endast i behörig källfil. **Ändra aldrig genererade CSV-, datakorts-, discovery- eller wiki-indexvyer för hand.**
4. Bygg om berörda vyer och kör `python scripts/doctor.py`.
5. Bevara underlag och öppna PR. Följ separat rättighets-, test- och publiceringsgodkännande om handlingen är konsekvent.

### Om denna pilot

Detta är en **additiv gränssnitts- och navigationsförändring**, inte ett nytt Barnskoj-WP för innehållsproduktion och inte undantag från förgrinden. Den tar FFOS-principen *Overview / Work / Decisions / Risks / Systems / Evidence* och tillämpar den på Barnskojs egna filer. Den skapar ingen ny källa till sanningen, ingen offentlig webbsida, inget automatiskt uppdateringsbeslut och ingen ny rätt att använda bilder.

[Huvudrepo](../../README.md) · [Förändringsspecifikation och kontroll](ROLLOUT.md) · [Produktens riktning](../PRODUCT.md)
