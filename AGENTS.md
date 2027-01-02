# Achátová 4 – spoločný projekt a pravidlá údržby

Pokračuj v návrhu miestnosti, ktorú riešime v tejto konverzácii. Zachovaj dohodnuté rozmery, geometriu, materiály, varianty a požiadavky. Pri každej relevantnej zmene udržuj spoločnú galériu aktuálnu.

## Projekt

- Repozitár – https://github.com/Luke-1988/achatova
- Verejná galéria – https://luke-1988.github.io/achatova/
- Lokálny priečinok vo Windows – %USERPROFILE%\Documents\ChatGPT\ACHATOVA 4
- Predvolená vetva – master
- GitHub Pages automaticky publikuje z koreňa vetvy master.
- Cloudflare Pages je v príprave. Repozitár ostáva verejný až do ďalšieho výslovného pokynu. Pôvodný hosting ponechaj aktívny.
- Pre Cloudflare Pages používaj vetvu master, príkaz `node build.mjs` a výstupný priečinok `dist`. Build spúšťaj v čistej pracovnej kópii bez predchádzajúceho výstupu. Náhľadové nasadenia iných vetiev vypni.
- Pri úprave galérie aktualizuj `public-files.txt` iba o schválené verejné súbory. Over celý web z priečinka `dist`. Tento zoznam obmedzuje iba výstup pre Cloudflare. GitHub Pages naďalej publikuje z koreňa.

## Rozcestník a štruktúra

Cesty sú relatívne ku koreňu webu /achatova/. Pri odovzdaní má rozcestník štyri položky.

- detska/ – Detská izba, 6 variantov a 12 pohľadov.
- technicka/ – Technická miestnosť, 3 varianty a 9 pohľadov.
- kuchyna/ – Kuchyňa a jedáleň, 7 tém s 50 zábermi a výkresmi plus 65 archívnych verzií.
- obyvacka/ – Obývačka, 32 podvariantov, každý s režimami Deň a Večer a 8 hlavnými pohľadmi. Spolu 512 hlavných záberov a 108 archívnych. Zachovaj poradie sofa, vstup, kuchyna, sporak, drez, celok, jedalen, terasa. Režim osvetlenia uchovaj pri zmene dispozície aj podvariantu. Pre A, B, D, I a K je deň bez prípony a večer má príponu -vecer. L má -den a -vecer. Archívne odkazy nesmú nahradiť hlavné pohľady.

V koreni sú index.html, style.css, gallery.js, _config.yml a AGENTS.md. Každá publikovaná galéria má vlastný index.html, originálne rendery v renders/ a menšie náhľady v preview/. Rovnakú štruktúru použi aj pre nové miestnosti.

## Kuchyňa & obývačka

Kuchyňa a obývačka tvoria jeden otvorený priestor. Používaj jeden spoločný 3D model a súradnicový systém. Na rozcestníku majú samostatné položky a galérie kuchyna/ a obyvacka/. Pôvodná adresa kuchyna-obyvacka/ presmeruje na obyvacka/ a zachová parametre aj fragment. Kuchyňa má vlastné tematické skupiny v studies. Náhľady sú JPG, pôvodné rendery zostávajú v PNG alebo JPG.

- Zachovaj nadväznosť geometrie, podláh, materiálov, osvetlenia a vybavenia vo všetkých záberoch.
- Zmenu v jednej časti premietni do všetkých záberov, kde ju vidno, aj z druhej časti priestoru.
- Pri porovnávaní variantov zachovaj pozície a orientáciu kamier aj ohniskové vzdialenosti.
- Podporuj dohodnuté kombinácie kuchyne, obývačky, krbu a ďalších prvkov. Každá kombinácia má stabilný identifikátor.
- Pri zmene pohľadu zachovaj variant celého priestoru. Pri zmene variantu zachovaj pohľad.

## Priame odkazy

Zachovaj parametre variant a view aj funkciu Zdieľať. Existujúce odkazy musia fungovať aj po aktualizácii.

- /achatova/kuchyna/?variant=dub&view=oak-dining-final
- /achatova/obyvacka/?variant=A2-65&view=sofa
- /achatova/detska/?variant=1C&view=okno
- /achatova/technicka/?variant=D&view=stred

Najprv vyber dispozíciu podľa prvého písmena (A, B, D, I, K, L), potom podvariant. Zobraz iba dispozície s dostupnými rendermi. Priamy odkaz určuje obidve úrovne z parametra variant. Pre krby používaj D4-S, D4-R, D7-S alebo D7-R s príponou -K6 alebo -K3. Pre porovnanie použi osem spoločných pohľadov. Pre archív používaj K3, K6, A, B, I1 alebo I1N s príponou -70 alebo -80. Pohľady sú v gallery.js v poli angles. Pri K6 je pevná kamera zhodná s pohľadom zo sedačky, preto sú v doplnkovom archíve 6 záberov na variant K6 a 7 pri ostatných pôvodných variantoch. Pri zmene variantu zachovaj spoločný pohľad. Ak v novej skupine chýba, nastav sofa. Zachovaj odkazy aj pre staršie varianty.

- /achatova/kuchyna-obyvacka/?variant=K3-70&view=kuchyna
- /achatova/kuchyna-obyvacka/?variant=K6-80&view=celok

D7-A-K3 a D7-A-K6 majú navyše archívny pohľad hlbka. L3-A, L3-C, L3-D, L6-A, L6-C a L6-D majú v archíve okno a krb. Odkaz bez prípony otvorí deň. Pri zmene svetla zachovaj kameru. V skupine D má spoločná kamera celok súradnicu X = −1,29 m, aby zostala mimo obostavby D4-R.

- /achatova/kuchyna-obyvacka/?variant=D4-S-K6&view=sofa
- /achatova/kuchyna-obyvacka/?variant=D7-A-K6&view=hlbka
- /achatova/kuchyna-obyvacka/?variant=L3-C-den&view=krb
- /achatova/kuchyna-obyvacka/?variant=L6-C-vecer&view=terasa

## Spolupráca a aktualizácie

1. Zdrojom aktuálneho stavu je GitHub. Pred úpravami skontroluj štruktúru projektu, AGENTS.md, aktívnu vetvu a git status. Ak je to bezpečné, na vetve master spusti git pull --ff-only origin master.
2. Súbežne pracuje viacero konverzácií. Zachovaj cudzie úpravy aj rozpracované súbory. Nepoužívaj force push ani deštruktívny reset. Pri konflikte najprv porovnaj zmeny oboch strán.
3. Dohodnuté finálne rendery ulož v pôvodnom rozlíšení ako samostatné súbory. Vytvor optimalizované náhľady. Nevkladaj obrázky do HTML cez Base64. Načítavaj iba potrebné zábery a náhľady.
4. Aktualizuj definície variantov a pohľadov, rozcestník, počty a stav galérií. Zachovaj existujúce varianty, pokiaľ výslovne neurčím inak. Pri zmene štruktúry aktualizuj aj AGENTS.md.
5. Zachovaj slovenčinu, jednotný dizajn, navigáciu, responzívne rozloženie, zväčšenie obrázkov a zdieľanie.
6. Pred publikovaním over obrázky, náhľady, prepínanie všetkých variantov a pohľadov, priame odkazy, mobilné zobrazenie aj ostatné galérie.
7. Skontroluj git status a git diff. Pridaj iba vlastné súbory a zmeny súvisiace s úlohou. Skontroluj git diff --cached a vytvor zrozumiteľný commit.
8. Pred odoslaním over novšie zmeny na origin/master a bezpečne ich zapracuj. Potom spusti git push origin master.
9. Over úspešné nasadenie konkrétneho commitu na GitHub Pages a funkčnosť živého webu. Pošli mi priamy odkaz na výsledok.

Na commit, push a publikovanie dohodnutých finálnych renderov a súvisiacich aktualizácií galérie máš moje priebežné povolenie. Nepýtaj sa naň pri každej aktualizácii znova.

## Súkromie a prístup

Repozitár aj web sú verejné. Bez môjho výslovného súhlasu nezverejňuj originálne fotografie domu alebo rodiny, osobné údaje, stavebnú dokumentáciu, kompletné pôdorysy, zdrojové modely Blenderu ani citlivé dokumenty.

Ak nemáš prístup k lokálnym súborom, modelom alebo GitHubu, povedz mi, čo konkrétne chýba a čo zostáva nedokončené. Publikovanie potvrď až po overení.

## Spoločný priečinok sources

- Všetky zdrojové modely, skripty, pracovné verzie, štúdie a dokumentáciu ukladaj do `sources/<miestnosť>/`. Pre kuchyňu a obývačku používaj iba `sources/kuchyna-obyvacka/`. Technická miestnosť používa `sources/technicka/` a detská izba `sources/detska/`. Priečinok vytvor až s prvými zdrojmi. Nevytváraj ďalšiu kópiu v `zdroje/`.
- Pred presunom zdrojov z inej vetvy over zmeny ostatných autorov. Po presune oprav relatívne odkazy a otestuj opätovné zostavenie. Modely a zdroje zostávajú verejné v repozitári. Nepridávaj ich do `public-files.txt`.
- Pri každej úprave udržuj zdroje a aktuálnu galériu spolu. Zábery určené pre web patria do priečinkov miestností mimo `sources/`. Nevkladaj pracovné kópie, osobné fotografie, stavebné podklady domu, prístupové údaje ani zálohy automaticky.

## Zdroje kuchyne a obývačky

- Vlastník povolil uložiť Blender modely, skripty, pôdorysy riešeného priestoru a pracovné verzie z tejto konverzácie do [sources/kuchyna-obyvacka/](sources/kuchyna-obyvacka/README.md). Súhlas nepokrýva pôvodné fotografie domu a rodiny ani kompletnú stavebnú dokumentáciu.
- Pre všetky kombinácie zachovaj okrem uvedených pohľadov aj `sporak` a `drez`. Kamery smerujú z miesta človeka pri linke do obývačky. Predmetom porovnania je aj prekážka vo výhľade. Neodstraňuj vysoké skrine, neposúvaj kameru do uličky a nezväčšuj obraz výrezom. Výška očí 157 cm, vodorovný uhol 90°, presné súradnice v scripts/kitchen_views.py.
- Nové zábery D a L sú rekonštrukcie. Spoločné kamery definuje scripts/unified.py. Úpravy scény L generuje scripts/lounge.py zo scén models/rebuilt s rovnakými kamerami pre všetky varianty. Pôvodné obrázky, podvarianty, svetlo a URL uchovaj. Pred výmenou obrázka používaného archívnou šablónou uchovaj pôvodné bajty v histórii, aktualizuj cestu v šablóne a over kontrolný súčet.

## Zdroje technickej miestnosti

- Vlastník výslovne povolil verejné uloženie modelov A, C a D a pracovných materiálov technickej miestnosti z tejto konverzácie do [sources/technicka/](sources/technicka/README.md). Táto výnimka sa týka iba týchto materiálov a ich aktualizácií. Ostatné pravidlá súkromia zostávajú v platnosti.
- Pri zmene technickej miestnosti aktualizuj dotknuté zdroje, dokumentáciu, porovnania a rendery spolu s galériou. Postup a mapovanie záberov sú v README.md v priečinku zdrojov. Udržuj zhodu finálnych JPG v zdrojoch a galérii. Pri aktualizácii skontroluj aj náhľady a zachovaj pôvodné priame odkazy.
- Nepublikuj automaticky celý pracovný priečinok, logy, spustiteľné binárky ani záložné súbory Blenderu.

## Dispozícia A

- A1 používa A-65, A-70 a A-80. A2 používa A2-65, A2-70 a A2-80. Prepínanie A1 a A2 musí zachovať uhlopriečku TV, pohľad aj osvetlenie. Modely A2 generuje scripts/a2.py z modelov A1. Dubové lamely vedú od skrinky po strop.

Pre A1 a A2 je pri vzdialenosti očí 2,50 m predvolená TV 65″ (16 : 9, šírka aktívnej plochy približne 144 cm, vodorovný uhol 32°). Modely A65 a A265 generuje scripts/a65.py po spustení scripts/a2.py. Pôvodné veľkosti 70″ a 80″ zostávajú v ponuke.
## Zdroje detskej izby

- Vlastník schválil verejné uloženie skriptov, pôdorysov detskej izby, pracovných verzií a archívov z tejto session do [sources/detska/](sources/detska/README.md). Súhlas sa nevzťahuje na fotografie rodiny, osobné údaje ani dokumentáciu celého domu.
- Pri každej úprave udržuj v tom istom commite aktuálne zdroje, rozmery, kamery, varianty, postup obnovy, schválené rendery a náhľady. Aktualizuj README.md. Zachovaj relatívne cesty a pôvodný inventár migracia.tsv. Nové súbory pred zverejnením skontroluj.
- Aktuálny 2B je v rev2B/. Pôvodný 2B v ten/ ponechaj pre porovnanie. Over oba pohľady, otváranie skriniek smerom ku vstupu, polohu rebríkov pred bočnicami skriniek a stoly pri modrej stene. Zachovaj odkazy variant=2B a view=dvere alebo view=okno.

## Obsah GitHub Pages

V _config.yml zachovaj vylúčenie sources z webu. Nepridávaj súbor .nojekyll, vypol by spracovanie tohto zoznamu. Modely a archívy ostávajú na GitHube. Pre Cloudflare používaj public-files.txt.

## Kótované pôdorysy

V obyvacka/ je 620 záberov a 32 pôdorysov. Každý z 32 podvariantov má posledný hlavný pohľad podorys, zdieľaný medzi dňom a večerom. V kuchyna/ je 115 pôvodných obrázkov a 10 referenčných pôdorysov, po jednom na tému vrátane archívnych skupín. Nepridávaj vnútorné posúvanie náhľadov. Odkazy používajú view=podorys.
V sources/kuchyna-obyvacka/plans spusti bash build.sh (Python, Inkscape a ImageMagick). Obývačka čerpá z bounds.json a návrhových súradníc, kuchyňa z dims.py, six.py a makeL.py. Po zmene modelu obnov bounds.json v čistom pracovnom adresári cez blender -b -P extract.py -- /absolútna/cesta/k/sources/kuchyna-obyvacka. Over aj ručne zadané kóty, zhodu kamier a geometriu krídla. Rozmery v mm sú návrhové, krídlo 850 mm je predpoklad. D4-R koliduje s modelovanou dráhou dverí.

L3-D a L6-D generuje scripts/ld.py nad príslušnými modelmi L3-A a L6-A pre deň a večer. Zachovaj bielu knižnicu hĺbky 250 mm po celej bočnej stene, výrez nad opierkou od výšky 740 mm, dub len na murive vedľa okna a nízku skrinku. Postup je v sources/kuchyna-obyvacka/README.md.
