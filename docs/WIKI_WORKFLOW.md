# Wiki-först – publiceringsflöde

GitHub Wiki är ett **separat Git-repository** (`Hybrismannen/Barnskoj.wiki.git`). All redaktionell Wiki-text har sin versionsstyrda källa i `wiki-src/`, och genererade bild-/rättighetsindex byggs från kanoniska register.

## Konfigurerad process
1. Redigera `wiki-src/*.md`, `images/*.csv`, `sourcing/*.csv` eller `rights/*.csv` efter respektive källa.
2. Kör `python scripts/build_rights.py` och `python scripts/build_wiki.py`, sedan `python scripts/doctor.py`.
3. En ändring i `wiki-src/` utlöser `.github/workflows/wiki-publish.yml`.
4. Workflödet klonar Wiki-Git, överför alla hanterade Markdown-filer, pushar och **jämför remote SHA med lokalt SHA**.
5. Först därefter kan driftansvarig attestera publiceringen i `devops/WIKI_PUBLICATION.json`; den kan inte förklaras slutförd av enbart grönt katalog-CI.

## Enda initialiseringssteget som kan kräva manuell användaråtgärd
Enligt [GitHubs dokumentation](https://docs.github.com/en/communities/documenting-your-project-with-wikis/adding-or-editing-wiki-pages) måste **den första Wiki-sidan skapas i Wiki-fliken innan Wiki Git kan klonas**. Om det saknas: gå till [Wiki-fliken](https://github.com/Hybrismannen/Barnskoj/wiki) och skapa en första sida `Home`.

Wiki-publiceringen använder nu GitHub Actions **inbyggda kortlivade `github.token`**, uttryckligen deklarerad med `contents: write` för detta repository. Ingen personlig access token eller `BARNSKOJ_WIKI_TOKEN` behövs. Git-autentisering sker genom tillfällig HTTP-konfiguration i körningen, aldrig genom att lagra token i fjärr-URL, Git-konfiguration eller dokument. Den tidigare separata PAT-lösningen fungerade mot GitHub-API men nekades av Wiki-Git (HTTP 401); repository-token verifierades mot Wiki-Git och publicerade därefter sidorna i [körning #18](https://github.com/Hybrismannen/Barnskoj/actions/runs/47247375329).

## Endast en publicerad Wiki, inga manuella dubbletter
- `wiki-src/` är versionerad källa, GitHub Wiki är publicerad läsvy.
- Maskingenererade index: `Bildindex*.md`, `Universumkallor.md`, `Rattighetsmatris.md`.
- Ändra inte de genererade Wiki-indexen för hand.
- Om Wiki-commit saknas är publikationsstatus **NOT_VERIFIED**, inte godkänd.

**Styrningsändring 2026-12-04:** Wiki-publicering och historiska originalbildskällor är separata kvalitets- och dokumentationsspår, **inte** ett generellt krav för nytt arbete i repositoryt eller dess innehåll.

## Dynamiska källor och copyright
[Källnätverk för tio franchiseområden](../sourcing/wiki_sources.csv) bevakas med metadata och gransknings-PR. [Bildindex för 526 mål](../wiki-src/Bildindex.md) och [rättighetsmatris](../wiki-src/Rattighetsmatris.md) uppdateras med `python scripts/build_wiki.py`. Inget uppdateringsflöde tillåts publicera en identifierbar skyddad figur utan rättighetsklarering. [Rättighetskontrakt](../rights/README.md).

## WP04: verifierad publicering
Workflow [#18](https://github.com/Hybrismannen/Barnskoj/actions/runs/47247375329) publicerade GitHub Wiki och jämförde lokalt Git-HEAD med självständigt avläst remote-HEAD: `9fcbd0d3aacd5aea901367bed3d94ddb811a3144`. Källrevision: `34a4318ce914dee8c18743affc6cba7b8dc5e0a8`. Kör `wiki-publish.yml` via `workflow_dispatch` eller Wiki-källändring på `main` för framtida synkroniseringar. Kontrollera alltid `WIKI_REMOTE_VERIFIED_SHA` i loggen och registrera relevant ny attest i `devops/WIKI_PUBLICATION.json` efter faktisk fjärrverifiering. Wiki-godkännande påverkar inte rättighets- eller publiceringsgrinden för faktiskt använda bilder; 526-målsproveniensen är ett frivilligt, successivt forskningsarbete.
