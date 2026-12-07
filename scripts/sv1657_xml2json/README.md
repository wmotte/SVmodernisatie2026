# sv1657_xml2json

Zet de DBNL-XML van de Statenvertaling 1657 (`_sta001stat02_01.xml`) om naar de JSON-bestanden in `input.sv/` van SVmodernisatie2026: één bestand per hoofdstuk, `input.sv/<BOEK>/<BOEK>.<hoofdstuk>.json`.

## Waarom dit script

Toen SVmodernisatie2026 begon, stond de Statenvertaling 1657 op DBNL als ‘Auteursrechtvrij’. Die vermelding linkte naar de standaardtekst van DBNL:

> “Het auteursrecht op dit werk is verlopen. Dat betekent dat het behoort tot het publieke domein. Iedereen mag het vrij hergebruiken voor ieder doel. Je mag het werk downloaden, printen en verder verspreiden, zowel digitaal als op papier.”

Op basis daarvan ging de tekst rechtstreeks in de repo. Inmiddels staat dezelfde pagina als ‘Auteursrechtelijk beschermd’, met in de titel ‘(Statenvertaling 1657)(1972)’. Dat jaartal wijst naar de facsimile-uitgave van 1972, waarnaar DBNL de tekst heeft gemaakt. De wijziging viel ergens na januari 2025, vermoedelijk medio 2026: het logboek van het bestand noemt een aanpassing op 29 juli 2026.

Iedereen kan met deze scripts de XML bij DBNL downloaden en hem lokaal omzetten naar het formaat van de repo, met dezelfde post hoc correcties. Daarnaast documenteert het hoe de repo-tekst van de XML afwijkt. De XML bevat namelijk opmaakresten en inhoudelijke fouten; de tekst in de repo is dus een gecorrigeerde versie.

**21 januari 2025** (Wayback Machine, [snapshot](https://web.archive.org/web/20250121162704/https://www.dbnl.org/tekst/_sta001stat02_01/)): achter de titel ‘(1657)’, het doorgestreepte ©-teken en ‘Auteursrechtvrij’.

![DBNL, 21 januari 2025](img/dbnl_2025-01-21_auteursrechtvrij.jpg)

**7 december 2026** ([dbnl.org](https://www.dbnl.org/tekst/_sta001stat02_01/)): achter de titel ‘(Statenvertaling 1657) (1972)’, een gewoon ©-teken en ‘Auteursrechtelijk beschermd’.

![DBNL, 7 december 2026](img/dbnl_2026-12-07_auteursrechtelijk_beschermd.jpg)

## Gebruik

De map staat in `scripts/sv1657_xml2json/` van SVmodernisatie2026. Alle opdrachten hieronder draai je vanuit die map; `../../input.sv` is dan de `input.sv` van de repo. Alleen de standaardbibliotheek van Python 3.11+ is nodig, plus `git` voor stap 3.

Stap 1, de XML ophalen:

```sh
python3 download_xml.py --versie 2025 --doelmap xml    # basis van input.sv (Wayback, 21 januari 2025)
python3 download_xml.py --doelmap xml                  # huidige versie van dbnl.org
```

Het script controleert of het bestand TEI-XML is en toont de SHA-256 met de versie die erbij hoort. Een onbekende hash bij de huidige versie betekent meestal dat DBNL de XML opnieuw heeft bijgewerkt.

Stap 2, omzetten:

```sh
python3 sv_xml2json.py xml/_sta001stat02_01_20250121.xml uit \
    --source-dir ../../input.sv \
    --corrections corrections.json \
    --source-extra source_text_extra.json
```

- `--source-dir` neemt per vers het `source_text`-veld (Hebreeuws of Grieks) over uit een bestaande `input.sv`. Zonder deze optie blijft `source_text` leeg. De grondtekst staat niet in de DBNL-XML.
- `--corrections` past de handmatige correcties uit `corrections.json` toe.
- `--source-extra` vult de grondtekst aan van verzen die in `input.sv` ontbreken. Nu alleen Jes. 15:4, uit de Westminster Leningrad Codex van OSHB (publiek domein), met de holem male in dezelfde schrijfwijze als de rest van `input.sv`.
- Waarschuwingen over afwijkingen in de XML komen op stderr, telkens beginnend met `LET OP:`.

Stap 3, verschillen met `input.sv` als git-patches:

```sh
python3 repo_patch.py uit ../../input.sv repo_patches
cd ../..
git apply --check scripts/sv1657_xml2json/repo_patches/01_inhoud.patch
```

`repo_patch.py` maakt tot drie patches die op elkaar voortbouwen en in volgorde worden toegepast: `01_inhoud` (ontbrekende of afwijkende tekst, ook hele verzen en epilogen), `02_noten` (kanttekeningen en verwijzingen zonder `<…>` of `$…$`) en `03_opmaak` (afbreekstreepjes, spaties, apostroffen). Elk bestand houdt zijn eigen inspringing en wel of geen slotregel, zodat een patch alleen de gewijzigde regels raakt. Velden die alleen in `input.sv` bestaan blijven ongemoeid, en een stap zonder wijzigingen levert geen bestand op.

Stap 4, vergelijken en rapporteren:

```sh
python3 compare.py uit ../../input.sv rapporten/verschil_conversie_vs_repo.md \
    --udiff rapporten/verschil_conversie_vs_repo.patch --labels "conversie,repo"
```

Het rapport deelt elk verschil in als inhoudelijk, ontbrekend, notemarkering of opmaak en toont het als woorddiff (`[-alleen links-]`, `{+alleen rechts+}`). Op dezelfde manier vergelijk je een conversie zonder en met `--corrections`, of de conversies van twee XML-versies.

`xml/`, `uit/`, `rapporten/` en `repo_patches/` staan in `.gitignore`: de XML valt onder het auteursrecht van DBNL, en de rest is gegenereerd.

Tests:

```sh
python3 -m unittest discover -s tests -v
SV_XML=xml/_sta001stat02_01_20250121.xml python3 -m unittest discover -s tests -v   # met integratietest
```

De integratietest zet de hele XML om, controleert dat er geen tekst alleen in `input.sv` staat, en past de patches toe op een kopie van `input.sv`; daarna mag er geen verschil meer zijn.

## Uitvoer

Per hoofdstuk de sleutels `book`, `chapter`, `introduction` en `verses` (`verse_number`, `text`, `source_text`), en bij het laatste hoofdstuk van een boek ook `epilogue` (onderschrift plus ‘Eynde van …’). Kanttekeningen staan tussen `<…>`, kruisverwijzingen tussen `$…$`. De JSON is ingesprongen met 2 spaties, in UTF-8, zonder slotregel, zoals de meeste bestanden in `input.sv`.

## Fouten in de XML die het script opvangt

- `[kolom]`, `[kolom 2]`, `[fol. …]` en `[afbeelding]` staan als tekst in de verzen, soms midden in een afgebroken woord (`inne-[kolom 2]men`). Het script haalt ze weg en plakt het woord weer aan elkaar.
- 1 Kronieken 12 heeft hoofdstukcode `bib1kro013`. Het hoofdstuknummer komt daarom uit de meerderheid van de verscodes.
- Ezechiël 10 en 11 gebruiken verscodes met vier cijfers (`bibezec0010:01`).
- Psalm 101 staat in twee blokken; die worden samengevoegd.
- Jesaja 15:4 zit als alinea ‘4 …’ in vers 3 en wordt afgesplitst.
- Noten met een onregelmatig nummer, zoals `n="24[25]"`, blijven kanttekeningen.
- De Hebreeuwse letterkoppen van Psalm 119 (ALEPH., BETH., …) vallen weg.

## Correcties (`corrections.json`)

Negen fouten in verwijzingen en Griekse woorden, dezelfde die de repo al verbeterd had: Hand. 9:3, Kol. 1:13, Jak. 2:23, Joh. 8:38 en 19:25, Luk. 1:53, Matt. 24:42 en twee Griekse woorden in Matt. 27:9. Elke regel geeft ook de reden.
