# Detská izba

[Galéria](https://luke-1988.github.io/achatova/detska/) · [Pôdorys do L](podorys-L.png) · [Výšky STORÅ](STORA-3-vysky.jpg)

## Aktuálny variant 2B

[Od dverí](rev2B/2B-dvere.png) · [Od okna](rev2B/2B-okno.png) · [Otvorené skrinky bez horných lôžok](rev2B/otvorene.png)

V miestnosti 393 × 397 cm sú dve zrkadlové zostavy 104 × 205 cm. Súradnica y rastie od modrej steny ku vstupu. Pracovné dosky 148 × 60 cm sa presunuli z y = 52–200 na 2–150 cm. Rebríky sú na vnútorných bokoch postelí pred bočnicami skriniek v pásme 157–201 cm, pôvodne 4–48 cm. Doska začína 1 cm od bočnej steny a jej predná hrana je zapustená 43 cm od okraja postele. Nástupné otvory v zábranách sa posunuli spolu s nimi.

Navrhnutá skrinka je široká 104 cm, hlboká 52 cm a vysoká 142 cm. Zaberá y = 153–205 cm. Dve krídla na každej skrinke sa otvárajú smerom ku vstupu. Pri otvorení o 90° dosiahnu približne po y = 257 cm. Overené na geometrickom modeli. Ide o návrh, rozmery nábytku a pánty treba pred výrobou zamerať.

V priečinku rev2B spusti `blender -b --factory-startup -P model.py` (Blender 4.3.2). Vytvorí kontrolné pohľady dvere.png, okno.png a otvorene.png. Fotorealistické zábery s predponou 2B- sú vizualizácie upravené podľa pôvodných obrázkov z ten/. Presnú geometriu overuj v skripte. Prvá pracovná verzia s nesprávnym rebríkom je uložená len v rev2B/pracovne/. Postup úprav je v [zadaniach](rev2B/prompts.txt).

## Pôvodná session

Sada [ten/](ten/) obsahuje pôvodné varianty 1, 1B, 1C, 2A, 2B a 3 od dverí a od okna. Pôvodné 2B ostáva tu pre porovnanie. Zdrojové scény sú v skriptoch Pythonu, samostatný .blend v session nebol. Staršie skripty spúšťaj v pracovnej kópii so zachovanými relatívnymi cestami, môžu prepísať svoje výstupy.

V tomto priečinku spusti `python obnov.py` s Pythonom 3.9 alebo novším. Spojí časti šiestich väčších ZIP archívov, skontroluje 232 pôvodných súborov podľa [zoznamu](migracia.tsv) a existujúce súbory neprepíše. Všetky obrázky sú dostupné aj bez obnovy. Zoznam zachytáva okamih migrácie, ďalšie zmeny sleduje Git.
