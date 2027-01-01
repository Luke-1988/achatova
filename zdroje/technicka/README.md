# Technická miestnosť • 1.02

[Živá galéria](https://luke-1988.github.io/achatova/technicka/?variant=D&view=stred) · [Porovnanie](history/Technicka-rendery.jpg) · [Staršia séria](history/Technicka-9-pohladov.jpg)

## Rozpracované varianty

| Model | Zľava doprava | Prístup k bojleru podľa modelu |
|---|---|---|
| [A](Achatova-A.blend) | Veža, dve zásuvkové skrinky, doska hĺbky 63,5 cm | 27,6 cm pri dvierkach sušičky |
| [C](Achatova-C.blend) | Plytký stĺpec, veža, zásuvky s doskou | 57,7 cm po čelo |
| [D](Achatova-D.blend) | Plytký stĺpec, práčka, sušička pod spoločnou doskou | 57,7 cm po čelo |

Žiadny variant zatiaľ nie je vybraný na realizáciu. Pohyblivá veža A bola iba úvaha. B bol návrh s menšou hĺbkou, nemá samostatný model. Alternatívou pri C je malé umývadlo, v zobrazenom modeli nie je. V D má doska hĺbku 80 cm, horný povrch 89 cm nad podlahou a pred čelami zostáva 40,8 cm. Skrinky nad doskou majú výšku 80 + 60 cm, spodná hrana je vo výške 89,5 cm.

## Rozmery v centimetroch

Zamerané údaje sú výška stropu 270 a otvor 96,9. Z projektu vychádza šírka 185 a dĺžka 282,5. Zachovať súvislú zadnú stenu, oblý podhľad pod schodmi a otvor bez priečky pri ľavej skrini. Okno na pravej stene je vysoko. Rozmer 70 × 60 je odhad. Parapet 155 a začiatok 49 od zadnej steny sú polohy v modeli. BOAXEL siaha od okna ku vstupnej stene s mrazničkou v poslednom poli. Bicykle sú pre prehľadnosť vynechané.

Vľavo je pod schodmi ležatý ELÍZ EURO 120. V modeli je použitá verzia X, dĺžka 117 a priemer 46,2. Hĺbka výklenku 127,5, os nádrže 96 nad podlahou a 28 od zadnej steny, čelo 9 vo výklenku. Presný typový dodatok, poloha nádrže a tvar oblúka zostávajú na overenie.

Čelá METOD sú matné biele, úchytky kovové, doska svetlý dub a dlažba sivá. Zachovať hornú hranu 229,5 a voľných 40,5 nad zostavou. Plytký stĺpec je zložený z 80 + 80 + 60 nad soklom 9,5. Hĺbka s lištou 37,6 plus čelo 1,6. Montážne rezervy, nosnosť, otváranie okna a servisný prístup treba pred realizáciou overiť.

| Spotrebič | Šírka × výška × maximálna hĺbka | Telo | Modelová medzera vzadu |
|---|---|---|---|
| AEG L7FEE68SC | 59,7 × 84,7 × 60 | 57,6 | 7 |
| AEG T8DBE68SC | 59,6 × 85 × 66,3 | 63,6 | 3 |

Medzikus v modeli má 3,3 cm. Výsledná výška veže je 173 cm. Medzery a medzikus sú predpoklady. Ovládacie panely a bubny sú štylizované.

## Kamery

Začiatok je v ľavom zadnom rohu hlavnej miestnosti pri podlahe. +X doprava, −Y ku dverám, +Z hore. Všetky zábery majú pomer 21 : 25. Rotácia X 90°, Y 0°.

| Číslo | Webový identifikátor | XYZ v metroch | Rotácia Z | Objektív | Shift Y |
|---|---|---|---|---|---|
| 1 | dvere | 0.65, −2.825, 1.28 | −6.5° | 24 mm | −0.034 |
| 2 | stred | 0.925, −1.4125, 1.17 | 0° | 9.1 mm | 0 |
| 3 | bojler | 0.925, −1.4125, 1.17 | 43° | 16 mm | 0 |

## Reprodukcia a údržba

Každý súbor Blender 4.3.2 obsahuje tri kolekcie A, C a D. Aktívna je zostava podľa názvu súboru. Zmeny spoločných prvkov premietni do všetkých súborov. Geometriu upravuj v pracovnej kópii. Vstupné modely over cez `blender -b --python-exit-code 1 -P check_models.py`. Skript final.py vytvára pôvodnú scénu od začiatku a prepisuje modely, preto ho používaj iba v prázdnom adresári. Pôvodný príkaz je `blender -b -t 8 -P final.py -- 900 10 CDA`.

V koreňovom priečinku zdrojov sú pôvodné PNG z Blenderu, vo views ich odšumené verzie. History obsahuje aj staré skice a prvé koncepty C a D s nepresnou geometriou. Pri zmenách vychádzaj z modelov. Finálne JPG vznikajú samostatným výpočtom cez Embree 4. F12 v Blenderi zobrazí iné materiály a svetlo.

V pracovnej kópii v priečinku photo spusti postupne na Linuxe s Blenderom, g++, OpenMP, Embree 4 a ImageMagick:

```sh
blender -b --python-exit-code 1 -P export.py
bash all.sh > render.log 2>&1 && bash process.sh
bash sheet.sh
```

Export zapisuje .geo, .items a .cam. Skontroluj zhodu kamier a porovnaj všetkých deväť výstupov. Do galérie patrí napríklad photo/views/C2.jpg pod názvom technicka/renders/C-stred.jpg. Zachovaj rozlíšenie 1260 × 1500 a vytvor aj náhľad pre web. Pri každej relevantnej zmene aktualizuj modely, skripty, dokumentáciu, dotknuté rendery a náhľady spolu. Nikdy automaticky nepridávaj celý pracovný priečinok.

## Lokálne porovnanie

Otvor Technicka-rendery.html. Klávesy A, C, D menia variant, 1, 2, 3 prepínajú pohľady a medzerník prepína starú a novú sériu. Porovnanie.html obsahuje iba staršiu sériu. Obidve stránky používajú relatívne odkazy na súbory. Po zmene šablón spusti z koreňa týchto materiálov `python prepare.py`, potom `node verify.js` a `node photo/verify.js`. Pri regenerovaní obrázkov najprv vytvor pracovnú kópiu. Výstupy v photo/views sú finálne, photo/preview slúži na kontaktný hárok a nie je náhradou webových náhľadov.
