# Exit Strategy – verifiering, rättigheter och kvarvarande beroenden

## Exportens omfattning

- Publicerad Sites-version 75 och Git-commit `904efa3af542c2854ff7285194c84c5046688073`. 75 Sites-versioner och 75 käll-commits hämtades. Startsidan i produktion överensstämde med Git när Cloudflares injicerade skript räknades bort. Git-bundlen kan återställas utan åtkomst till Sites.
- Ursprungliga statiska källfiler och resurser bevaras i ägarens arkivkopia. Gravexporten täcker Hamner 1–414 och inkluderar ursprungliga katalogfält, källförslag, osäkerhetsmarkeringar och maskinläsbar proveniens.
- Leveransarkivens metadata bevaras. Separata Sites-arkiv, plattformens serverkonfiguration, accesspolicy, kontouppgifter och plattformstelemetri ingår inte. Den offentliga webbplatsen ändrades inte.
- En privat GitHub-förberedelse i arbetsytan har `origin` inställd på `salgo60/visby-domkyrkas-gravstenar`. GitHub-uppslaget gav 404, vilket även är möjligt för ett repo som den anslutna behörigheten saknar insyn i. Inga externa GitHub-repon skapades och ingen publicering gjordes. Pages-testet avser motsvarande projektprefix på lokal statisk server. Källan och byggutdata ligger under GitHub Pages storleksgräns. [GitHub Pages limits](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits)

## Licenser och återpublicering

Exakta originalet bevaras för projektägaren. Tillgång till en lokal arkivkopia eller en tidigare publik URL innebär inte en generell rätt att publicera hela materialet på nytt. `provenance/media-inventory.tsv` anger vad utgåvan faktiskt kan belägga om de lokala bildfilerna.

| Material | Underlag och status |
| --- | --- |
| Tailwind Play CDN 3.4.17 | MIT. Oförändrad distribuerad fil och licenstext medföljer. [Tailwind CSS v3.4.17](https://github.com/tailwindlabs/tailwindcss/tree/v3.4.17) |
| Plansch 20, lokal IIIF-bild | Commons filsida anger CC0 1.0. Bilden är 2 986 × 4 037 px. Samma fil och källhänvisning används som i originalets IIIF-manifest. [Commons filsida](https://commons.wikimedia.org/wiki/File:Plansch-20-pdfsida-297.jpg) |
| Hamner 29, JPG ur RAÄ/KMB | Projektets arkivmetadata anger Public Domain Mark 1.0 och J. W. Hamner som fotograf. PDM är en statusmärkning. [RAÄ:s katalogpost](https://pub.raa.se/dokumentation/3eb36598-efdb-41e2-b140-adefd9b49b42) |
| Övriga RAÄ-kandidater | 181 av 220 har PDM enligt snapshoten. 39 har Copyright Not Evaluated. Dessa katalogposter och URL:er följer med som data. Externa bildoriginal hämtades inte i bulk. |
| Historiska planbilder, delningskort, övriga lokala illustrationer | Publicerade originalfiler finns i ägarens ögonblicksbild. Planernas källor och projektets märkning av AI-illustrationer finns i webbkällan. Fullständig individuell licenskedja för planbilderna, kortens eventuella inbäddade fotografier och övriga projektbilder kunde inte beläggas i källan. |
| Projektkod, katalog, OCR, översättningar och härledda data | Ingen projektövergripande licensfil hittades. Projektdelar har olika ursprung. Wikidata-CC0 gäller Wikidatas strukturerade data, medan länkade Commons-bilder och arkivposter har egna villkor. Inga nya licenser har tilldelats projektmaterialet. [Wikidatas licensinformation](https://www.wikidata.org/wiki/Wikidata:Licensing) |

Inför offentlig återpublicering behöver projektägaren fastställa rättigheter för kod och projektdata och gå igenom de bilder som saknar individuellt belägg. Plansch 20 är den enda externt nedladdade bilden som tillförts under exportarbetet.

## Funktioner och kvarvarande beroenden

- **Extern bildvisning och bildmatchning.** Commons-bildmatchning anropar Wikimedia Commons Action API med CORS. Historiska bilder och miniatyrer kan laddas från Wikimedia och RAÄ på användarens begäran eller vid visning. Externa värdar, ändrade filer, CORS, kvoter och länkröta kan påverka dessa funktioner. Det lokala IIIF-exemplet och de redan incheckade bilderna finns på spegeln. Fotokällor och originalreferenser bevaras.
- **Arkiv, Wikidata och forskningsassistenter.** KB, Wikimedia, Wikidata, RAÄ och Riksarkivet öppnas som referenser. Forskningsprompter och JSON går att skapa lokalt. Extern AI, Riksarkivets MCP och QuickStatements är frivilliga arbetsflöden utanför webbplatsen och kräver respektive extern klient eller tjänst. De kan bytas eller användas manuellt.
- **Webbläsarfunktioner.** Röster, systemdelning och urklipp varierar med webbläsare och HTTPS. Projektet har befintliga reservvägar för delning. Personliga annoteringar och annan webbläsarlagring följer inte automatiskt mellan domäner. Se [BACKUP.md](BACKUP.md).
- **Beständiga identifierare.** Ursprungliga IRI:er och den lokala vokabulärens namnrymd är kvar i forskningsdata. De utgör historisk identitet och kan behöva en separat upplösningsstrategi om värden försvinner. Spegeln använder lokala navigeringsvägar. IIIF-resursadresserna i det genererade bygget följer spegeln och redigeraren accepterar äldre mål på samma canvas-sökväg. Tidigare offentlig länkning och sociala förhandsvisningar på den ursprungliga domänen kan inte styras från en ny domän.
- **Språk och innehåll.** Svenska och engelska gränssnitt ingår från version 75. Länkade originaltexter, evidens och fristående landningssidor har olika grad av översättning i källan. OCR, AI-illustrationer, kandidatkopplingar och preliminära plats- eller personuppgifter har kvar sina befintliga markeringar.
- **Reproducerbarhet.** Bygget själv behöver ingen nätverksåtkomst. Historiska generatorer och redaktionsmaterial utanför det hämtade Git-repot ingår inte. En säker förvaltning kan göras med versionshantering av källan, daterade exporter och oberoende statisk hosting.

## Återställningsprov

Provdatum 27 november 2026. Bygget kördes med Python 3.13.1 och en statisk server på loopback, under projektprefixet `/visby-domkyrkas-gravstenar/`. För webbläsarprovet användes Microsoft Edge 158.0.4370.45 i en ny profil, med Node 20.15.0 för själva teststyrningen.

| Kontroll | Resultat |
| --- | --- |
| HTTP och lokala filer | 4 097 ursprungliga filsökvägar gav HTTP 200. 2 861 distinkta lokala sökvägar från statisk HTML kontrollerades. Oförändrade data- och mediefiler jämfördes mot källan. |
| Katalog och källgraf | 414 unika gravposter i JSON och CSV. CSV-fälten kontrollerades mot JSON. Samlingsgrafen i JSON-LD är byte-identisk med originalet. |
| Gränssnitt och navigering | Sökning med namn, svenska och engelska, gravens delningsadress, FAIR-navigering och äldre personadress fungerade i webbläsaren. |
| IIIF | Den lokala bilden laddades i full originalstorlek. En provmarkering sparades och fanns kvar efter omladdning. Manifest och canvas använde spegeladresser. |
| Leverantörsberoende | Bygget hämtade inga externa paket. Webbläsarprovet blockerade externa HTTPS-anrop och såg inga förfrågningar till OpenAI eller Sites. Kvarvarande historiska IRI:er utvärderades som datavärden. |
| Externa länkar och integrationsfunktioner | Ingen fullständig länkstatuskontroll av externa webbplatser, Commons-sökningen eller träffkvaliteten i arkivregistren gjordes i återställningsprovet. |
