# Visby domkyrkas gravstenar

Källkod och portabel utgåva av den levande utställningen om J. W. Hamners inventarium. Exporten utgår från den publicerade Sites-versionen 75, Git-commit `904efa3af542c2854ff7285194c84c5046688073`. Den svenska och engelska webbversionen finns i samma gränssnitt, med `?lang=sv` respektive `?lang=en`.

[https://github.com/salgo60/visby-domkyrkas-gravstenar](https://visby-domkyrkas-gravstenar.salgo60.chatgpt.site/)

<img width="1678" height="937" alt="image" src="https://github.com/user-attachments/assets/f91dd06d-91d2-4285-8c19-0f066897847b" />


## Starta lokalt

Använd Python 3.13.1, den verifierade versionen. Bygget använder bara standardbiblioteket. Git behövs för versionshistoriken. Ingen installation från npm eller PyPI behövs.

```sh
python3 tools/build.py public --public-url http://127.0.0.1:8000/
python3 -m http.server 8000 --bind 127.0.0.1 --directory public
```

Öppna [den lokala webbplatsen](http://127.0.0.1:8000/) eller [den engelska ingången](http://127.0.0.1:8000/?lang=en). Använd en ny utkatalog för varje bygge. För produktion används vanlig statisk HTTPS-hosting med katalogindex. Ange värdens fullständiga basadress i `--public-url`, inklusive eventuell projektkatalog. Den styr absoluta adresser för sociala förhandsvisningar och den publicerbara IIIF-prototypen. Se mall i `site-config.example.json`.

## Utveckla vidare

`dist/` är både originalets källträd och dess deploybara webbplats. Huvudgränssnittet ligger i `dist/index.html`. Hjälpkod, språkordlistor och data ligger bredvid. Redigera de relevanta källfilerna och bygg till en ny katalog. Originalutgåvan går att återläsa ur Git. Gravkatalogen finns både inbäddad i startsidan och i separata länkade datafiler. Synkronisera dessa när gravuppgifter ändras. Eventuella äldre generatorer för de förgenererade landningssidorna fanns inte i Sites-repot.

```sh
python3 tools/export_data.py
python3 tools/verify.py http://127.0.0.1:8000/ public
```

## GitHub Pages

Repo-mål är `salgo60/visby-domkyrkas-gravstenar`. Projektadressen på Pages blir normalt `https://salgo60.github.io/visby-domkyrkas-gravstenar/`. Det statiska bygget stöder projektprefix och innehåller `.nojekyll`. Bygg för just den adress som ska användas.

```sh
python3 tools/build.py pages-output --public-url https://salgo60.github.io/visby-domkyrkas-gravstenar/
```

När publiceringsrättigheterna är klara kan `main` pushas till det avsedda repot. Skapa en separat publiceringsgren `gh-pages` med innehållet i `pages-output/` direkt i grenroten, inklusive `.nojekyll`. Välj **Settings → Pages → Deploy from a branch → gh-pages → / (root)**. För senare utgåvor ersätt innehållet i publiceringsgrenen med det nya statiska bygget och committa. Spara källkoden på `main` och bygg på nytt vid byte av värd. En egen DNS-domän ger projektet kontroll över framtida publika adresser. [GitHub Pages dokumentation](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages)

Repo och Pages har förberetts lokalt. Läs [rättighets- och beroenderapporten](REPORT.md) innan en offentlig push eller publicering.

## Data och dokumentation

- [Arkitektur och datamodell](ARCHITECTURE.md)
- [Backup och återställning](BACKUP.md)
- [Rättigheter, beroenden och begränsningar](REPORT.md)
- [Gravstenar i JSON](exports/gravstenar.json), [CSV](exports/gravstenar.csv) och [JSON-LD](exports/gravstenar.jsonld)
- [Sites-utgåvor och käll-commits](provenance/sites-versions.json)
