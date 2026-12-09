# De Statenvertaling, leesbaar gemaakt

**Een zorgvuldige opfrisbeurt van de Statenvertaling van 1657 — de
ouderwetse spelling en woorden weggepoetst, alles wat de vertaling
bijzonder maakt bewaard.**

Dit project zet de Statenvertaling (2e druk, 1657) om naar
hedendaags Nederlands. Geen nieuwe vertaling en geen hervertelling:
de zinsbouw, de woordkeus, de kanttekeningen en zelfs de hoofdletters
van de oude tekst blijven staan. Wat verandert is alleen de *schil* —
verouderde spelling (`ghy` → `u`), naamvallen en woorden die een
moderne lezer niet meer kent. Het werk wordt volledig door
taalmodellen gedaan, langs een streng gecontroleerd proces.

> 📄 **Begin hier:** [Achtergrondinformatie (PDF)](achtergrondartikel/Achtergrondinformatie.pdf)
> — een leesstuk over het waarom, de methode en de uitgangspunten.

> 🗂️ **Brontekst:** de invoermap `input.sv/` met de 1657-tekst staat niet
> in deze repo. Je bouwt hem lokaal op uit de XML van DBNL met
> `python3 scripts/sv1657_xml2json/bouw_input_sv.py`; de Griekse en
> Hebreeuwse grondtekst staat in `input.grondtekst/`. Hoe en waarom staat in
> [scripts/sv1657_xml2json/README.md](scripts/sv1657_xml2json/README.md).
> Van wie de digitale tekst komt, staat onder [Bronvermelding](#bronvermelding).
>
> ⚠️ **Let op:** naast de modernisatie staat de 1657-tekst wél in deze repo,
> in de parallelbijbel en in `output/`. Die tekst is hier opgenomen voor
> wetenschappelijk onderzoek. **Publicatie ervan elders kan alleen met
> voorafgaande toestemming van het Nederlands-Vlaams Bijbelgenootschap
> (NBG).** Zie [Voorwaarden voor de 1657-tekst](#voorwaarden-voor-de-1657-tekst).

<p align="center">
  <img src="parallelbijbel/LUK_voorbeeld.png" alt="Voorbeeldpagina van de parallelbijbel Lucas" width="520">
  <br>
  <em>Een pagina uit de parallelbijbel: de oude tekst (1657) links, de
  gemoderniseerde versie rechts — met de kanttekeningen behouden.</em>
</p>

---

## 📖 Lees mee

**De tekst naast elkaar in de browser** — geen download nodig:

- 🔍 [**Vergelijkingsviewer**](https://wmotte.github.io/SVmodernisatie2026/compare_all.html)
  — zet de versies naast elkaar met kleurmarkering van de verschillen.
  De viewer toont voorlopig alleen **Lucas**, met vijf versies naast
  elkaar: Statenvertaling 1657, GBS (met de volledige kanttekeningen),
  de Herziene Statenvertaling, Initiatief SV2027 en de modernisatie.
  Zie hieronder welke rol elke vergelijking speelt.

**Of download een voorbeeld-PDF** (parallelbijbel, oude en nieuwe tekst
naast elkaar). De tabel hieronder toont meteen hoeveel van elk boek af
is.

> 📕 **Het hele Nieuwe Testament in één band:**
> [**NT.pdf**](parallelbijbel-nt/NT.pdf) — alle beschikbare boeken in
> canonvolgorde tot één parallelbijbel, met NT-titelpagina, klikbare
> inhoudsopgave en geneste bladwijzers (boek → hoofdstuk). Gedeeltelijk
> afgewerkte boeken worden opgenomen voor zover de hoofdstukken bestaan;
> boeken zonder output worden overgeslagen. Bouwen:
> `cd parallelbijbel-nt && python build_nt.py`.

---

## ✅ Wat is er klaar?

Per boek: hoeveel hoofdstukken al gemoderniseerd zijn, en een
voorbeeld-PDF om te lezen. **✓** = alle hoofdstukken gemoderniseerd ·
**◐** = in aanbouw.

| Boek | | Hoofdstukken | Voorbeeld |
|------|---|:---:|:---:|
| Mattheüs | Evangelie | ✓ 28/28 | [PDF](parallelbijbel/MAT_voorbeeld.pdf) |
| Markus | Evangelie | ✓ 16/16 | [PDF](parallelbijbel/MRK_voorbeeld.pdf) |
| Lucas | Evangelie | ✓ 24/24 | [PDF](parallelbijbel/LUK_voorbeeld.pdf) |
| Johannes | Evangelie | ✓ 21/21 | [PDF](parallelbijbel/JHN_voorbeeld.pdf) |
| Handelingen | geschiedenis | ✓ 28/28 | [PDF](parallelbijbel/ACT_voorbeeld.pdf) |
| Romeinen | brief | ✓ 16/16 | [PDF](parallelbijbel/ROM_voorbeeld.pdf) |
| 1 Korinthiërs | brief | ✓ 16/16 | [PDF](parallelbijbel/1CO_voorbeeld.pdf) |
| 2 Korinthiërs | brief | ✓ 13/13 | [PDF](parallelbijbel/2CO_voorbeeld.pdf) |
| Galaten | brief | ✓ 6/6 | [PDF](parallelbijbel/GAL_voorbeeld.pdf) |
| Efeziërs | brief | ✓ 6/6 | [PDF](parallelbijbel/EPH_voorbeeld.pdf) |
| Filippenzen | brief | ✓ 4/4 | [PDF](parallelbijbel/PHP_voorbeeld.pdf) |
| Kolossenzen | brief | ✓ 4/4 | [PDF](parallelbijbel/COL_voorbeeld.pdf) |
| 1 Tessalonicenzen | brief | ✓ 5/5 | [PDF](parallelbijbel/1TH_voorbeeld.pdf) |
| 2 Tessalonicenzen | brief | ✓ 3/3 | [PDF](parallelbijbel/2TH_voorbeeld.pdf) |
| 1 Timoteüs | brief | ✓ 6/6 | [PDF](parallelbijbel/1TI_voorbeeld.pdf) |
| 2 Timoteüs | brief | ✓ 4/4 | [PDF](parallelbijbel/2TI_voorbeeld.pdf) |
| Titus | brief | ✓ 3/3 | [PDF](parallelbijbel/TIT_voorbeeld.pdf) |
| Filemon | brief | ✓ 1/1 | [PDF](parallelbijbel/PHM_voorbeeld.pdf) |
| Hebreeën | brief | ✓ 13/13 | [PDF](parallelbijbel/HEB_voorbeeld.pdf) |
| Jakobus | brief | ✓ 5/5 | [PDF](parallelbijbel/JAS_voorbeeld.pdf) |
| 1 Petrus | brief | ✓ 5/5 | [PDF](parallelbijbel/1PE_voorbeeld.pdf) |
| 2 Petrus | brief | ✓ 3/3 | [PDF](parallelbijbel/2PE_voorbeeld.pdf) |
| 1 Johannes | brief | ✓ 5/5 | [PDF](parallelbijbel/1JN_voorbeeld.pdf) |
| 2 Johannes | brief | ✓ 1/1 | [PDF](parallelbijbel/2JN_voorbeeld.pdf) |
| 3 Johannes | brief | ✓ 1/1 | [PDF](parallelbijbel/3JN_voorbeeld.pdf) |
| Judas | brief | ✓ 1/1 | [PDF](parallelbijbel/JUD_voorbeeld.pdf) |
| Openbaring | brief | ✓ 22/22 | [PDF](parallelbijbel/REV_voorbeeld.pdf) |

<details>
<summary><strong>Omvang van het NT-broncorpus</strong> — woordtelling per boek (klik om uit te klappen)</summary>

Woordtelling van het volledige SV1657-corpus in `input.sv/` (lokaal opgebouwd), opgesplitst
naar hoofdtekst (de versproza), kanttekeningen (`<…>`-blokken) en
introductie (de hoofdstuksamenvattingen plus boekepilogen). De laatste twee
kolommen tellen de bijbelverwijzingen (`$…$`): het aantal `$…$`-blokken in
de marge, en een schatting van de losse verwijzingen daarin (één blok kan er
meerdere bundelen, bv. `Ierem. 31.33. Ezech. 11.19. ende 36.26.`).
Verwijzingen tellen niet mee in de woordkolommen. Een woord = een
aaneengesloten reeks letters/cijfers.

| Boek | Hoofdtekst | Kanttekeningen | Introductie | Woorden totaal | Verwijzingen (`$…$`) | Losse refs |
|---|---:|---:|---:|---:|---:|---:|
| Mattheüs (MAT) | 24.391 | 21.172 | 2.618 | 48.181 | 610 | 1.327 |
| Markus (MRK) | 15.189 | 8.673 | 1.742 | 25.604 | 340 | 816 |
| Lukas (LUK) | 25.854 | 16.344 | 2.948 | 45.146 | 545 | 1.331 |
| Johannes (JHN) | 19.611 | 21.959 | 2.910 | 44.480 | 500 | 1.189 |
| Handelingen (ACT) | 24.415 | 33.357 | 4.220 | 61.992 | 448 | 931 |
| Romeinen (ROM) | 9.685 | 34.379 | 2.643 | 46.707 | 279 | 545 |
| 1 Korinthe (1CO) | 9.666 | 32.286 | 2.987 | 44.939 | 232 | 492 |
| 2 Korinthe (2CO) | 6.248 | 13.929 | 1.978 | 22.155 | 139 | 274 |
| Galaten (GAL) | 3.185 | 14.237 | 1.080 | 18.502 | 101 | 203 |
| Efeze (EPH) | 3.012 | 11.360 | 1.068 | 15.440 | 126 | 339 |
| Filippenzen (PHP) | 2.205 | 8.842 | 678 | 11.725 | 66 | 150 |
| Kolossenzen (COL) | 2.035 | 9.452 | 671 | 12.158 | 94 | 198 |
| 1 Thessalonicenzen (1TH) | 1.876 | 4.730 | 687 | 7.293 | 59 | 139 |
| 2 Thessalonicenzen (2TH) | 1.044 | 3.908 | 413 | 5.365 | 40 | 77 |
| 1 Timotheüs (1TI) | 2.288 | 7.987 | 765 | 11.040 | 93 | 197 |
| 2 Timotheüs (2TI) | 1.674 | 6.662 | 642 | 8.978 | 50 | 125 |
| Titus (TIT) | 939 | 2.703 | 460 | 4.102 | 40 | 104 |
| Filemon (PHM) | 450 | 1.167 | 21 | 1.638 | 13 | 28 |
| Hebreeën (HEB) | 7.119 | 26.353 | 2.114 | 35.586 | 216 | 419 |
| Jakobus (JAS) | 2.409 | 9.973 | 870 | 13.252 | 68 | 150 |
| 1 Petrus (1PE) | 2.426 | 8.280 | 768 | 11.474 | 115 | 261 |
| 2 Petrus (2PE) | 1.570 | 5.293 | 562 | 7.425 | 50 | 83 |
| 1 Johannes (1JN) | 2.640 | 7.971 | 860 | 11.471 | 80 | 188 |
| 2 Johannes (2JN) | 324 | 723 | 0 | 1.047 | 5 | 16 |
| 3 Johannes (3JN) | 299 | 816 | 0 | 1.115 | 3 | 2 |
| Judas (JUD) | 611 | 2.401 | 6 | 3.018 | 22 | 47 |
| Openbaring (REV) | 11.951 | 49.625 | 3.326 | 64.902 | 306 | 453 |
| **Totaal NT** | **183.116** | **364.582** | **37.037** | **584.735** | **4.640** | **10.084** |

Reproduceerbaar via `python3 scripts/count_words.py`. Voortgang per boek
(hoofdstukken/verzen/percentage) staat live in
[`docs/nt_boeken_hoofdstukken.md`](docs/nt_boeken_hoofdstukken.md).

</details>

---

## Wat "moderniseren" hier betekent

Het uitgangspunt is **renovatie, geen hervertelling**: de archaïsche
schil gaat eraf, alle inhoudelijke kenmerken van de Statenvertaling
blijven intact. In gewone taal:

- **De zinnen blijven de zinnen van de Statenvertaling.** Geen vrije
  parafrase, geen omschrijving — alleen verouderde vorm wordt
  vervangen.
- **Hetzelfde woord blijft hetzelfde woord.** Waar de oude tekst
  consequent één woord gebruikt, doet de modernisatie dat ook —
  ook over verzen en hoofdstukken heen.
- **De kanttekeningen blijven.** Alle uitleg, alternatieven en
  kruisverwijzingen in de marge worden bewaard én meegemoderniseerd.
- **De `[vierkante haken]` blijven.** Daarin staan woorden die de
  vertalers van 1657 zelf toevoegden voor leesbaar Nederlands; ze
  blijven op exact dezelfde plek staan.
- **De hoofdletters blijven.** Het hoofdletterpatroon van 1657 draagt
  betekenis en blijft één-op-één staan — er komt er nooit een bij,
  er gaat er nooit een af.
- **Geen uitleg in de lopende tekst.** Interpretatie hoort thuis in de
  kanttekeningen, niet in het vers zelf.

> Wil je precies weten *wat* modernisatie hier wel en niet is, volgens
> welke methode het gebeurt en welke aannames eronder liggen? Dat staat
> in **[`MODERNISATIE.md`](MODERNISATIE.md)** — dat document is leidend
> bij elke twijfel over reikwijdte of vertaalkeuze.

---

## Veelgestelde vragen over de vertaalkeuzes

Een paar keuzes ogen op het eerste gezicht onmodern, maar zijn bewust
en consistent doorgevoerd. De volledige onderbouwing staat in
[`MODERNISATIE.md`](MODERNISATIE.md); hieronder de korte versie.

<details>
<summary><strong>Waarom "Koninkrijk Gods" en "Zoon des mensen", en niet "van God" / "van de mens"?</strong></summary>

Dit zijn gefossiliseerde formules: vaste uitdrukkingen die in de
Nederlandse traditie geen archaïsmen meer zijn (vergelijk
`Staten-Generaal` of `Hof van Justitie`). De oude naamvalsvorm draagt
hier betekenis en blijft daarom staan. Losse bezitsvormen zoals
`de hand des Heeren` worden wél gewoon `de hand van de Heer`.
*(`MODERNISATIE.md §2.3c`)*
</details>

<details>
<summary><strong>Waarom staan "Engel", "Apostelen" en "Christelijke Kerk" met een hoofdletter?</strong></summary>

Het hoofdletterpatroon van de Statenvertaling is betekenisdragend en
wordt één-op-één bewaard — niet alleen bij eerbiedshoofdletters
(`Heere`, `Geest`). Alleen typografische beginhoofdletters van de
drukker uit 1657 (`NAdemael`, `IN de dagen`) volgen de moderne
zinsstijl. *(`MODERNISATIE.md §5.4`)*
</details>

<details>
<summary><strong>Waarom staan er nog [vierkante haken] in de tekst?</strong></summary>

Die zijn niet decoratief. De vertalers markeerden er hun eigen
*toevoegingen* mee — woorden die niet in het Griekse origineel staan
maar nodig zijn voor leesbaar Nederlands. Aantal en plaats blijven
identiek aan 1657. *(`MODERNISATIE.md §5.5`)*
</details>

<details>
<summary><strong>Waarom geen "genoemd worden" of "werd geheten"?</strong></summary>

Passieve constructies die in modern Nederlands nog gewoon werken,
blijven staan. `heten` blijft `heten`, niet omgezet naar nadrukkelijk
passief. Renovatie ≠ hervertaling. *(`MODERNISATIE.md §3.1a`)*
</details>

<details>
<summary><strong>Waarom zijn de kanttekeningen niet "samengevat"?</strong></summary>

Elke kanttekening blijft één-op-één bewaard; de modernisatie heeft
altijd minstens evenveel kanttekeningen als het origineel. Alleen
verouderde afkortingen worden uitgeschreven: `<D. ...>` → `<Dat is,
...>`, `<Gr. ...>` → `<Grieks: ...>`. *(`KANTTEKENINGEN.md`)*
</details>

<details>
<summary><strong>Waarom verschilt dit van de HSV, GBS of SV2027?</strong></summary>

De Herziene Statenvertaling (HSV), de GBS-uitgave en Initiatief SV2027
zijn **zelfstandige uitgaven met elk een eigen doel en doelgroep**.
Daardoor gaan ze ook anders om met bijvoorbeeld hoofdletters
(eerbiedskapitaal), het aantal en de vorm van de kanttekeningen, de
intro-stijl en de mate van parafrase. Geen van drieën is een **norm**
voor dit project; verschillen met de modernisatie zijn dus hun
redactionele keuze, niet per definitie een fout aan één van beide
kanten.

Ze spelen hier ook niet dezelfde rol:

- **HSV** is de enige vertaling die meedraait in de semantische
  screening. Bij twijfel dient zij — naast SV1657 en het Grieks — als
  spiegel om archaïsmen en taalfouten op te sporen, nooit om de
  modernisatie naar HSV-keuzes toe te trekken. De HSV neemt zelf vaker
  vrijheid (parafrase, exegese in de hoofdtekst); een stilistische
  afwijking is daarom standaard een HSV-keuze en op zichzelf geen reden
  om de modernisatie aan te passen.
- **GBS** en **Initiatief SV2027** zijn alleen voor **Lucas**
  toegevoegd, puur ter vergelijking in de viewer — ze worden níet voor
  de screening gebruikt. De GBS-uitgave is daarbij de enige met de
  **volledige kanttekeningen**.

*(`MODERNISATIE.md §2.7` en de kalibratie-paragraaf)*
</details>

---

## Voor ontwikkelaars

Het hele machinerie eronder — installatie, de modernisatie-pipeline,
de kwaliteitscontroles, de skills en de git-workflow — staat apart, om
deze pagina leesbaar te houden:

> 🛠️ **[`TECHNIEK.md`](TECHNIEK.md)** — installatie, architectuur,
> validatie en kwaliteit, git-workflow en alles wat een agent-CLI of
> bijdrager nodig heeft.

Verdere detaildocumentatie:

| Document | Onderwerp |
|---|---|
| [`MODERNISATIE.md`](MODERNISATIE.md) | Wat modernisatie is, wat niet, methode, aannames (leidend) |
| [`AGENTS.md`](AGENTS.md) | Orchestratie-instructies en conventies |
| [`ARCHAISMEN.md`](ARCHAISMEN.md) | Woordsubstituties + eigennamen (NBV21) |
| [`KANTTEKENINGEN.md`](KANTTEKENINGEN.md) | Conventies voor de `<…>`-kanttekeningen |
| [`BIJBELVERWIJZINGEN.md`](BIJBELVERWIJZINGEN.md) | Formaat van `$…$`-verwijzingen |
| [`GIT_WORKFLOW.md`](GIT_WORKFLOW.md) | Branches, commits, PR's, merges |

---

## Bronvermelding

De 1657-tekst waarmee dit project werkt, komt uit de digitale editie
van de Statenvertaling 1657. Vrijwilligers van de Stichting
Vrijwilligersnetwerk Nederlandse Taal (SVNT) maakten die editie, onder
redactie van Nicoline van der Sijs en Hans Beelen.

- **Druk:** *Biblia, dat is: De gantsche H. Schrifture, vervattende
  alle de canonijcke Boecken des Ouden en des Nieuwen Testaments.*
  Amsterdam: Weduwe Paulus Aertsz. van Ravesteyn, 1657. Dit is de
  tweede druk; de eerste verscheen in 1637.
- **Digitale editie:** N. van der Sijs en H. Beelen (red.), *Digitale
  uitgave van de Statenvertaling, Amsterdam 1657*. Den Haag: DANS/DBNL,
  2012. Gearchiveerd bij DANS:
  [doi:10.17026/DANS-Z7T-6PF7](https://doi.org/10.17026/DANS-Z7T-6PF7).
- **Gebruikte XML:** DBNL,
  [`_sta001stat02_01`](https://www.dbnl.org/tekst/_sta001stat02_01/),
  in de versie van 21 januari 2025
  ([Wayback Machine](https://web.archive.org/web/20250121162704/https://www.dbnl.org/tekst/_sta001stat02_01/)).
  Geraadpleegd via DBNL (KB, nationale bibliotheek).
- **Gebruikt exemplaar:** de facsimile-editie van De Banier (Utrecht,
  1972), eigen exemplaar van de SVNT. De platen zijn aangevuld uit een
  exemplaar van de Koninklijke Bibliotheek (KW ZZ 1983/00006).
- **Voorganger:** de vrijwilligers legden de digitale editie van de
  Statenvertaling 1637 (Bijbeldigitaliseringsproject, INL, 2008) naast
  het facsimile van 1657 en brachten de tekst daarmee in
  overeenstemming. Voor die 1637-editie diende het exemplaar van het
  Nederlands Bijbelgenootschap (nu Nederlands-Vlaams Bijbelgenootschap)
  als legger; de scans staan op
  [bijbelsdigitaal.nl](https://www.bijbelsdigitaal.nl/).

Dit project neemt alleen de bijbeltekst met kanttekeningen en
verwijzingen over. De inleidingen, de verantwoording en de lijst met
medewerkers van de digitale editie staan er niet in. Waar de tekst in
`input.sv/` afwijkt van de DBNL-XML, is dat vastgelegd in
[scripts/sv1657_xml2json](scripts/sv1657_xml2json/README.md): de
correcties in `corrections.json`, de opmaakreparaties van het script
en een verschilrapport tussen conversie en repo. De fouten die we in de
XML zelf vonden, staan in
[`fouten_dbnl_xml_sv1657.txt`](scripts/sv1657_xml2json/fouten_dbnl_xml_sv1657.txt).

### Voorwaarden voor de 1657-tekst

De 1657-tekst in deze repository is de transcriptie van de SVNT die
hierboven staat beschreven. Ze komt voor naast de modernisatie: in de
linkerkolom van de parallelbijbel (`parallelbijbel/`,
`parallelbijbel-nt/NT.pdf`), in het veld `original` van de bestanden in
`output/` en in de vergelijkingsviewer en -bestanden in `docs/`.

- De tekst staat hier **voor wetenschappelijk onderzoek**. De redactie
  van de digitale editie heeft laten weten dat de transcriptie daarvoor
  beschikbaar is.
- Volgens een afspraak tussen de SVNT en het **Nederlands-Vlaams
  Bijbelgenootschap (NBG)** is het NBG de enige partij die deze tekst voor
  een algemeen publiek uitgeeft.
- **Wil je de 1657-tekst uit deze repository elders publiceren, dan heb je
  daarvoor vooraf toestemming van het NBG nodig.** Dat geldt voor de tekst
  in elke vorm: als pdf, als data, als website of overgenomen in een
  andere uitgave. Het geldt ook voor een `input.sv/` die je zelf opbouwt.
- De licenties van dit project (MIT en CC BY-SA 4.0) gelden niet voor de
  1657-tekst, ook niet waar die in hetzelfde bestand staat als de
  modernisatie.

---

## Licentie

Dit project kent een **dubbele licentie** — code en tekst vallen onder
verschillende voorwaarden.

| Onderdeel | Wat | Licentie |
| --- | --- | --- |
| **Code** | Scripts, skills, viewer-code, build- en validatietooling | [MIT](LICENSE) |
| **Content** | De gemoderniseerde tekst en redactionele toevoegingen (`output/`, `parallelbijbel/`, viewer-data), zonder de 1657-tekst die daar naast de modernisatie staat | [CC BY-SA 4.0](LICENSE-CONTENT) |
| **Brontekst** | De digitale tekst van de Statenvertaling 1657 (transcriptie van de SVNT): lokaal op te bouwen als `input.sv/`, en in de repo opgenomen naast de modernisatie | Valt niet onder de licenties van dit project; publicatie elders alleen met toestemming van het NBG (zie [Voorwaarden](#voorwaarden-voor-de-1657-tekst)) |

De gemoderniseerde tekst mag worden gedeeld en bewerkt (ook
commercieel), mits met **naamsvermelding** en onder **dezelfde
licentie**. De CC-licentie geldt alleen voor de modernisatie en de
redactionele toevoegingen, niet voor de 1657-tekst.

De invoer in `input.sv/` is een gecorrigeerde omzetting van de
XML-uitgave van de Statenvertaling 1657 bij de
[DBNL](https://www.dbnl.org/tekst/_sta001stat02_01/). Die map staat
niet in git; je bouwt hem lokaal op. Toen dit project
begon, stond die uitgave daar als ‘Auteursrechtvrij’. Inmiddels
vermeldt DBNL haar als ‘Auteursrechtelijk beschermd’, met in de titel
het jaar 1972 van de facsimile-uitgave waarop de digitale tekst
gebaseerd is; de digitale editie zelf verscheen in 2012 (zie
[Bronvermelding](#bronvermelding)). Voor hergebruik van de 1657-tekst
gelden de [voorwaarden](#voorwaarden-voor-de-1657-tekst) hierboven:
wetenschappelijk onderzoek, en publicatie elders alleen met toestemming
van het NBG. Met de scripts in
[scripts/sv1657_xml2json](scripts/sv1657_xml2json/README.md) download
je de XML zelf bij DBNL en zet je hem om naar hetzelfde formaat. Als
invoer staat in de repo alleen de Griekse en Hebreeuwse grondtekst
(`input.grondtekst/`).

Copyright © 2026 Wim Otte.
