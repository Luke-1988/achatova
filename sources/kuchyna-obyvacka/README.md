# Kuchyňa a obývačka

[Kuchyňa a jedáleň](https://luke-1988.github.io/achatova/kuchyna/) · [Obývačka](https://luke-1988.github.io/achatova/obyvacka/) · [Od drezu](https://luke-1988.github.io/achatova/obyvacka/?variant=K6-70&view=drez) · [Od sporáka](https://luke-1988.github.io/achatova/obyvacka/?variant=K6-70&view=sporak)

## Čo otvoriť

| Adresár | Obsah |
|---|---|
| [models](models/) | 12 pôvodných kombinácií TV a dispozícií, 9 pracovných scén od prvého návrhu po Kitchen-sightlines, pôvodné kamery v JSON |
| [models/rebuilt](models/rebuilt/) | Pracovné scény D a L pre výhľad z kuchyne zostavené zo základov K370 a K670 a rozmerov zo štúdií |
| [scripts](scripts/) | Skripty pre Blender, výkresy, spracovanie obrazu a obnovenie exportov |
| [plans](plans/) | Pôdorysy otvoreného priestoru a varianty krbu. Štúdie sú orientačné, pred realizáciou treba overiť rozmery, napojenie a odstupy. |
| [history](history/) | Pracovné rendery a porovnania vrátane starších verzií 4K záberov |
| [concepts](concepts/) | Ilustračné návrhy interiéru z úvodnej fázy |
| [archive](archive/) | Šablóny historických exportov so súčtami SHA-256 |
| [Finálne zábery](../../obyvacka/renders/) | Jediná aktívna sada súborov pre web. Variant a kamera sú v názve. |

Scénu pre K3 so 70″ TV otvor v [K370.blend](models/K370.blend). Rovnaké pravidlo platí pre A, B, I1, I1N, K3 a K6 a prípony 70 a 80. Staršie štúdie kuchyne a jedálne používajú pôvodné názvy. L-bench a Full-L označujú sedenie pri jedálenskom stole. Nie sú to dispozície obývačky L3 a L6.

Pôvodné scény D a L neboli v archíve. Nové zdrojové scény používajú dostupný model K3 alebo K6, výkresy a rekonštrukciu viditeľných prvkov. Detaily televíznej steny, dekorácií a večerné svetlo sú približné. Na posúdenie pôvodného návrhu použi aj archívne obrázky. Obostavba krbu D4-R koliduje s pôvodným krídlom dverí.

## Výhľad pri práci v kuchyni

V oboch prípadoch ide o otočenie na mieste. Človek stojí pri linke a pozerá smerom k obývačke. Z drezu tvorí významnú časť výhľadu zostava s rúrou. Pri sporáku je vidno úzky priehľad popri nej. Rovnaký výhľad v niektorých variantoch je prirodzeným následkom zakrytia.

| Kamera | X, Y, Z v metroch | Smer od +X k −Y | Ohnisko |
|---|---|---|---|
| drez | 1,275 / −0,970 / 1,570 | 135° | 18 mm |
| sporak | 2,470 / −1,610 / 1,570 | 141° | 18 mm |

Snímač má šírku 36 mm. Vodorovný uhol je 90°. Optická os je vodorovná, posun Y je −0,075. Záber 1536 × 960 má pomer 16 : 10. Umiestnenie očí je návrhové. Pôvodné testy s iným smerovaním sú v histórii.

## Opakovanie renderovania

Blender 4.3.2, Cycles CPU. Z koreňa repozitára spusti v Bash nasledujúci príklad. Použi čistý pracovný priečinok mimo repozitára. Postproces bol overený v Linuxe s Python 3.12, NumPy, Pillow a oidn 0.2.1.

```bash
src=sources/kuchyna-obyvacka
out=$(mktemp -d)
SAVE_SCENES=1 blender -b --python-exit-code 1 -P "$src/scripts/kitchen_views.py" -- "$out" K6-70 D4-S-K6 L3-C-vecer
python "$src/scripts/finish_views.py" "$out" "$out/gallery"
```

Zadaj ďalšie identifikátory z [gallery.js](../../gallery.js) ako samostatné argumenty. Prepínač prostredia SCENES_ONLY=1 spolu so SAVE_SCENES=1 uloží iba scény. Značka .ready vzniká až po uložení PNG. Vygenerované JPG a náhľady po kontrole nahraď v galérii spoločne. Historické skripty používajú relatívne cesty a môžu prepísať pracovné výstupy. Spúšťaj ich iba v oddelenej kópii.

## Obnovenie starších verzií

Súbory HTML, PDF a ZIP mali veľa spoločných obrázkov. Šablóny zachovávajú pôvodné dáta a odkazy na presné súbory v repozitári. Z koreňa spusti nasledujúci príkaz pre vytvorenie samostatných exportov mimo projektu.

```bash
python sources/kuchyna-obyvacka/scripts/restore.py ../achatova-export
```

Obnovia sa Living-room.html, Living-room-L.html, Living-room-D7.html, K3-K6-galeria.html, Living-room(1).pdf a Living-room(1).zip. Skript porovná bajty so zoznamom [sha256.json](archive/sha256.json). Rovnako pomenované kópie s rovnakým obsahom sú uložené iba raz. Pôvodné fotografie domu ani stavebná dokumentácia sem nepatria.

## Jednotná sada kamier

Pracovný export používa 32 podvariantov. Osvetlenie je samostatná voľba. Hlavná sada má vždy poradie `sofa vstup kuchyna sporak drez celok jedalen terasa`. Zachovaj pôvodné ID pre deň. Pre večer pridaj príponu `-vecer`. V sérii L sú obe prípony povinné. Archívne ID a historické priame odkazy ostávajú platné.

V priečinku zdrojov tejto miestnosti možno vyrenderovať napríklad večerný pohľad zo vstupu takto. Pre L použi priamo súbor zodpovedajúceho osvetlenia v models/rebuilt. Pri ostatných variantoch vynechaj pre deň premennú NIGHT. Pri každej úprave svetla alebo modelu vyber nový prázdny výstupný priečinok.

```bash
out=$(mktemp -d)
NIGHT=1 blender -b models/rebuilt/D4-S-K3.blend --python-exit-code 1 -P scripts/unified.py -- "$out" vstup
python scripts/finish_views.py "$out" "$out/gallery"
```

Skript unified.py používa pri sérii L aj lounge.py a grafiku concepts/print.jpg. Kamera zo sedačky sleduje orientáciu zostavy. Základné uhly zodpovedajú kamerám v modeloch. Staré obrázky L pre obnovenie exportov sú v history/L-original. Pracovný archív neobsahuje koláž osobných fotografií thumb.jpg ani nezverejnený súbor Oak-dining-oak.png.

A1 používa pôvodné modely A70 a A80. Pre A2 spusti z priečinka zdrojov miestnosti `blender -b --python-exit-code 1 -P scripts/a2.py`. Výstupom sú scény A270 a A280 v models/rebuilt. Pri výške skrinky 55 cm a strope vo výške 265 cm sú lamely vysoké 210 cm. Panel má 45 lamiel, rozmer 28 × 60 mm, medzera 16 mm a celková šírka 1964 mm. Ide o návrhové rozmery.

Pre A1 a A2 je pri vzdialenosti očí 2,50 m predvolená TV 65″ (16 : 9, šírka aktívnej plochy približne 144 cm, vodorovný uhol 32°). Modely A65 a A265 generuje scripts/a65.py po spustení scripts/a2.py. Pôvodné veľkosti 70″ a 80″ zostávajú v ponuke.

Obe galérie čerpajú zo spoločného priestoru. Mapovanie kuchynských záberov na pracovné súbory je v [kitchen.json](kitchen.json).

## L3-D a L6-D

Sú odvodené zo zodpovedajúcich denných a večerných scén A. Pre každý záber sa používa rovnaká geometria a kamera zo spoločnej sady. Návrhový rozmer knižnice je 4208 × 250 × 2650 mm. Od steny za sedačkou ide od 90 po 4298 mm. Prvých 1140 mm začína vo výške 740 mm nad podlahou, aby ostala voľná opierka vysoká 628 mm. Ide o prispôsobenie existujúcej knižnice. Členenie políc je návrhové. Kotvenie horných polí, TV a konzolovej skrinky musí vyriešiť výrobca nábytku. Dubový panel na murive má 1590 × 28 × 2650 mm. Skrinka má korpus 1800 × 300 × 230 mm, čelá presahujú o 16 mm. Spodná hrana je vo výške 170 mm. Pôdorysy odvodzuje plans/draw.py zo spoločných prvkov A a kót doplnených v ld.py.

```bash
out=$(mktemp -d)
for base in L3-A L6-A; do
  for light in den vecer; do
    WIDTH=1600 SPP=14 blender -b "models/rebuilt/$base-$light.blend" --python-exit-code 1 -P scripts/ld.py -- "$out" kuchyna sofa terasa celok vstup jedalen sporak drez okno krb
  done
done
python scripts/finish_views.py "$out" "$out/gallery"
```
