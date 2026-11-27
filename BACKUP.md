# Backup och återställning

Bevara ZIP-filen och den separata SHA-256-filen tillsammans. Behåll en kopia på ett annat lagringsmedium. Bevara `dist/`, `exports/`, `provenance/`, den versionerade byggkoden och Git-bundlen vid framtida arkivuttag. En dump från webbläsaren ersätter inte utvecklingskällan.

```sh
shasum -a 256 -c visby-domkyrkas-gravstenar-exit.zip.sha256
unzip visby-domkyrkas-gravstenar-exit.zip -d visby-restore
cd visby-restore
shasum -a 256 -c MANIFEST.sha256
git clone -b main visby-historik.bundle restore-repo
git -C restore-repo fsck --full
cd restore-repo
python3 tools/build.py public --public-url http://127.0.0.1:8000/
python3 -m http.server 8000 --bind 127.0.0.1 --directory public
```

ZIP-filen innehåller även ett källträd som kan användas med Python direkt. `MANIFEST.tsv` listar sökväg, byte och SHA-256. Inventeringen omfattar källträdet och Git-bundlen, med manifestens egna två filer undantagna för att undvika självberoende. ZIP-filens yttre checksumma täcker båda manifesten.

Starta webbplatsen från en loopbackadress för verifiering och kör `python3 tools/verify.py http://127.0.0.1:8000/ public` i ett andra terminalfönster. Kör webbläsarprovet med en Chromium-baserad webbläsare startad med en ny profil och en lokal DevTools-port. Med Node 20.15.0 används `node --experimental-websocket tools/browser-test.mjs http://127.0.0.1:8000/ http://127.0.0.1:9235`. Provet blockerar externa HTTPS-anrop och verifierar kärnfunktionerna. En senare kompatibel Node-version med inbyggd WebSocket kan köras utan flaggan.

## Webbplatsbesökares egna uppgifter

- Exportera egna IIIF-markeringar från den gamla adressens bildanalys för grav 47, via **Exportera annotationer**. Spara även proveniensexporten vid behov. Importera annotationsfilen i den nya spegeln. De båda versionerna använder samma planschbild och pixelkoordinater.
- Checklistor, besöksanteckningar, ruttval och språk ligger i webbläsarens lagring för den tidigare adressen. De följer inte automatiskt med till ny domän. Relevanta nycklar är `visby-tore-checklist`, `visby-tore-extra-v1`, `visby-route-selection`, `visby-language` och `visby-iiif47-annotations-v1`. Säkerhetskopiera bara egna uppgifter från den egna profilen. En användares importerade arbetsdata som endast fanns i en aktiv flik behöver sparas från fliken innan den stängs.

För återgång kan en känd commit återställas till ny katalog, byggas och publiceras via en värd ni kontrollerar. Om den tidigare domänen upphör att svara fortsätter spegeln att fungera och originalets historiska nätidentifierare blir svårare att lösa upp. Bevara kopplingen original-IRI → lokal väg och använd en egen domän för långsiktig förvaltning.
