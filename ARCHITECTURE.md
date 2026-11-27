# Arkitektur och källor

* https://visby-domkyrkas-gravstenar.salgo60.chatgpt.site/

<img width="943" height="980" alt="image" src="https://github.com/user-attachments/assets/9022264a-ec8c-41c5-9095-b287fe05e8e2" />

Det arkitektoniskt intressanta
- Ingen vendor lock-in för själva applikationen – ingen backend eller SQL-databas behövs.
- Things not Strings – gravstenar, personer, fotografier och källor representeras som kunskapsobjekt.
- Proveniens – originaldata och samtliga 75 ursprungliga commits bevaras.
- Öppna format – informationen kan återanvändas oberoende av webbgränssnittet.
- Källkritik – hypoteser och kandidatmatchningar skiljs från etablerade fakta.
Jag har lagt till GitHub Pages och en valfri webbserver som tänkbara alternativa driftmiljöer, inte som verifierade installationer. Historiska URL:er på chatgpt.site är fortfarande beroende av den ursprungliga värden, och användarnas localStorage följer inte automatiskt med vid en flytt.

ChatGPT Sites är en möjlig publiceringsplattform – inte kunskapens ägare.

## Teknisk arkitektur

Sites version 75 publicerades den 23 november 2026. Källan är den kompletta Git-grenen från webbplatsens Sites-repo. `.openai/hosting.json` anger `dist` som statisk rot. Den publicerade startsidan jämfördes med källan. Den blev byte-identisk efter borttagning av ett skript som Cloudflares leveranslager injicerade. Originalet och alla 75 commits finns i Git. Versionsregistret i `provenance/` anger motsvarande commits och rapporterade leveransarkivhashar. Leveransarkiven ingår genom sitt motsvarande Git-innehåll, med tjänstens metadata som referens.

Webbplatsen består av 4 097 statiska filer på 75 615 904 byte. Startsidan innehåller HTML, CSS, SVG, vanilj-JavaScript och den ursprungliga gravkatalogen. Tio JS-filer innehåller bland annat språktexter, provdata och IIIF-redigeraren. 1 620 HTML-dokument omfattar huvudsidan, delningssidor och landningssidor. 1 217 JSON- och 808 JSON-LD-filer omfattar data, arkivförslag och IIIF-resurser. 424 JPG-, 8 PNG- och 5 SVG-filer ingår. Övriga filer omfattar QuickStatements-utkast och SHACL/SPARQL-exempel.

- Sökning, filter, kartmarkörer, tur, rutt, forskningsprompter och JSON-import/export körs i webbläsaren.
- Språk väljs med `?lang=` och sparas lokalt. Originalets svenska, engelska, plattyska, tyska, danska, nederländska och norska språkstöd finns kvar i den omfattning källan har.
- Gravsökningens import, ruttval, checklistor, besöksanteckningar och egna IIIF-markeringar är klientfunktioner. Beständiga webbläsardata sparas per origin i `localStorage`. Uppläsning använder webbläsarens talsyntes och tillgängliga röster.
- Ingen serverkod, SQL-databas, SQL-migration, uppladdningsserver, utvecklingsserver eller paketmanager finns i källan. Sites-konfigurationen deklarerar varken lagringsbindningar eller anslutna appar. Produktionsmetadata anger miljörevision 0 och ingen publicerad MCP-server. Ingen backend behövs för spegeln.
- Originalet laddar Tailwind Play CDN och Google Fonts. Den portabla byggprocessen använder en lokal kopia av exakt Tailwind 3.4.17, med MIT-licens. Google Fonts är fortfarande ett valfritt nätverksanrop och systemfonter används när det blockeras. Python, Git och en vanlig webbläsare är verktyg, ingen av dem behövs på den statiska servern. Node behövs bara för browserprovet.
- `tools/build.py` kopierar källan och anpassar navigeringslänkar, delning, förhandsvisningar och IIIF-adresser för värdens sökväg. Den lägger till Tailwind, plansch 20 och dataexporterna. `dist/` ändras inte av bygget.

## Datamodell och proveniens

| Källa i repo | Innehåll |
| --- | --- |
| `dist/index.html`, `embeddedData` | 414 ursprungliga katalogposter med Hamner-nummer, namn, tid, språk, text, beskrivning, plats och källfält i varierande omfattning. |
| `dist/visby-gravstenar-lankade-data.jsonld` och `visby-linked-data.js` | Övergripande graf och representation för användargränssnittet. Grafen har 2 379 noder, inklusive 414 gravar, 298 personer, 218 fotografier, 218 bildmatchningsförslag, 432 källokaliseringsförslag samt bok-, arkiv- och proveniensnoder. |
| `dist/id/grav/`, `id/person/`, `id/bok/` | Landningssidor, JSON/JSON-LD, lokala person-ID:n, 56 Hamnerplanscher och 345 skanningssidor samt bokens landningssida. Äldre personadresser har omdirigeringssidor. |
| `hamner-kallregister.json`, `hamner-ocr-1-50.*`, `hamner-reviewed-17-18-20.js` i `dist/` | Bok- och planschförslag för 360 gravnummer, 50 OCR-utkast och ett urval bearbetade uppgifter. Läs metod- och statusfält tillsammans med uppgifterna. |
| `dist/raa-hamner-kandidater.json` | 220 bildkandidater från Riksantikvarieämbetets Arkivsök/KMB, med källadress, arkiv-ID, licensfält och eventuell Hamner-koppling. |
| `dist/ra-kandidater-1-50.*`, `dist/ra-kandidater-47.*`, `dist/id/arkivforslag/` | 76 sökspår för grav 1–50 och ett särskilt underlag med 4 kandidater för grav 47. Riksarkivets arkiv- och registerhänvisningar, granskningsstatus och förbehåll följer med. Undersök de föreslagna träffarna mot originalen. |
| `dist/iiif/hamner-47/`, `dist/iiif47-*.js` | IIIF Presentation 3, canvas, preliminära annotationer och proveniens för plansch 20. Originalfiler bevaras. Byggutdata med publiceringsadress ger IIIF-resurserna nya adresser på spegeln. |
| `dist/evidence/`, `dist/filosofi-prov-exempel.jsonld`, `dist/id/{inskrift,avskrift,oversattning,aktivitet,agent,bedomning}/` | Modell för källkritik, härledning, osäkerhet, inskrifter, avskrifter och översättningsförslag, med projektets egna kunskapsobjekt och exempel. |

Primärkällan är J. W. Hamner, *Visby domkyrkas gravstenar* (1933), med skanningar från KB Digitalt och Wikimedia Commons samt LIBRIS/Wikidata-poster. Ytterligare källor är Riksantikvarieämbetets KMB, Commons-fotografier, Riksarkivets kyrkoarkiv och register, Wikidata och Wikipedia. KulturNav, Historiska museets samlingar, OpenStreetMap, Google Maps och andra externa resurser förekommer som referenser. Separata originalfiler för bok, bilder eller anteckningar som aldrig ingick i Sites-källan faller utanför ögonblicksbilden. Objektens källreferenser finns i datafilerna och listan över externa värdar i `provenance/external-hosts.tsv`.

## Gravstenar i öppna format

`exports/gravstenar.json` har en post per Hamner-nummer. `catalog_record` är den oförändrade katalogposten. `linked_index_record` är motsvarande nod ur samlingsgrafen. `evidence_graph` är gravens ursprungliga JSON-LD med kontext och stödjande noder. En textkolumn vardera för svenska och engelska använder grafens originalvärden, där engelsk etikett saknas för alla 414 gravnoder. Språkväxling i webbgränssnittet använder originalets ordlistor, även där exporterade forskningsuppgifter bara finns på svenska.

CSV har samma fält i UTF-8 med rubrikrad, kommaseparator och CSV-citering. De tre strukturerade kolumnerna innehåller JSON och kan läsas med JSON-parser efter CSV-inläsning. Tomma etiketter är tomma celler. `hamner_number` är heltal, `project_id` är projektets stabila text-ID, `original_iri` är gravnodens historiska IRI och `landing_path` är den portabla relativa landningsvägen.

`exports/gravstenar.jsonld` är den ursprungliga kompletta samlingsgrafen byte för byte. Lokala IRI:er, Wikidata-länkar och Riksarkivets förslagsrelationer bevaras enligt källan. `source`, `seeAlso`, `archiveProposal`, `candidateMatch` och `sameAs` måste tolkas var för sig. Kandidater förblir kandidater. `landing_path` ger en lokal upplösningsväg utan att ändra den historiska grafens identiteter. Publicerad URL-kontroll för `chatgpt.site` ligger hos den tidigare värden.
