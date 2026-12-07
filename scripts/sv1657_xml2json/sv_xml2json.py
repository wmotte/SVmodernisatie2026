#!/usr/bin/env python3
"""Zet de DBNL-XML van de Statenvertaling 1657 om naar de JSON van SVmodernisatie2026.

Invoer: _sta001stat02_01.xml (DBNL, https://www.dbnl.org/nieuws/xml.php?id=_sta001stat02)
Uitvoer: OUT/<BOEK>/<BOEK>.<hoofdstuk>.json, in hetzelfde formaat als input.sv/:

    {"book": "GENE", "chapter": 1, "introduction": "...",
     "verses": [{"verse_number": 1, "text": "...", "source_text": "..."}],
     "epilogue": "..."}            # alleen bij het laatste hoofdstuk van een boek

Opmaakregels in "text":
  <note n="1">...</note>  (kanttekening, n is een cijfer of teken)  ->  <...>
  <note n="a">...</note>  (kruisverwijzing, n is een letter)         ->  $...$
  <hi> en andere opmaak verdwijnen; witruimte wordt één spatie.

De bijbeltekst bevat geen brontekst (Grieks/Hebreeuws). Met --source-dir wordt
"source_text" per vers overgenomen uit een bestaande input.sv-map; zonder die
optie blijft het veld leeg. Met --source-extra vul je verzen aan die in die map
geen brontekst hebben (zie source_text_extra.json).

Gebruik:
    python3 sv_xml2json.py _sta001stat02_01.xml OUT [--source-dir input.sv]
        [--corrections corrections.json] [--source-extra source_text_extra.json]
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

# DBNL-boekcode (interp-waarde) -> (map/bestandscode, "book"-veld in de JSON)
BOOKS = {
    "gene": ("GEN", "GENE"), "exod": ("EXO", "EXOD"), "levi": ("LEV", "LEVI"),
    "nume": ("NUM", "NUME"), "deut": ("DEU", "DEUT"), "jozu": ("JOS", "JOZU"),
    "rich": ("JDG", "RICH"), "ruth": ("RUT", "RUTH"), "1sam": ("1SA", "1SAM"),
    "2sam": ("2SA", "2SAM"), "1kon": ("1KI", "1KON"), "2kon": ("2KI", "2KON"),
    "1kro": ("1CH", "1KRO"), "2kro": ("2CH", "2KRO"), "ezra": ("EZR", "EZRA"),
    "nehe": ("NEH", "NEHE"), "esth": ("EST", "ESTH"), "job_": ("JOB", "JOB"),
    "psal": ("PSA", "PSAL"), "spre": ("PRO", "SPRE"), "pred": ("ECC", "PRED"),
    "hoog": ("SNG", "HOOG"), "jesa": ("ISA", "JESA"), "jere": ("JER", "JERE"),
    "klaa": ("LAM", "KLAA"), "ezec": ("EZK", "EZEC"), "dani": ("DAN", "DANI"),
    "hose": ("HOS", "HOSE"), "joel": ("JOL", "JOEL"), "amos": ("AMO", "AMOS"),
    "obad": ("OBA", "OBAD"), "jona": ("JON", "JONA"), "mich": ("MIC", "MICH"),
    "nahu": ("NAM", "NAHU"), "haba": ("HAB", "HABA"), "sefa": ("ZEP", "SEFA"),
    "hagg": ("HAG", "HAGG"), "zach": ("ZEC", "ZACH"), "male": ("MAL", "MALE"),
    "matt": ("MAT", "MATT"), "marc": ("MRK", "MRK"), "luca": ("LUK", "LUK"),
    "joha": ("JHN", "JOHA"), "hand": ("ACT", "HAND"), "rome": ("ROM", "ROME"),
    "1kor": ("1CO", "1KOR"), "2kor": ("2CO", "2KOR"), "gala": ("GAL", "GALA"),
    "efes": ("EPH", "EFES"), "fili": ("PHP", "FILI"), "kolo": ("COL", "KOLO"),
    "1tes": ("1TH", "1TES"), "2tes": ("2TH", "2TES"), "1tim": ("1TI", "1TIM"),
    "2tim": ("2TI", "2TIM"), "titu": ("TIT", "TITU"), "file": ("PHM", "FILE"),
    "hebr": ("HEB", "HEBR"), "jaco": ("JAS", "JACO"), "1pet": ("1PE", "1PET"),
    "2pet": ("2PE", "2PET"), "1joh": ("1JN", "1JOH"), "2joh": ("2JN", "2JOH"),
    "3joh": ("3JN", "3JOH"), "juda": ("JUD", "JUDA"), "open": ("REV", "OPEN"),
}
# De apocriefe boeken (3ezr, tobi, wijs, 1mak, ...) vallen buiten de canon en worden overgeslagen.

CHAPTER_RE = re.compile(r"^bib([0-9a-z_]{4})(\d{3})$")
VERSE_RE = re.compile(r"^bib([0-9a-z_]{4})(\d{3,4}):(\d+)$")  # Ezech. 10-11: "bibezec0010:01"
WARNINGS: list[str] = []
WS_RE = re.compile(r"\s+")
# Letterkoppen in Psalm 119 (ALEPH., BETH., ...), ook als ze aan de inleiding vastzitten.
HEBREW_LETTER_RE = re.compile(r" (?:ALEPH|BETH|GIMEL|DALETH|HE|VAU|ZAIN|CHETH|TETH|JOD|CAPH|LAMED|MEM|NUN|SAMECH|AJIN|PE|TSADE|KOPH|RESCH|SCHIN|THAU)\.$")


MARKER = r"\[(?:kolom[^\]]*|fol[. ][^\]]*|afbeelding)\]"  # paginering/kolommen als tekst in oudere DBNL-XML


def norm(s: str) -> str:
    """Eén spatie, recht apostrof -> ’, geen spatie vóór leestekens, geen [kolom]/[fol.]-markeringen.

    Een woord dat over een kolomgrens is afgebroken ("inne-[kolom]men") wordt weer heel ("innemen").
    """
    s = re.sub(r"(\w)-\s*" + MARKER + r"\s*(\w)", r"\1\2", s)
    s = re.sub(r"\s*" + MARKER + r"\s*", " ", s)
    s = WS_RE.sub(" ", s).replace("'", "’")
    s = re.sub(r" +([.,;:!?])", r"\1", s)
    return s.strip()


def is_crossref(note: ET.Element) -> bool:
    """Kruisverwijzingen hebben een letter als n (a, b, ..., aa); kanttekeningen een cijfer of teken."""
    return bool(re.fullmatch(r"[a-z]+", (note.get("n") or "").strip()))


def render(el: ET.Element, notes: str = "mark") -> str:
    """Tekst van el in documentvolgorde. notes='mark' zet <...>/$...$ om noten; 'plain' laat de haken weg."""
    out: list[str] = []

    def walk(e: ET.Element) -> None:
        if e.tag == "note":
            inner = norm(render(e, notes="plain"))
            if notes == "mark":
                out.append(f"${inner}$" if is_crossref(e) else f"<{inner}>")
            else:
                out.append(inner)
        elif e.tag in ("interpGrp", "head", "pb"):
            pass  # versnummer, codes en paginagrenzen horen niet in de tekst
        elif e.tag == "lb":
            out.append(" ")
        else:
            if e.text:
                out.append(e.text)
            for child in e:
                walk(child)
                if child.tail:
                    out.append(child.tail)
            return
        # tail wordt door de ouder toegevoegd

    if el.text and el.tag != "note":
        out.append(el.text)
    if el.tag == "note":
        if el.text:
            out.append(el.text)
    for child in el:
        walk(child)
        if child.tail:
            out.append(child.tail)
    return "".join(out)


def interp(div: ET.Element) -> str | None:
    i = div.find("./interpGrp/interp[@type='primair']")
    return i.get("value") if i is not None else None


def parse(xml_path: Path) -> dict[tuple[str, int], dict]:
    root = ET.parse(xml_path).getroot()
    body = root.find("./text/body")
    chapters: dict[tuple[str, int], dict] = {}
    last_of_book: dict[str, tuple[str, int]] = {}

    for cap in body.iter("div"):
        if cap.get("type") != "svvcap":
            continue
        m = CHAPTER_RE.match(interp(cap) or "")
        if not m or m.group(1) not in BOOKS:
            continue
        code, chap = m.group(1), int(m.group(2))
        vchaps = [int(VERSE_RE.match(interp(v) or "").group(2)) for v in cap.iter("div")
                  if v.get("type") == "svvbijbelvers" and VERSE_RE.match(interp(v) or "")]
        if vchaps:
            common = max(set(vchaps), key=vchaps.count)
            if common != chap:
                WARNINGS.append(f"{code}: hoofdstukcode bib{code}{chap:03d} hoort bij verzen van hoofdstuk {common}; {common} aangehouden")
                chap = common
        key = (code, chap)
        intro_div = cap.find("./div[@type='svvcapinl']")
        intro = norm(render(intro_div)) if intro_div is not None else ""
        intro = HEBREW_LETTER_RE.sub("", intro).strip()
        if key in chapters:  # Psalm 101 staat in twee svvcap-blokken: samenvoegen
            WARNINGS.append(f"{code} {chap}: hoofdstuk in twee blokken; samengevoegd")
            ch = chapters[key]
            ch["introduction"] = ch["introduction"] or intro
        else:
            ch = {"introduction": intro, "verses": [], "slot": []}
        for vdiv in cap.iter("div"):
            if vdiv.get("type") != "svvbijbelvers":
                continue
            vm = VERSE_RE.match(interp(vdiv) or "")
            if not vm:
                continue
            vnum = int(vm.group(3))
            parts: list[str] = []
            for p in vdiv.findall("./p"):
                slot = p.find("./seg[@type='svvslotzin']")
                if slot is not None:
                    ch["slot"].append(norm(render(slot, notes="plain")))
                    p = _without(p, slot)
                t = norm(render(p))
                if HEBREW_LETTER_RE.fullmatch(" " + t):
                    continue  # Psalm 119: letterkop (BETH., GIMEL., ...) hoort bij geen vers
                nxt = re.match(r"^(\d+) (.*)$", t)
                if nxt and int(nxt.group(1)) == vnum + 1 and parts:
                    # Jesaja 15:4 staat als losse alinea "4 ..." in vers 3
                    WARNINGS.append(f"{code} {chap}:{vnum + 1}: vers stond in vers {vnum}; afgesplitst")
                    ch["verses"].append({"verse_number": vnum, "text": norm(" ".join(parts))})
                    vnum, parts = vnum + 1, [nxt.group(2)]
                    continue
                parts.append(t)
            ch["verses"].append({"verse_number": vnum, "text": norm(" ".join(parts))})
        chapters[key] = ch
        last_of_book[code] = max(last_of_book.get(code, key), key, key=lambda k: k[1])

    # Boekeinde ("Eynde des ...") staat na het laatste hoofdstuk.
    _attach_book_endings(body, chapters, last_of_book)
    return chapters


def _without(p: ET.Element, drop: ET.Element) -> ET.Element:
    clone = ET.Element(p.tag, p.attrib)
    clone.text = p.text
    for c in p:
        if c is drop:
            continue
        clone.append(c)
    return clone


def _attach_book_endings(body, chapters, last_of_book) -> None:
    current = None
    for el in body.iter():
        if el.tag == "interp" and el.get("type") == "primair":
            m = CHAPTER_RE.match(el.get("value", ""))
            if m and m.group(1) in BOOKS:
                current = m.group(1)
            elif m:
                current = None
        if el.tag == "div" and el.get("type") == "svvboekeinde" and current in last_of_book:
            ch = chapters[last_of_book[current]]
            ch.setdefault("einde", []).append(norm(render(el, notes="plain")))


def build_json(code: str, chap: int, ch: dict, source: dict | None) -> dict:
    folder, book = BOOKS[code]
    verses = []
    src_by_v = {}
    if source:
        src_by_v = {v["verse_number"]: v.get("source_text", "") for v in source.get("verses", [])}
    for v in ch["verses"]:
        verses.append({"verse_number": v["verse_number"], "text": v["text"],
                       "source_text": src_by_v.get(v["verse_number"], "")})
    out = {"book": book, "chapter": chap, "introduction": ch["introduction"], "verses": verses}
    epi = " ".join(ch.get("slot", []) + ch.get("einde", []))
    if epi:
        out["epilogue"] = norm(epi)
    return out


def apply_corrections(data: dict, corr: list[dict], folder: str) -> int:
    """Pas handmatige correcties toe: [{"book": "MAT", "chapter": 1, "verse": 1 | "introduction" | "epilogue",
    "old": "...", "new": "...", "reason": "..."}]."""
    n = 0
    for c in corr:
        if c["book"] != folder or int(c["chapter"]) != data["chapter"]:
            continue
        field = c.get("verse")
        if field in ("introduction", "epilogue"):
            if c["old"] in data.get(field, ""):
                data[field] = data[field].replace(c["old"], c["new"], 1)
                n += 1
            continue
        for v in data["verses"]:
            if v["verse_number"] == int(field) and c["old"] in v["text"]:
                v["text"] = v["text"].replace(c["old"], c["new"], 1)
                n += 1
    return n


def apply_source_extra(data: dict, extra: list[dict], folder: str) -> int:
    """Vul een lege source_text aan: [{"book": "ISA", "chapter": 15, "verse": 4, "source_text": "...", "bron": "..."}]."""
    n = 0
    for e in extra:
        if e["book"] != folder or int(e["chapter"]) != data["chapter"]:
            continue
        for v in data["verses"]:
            if v["verse_number"] == int(e["verse"]) and not v["source_text"]:
                v["source_text"] = e["source_text"]
                n += 1
    return n


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xml", type=Path)
    ap.add_argument("out", type=Path)
    ap.add_argument("--source-dir", type=Path, help="bestaande input.sv-map voor source_text")
    ap.add_argument("--corrections", type=Path, help="JSON-lijst met correcties (zie apply_corrections)")
    ap.add_argument("--source-extra", type=Path, help="JSON-lijst met aanvullende source_text (zie apply_source_extra)")
    args = ap.parse_args(argv)

    chapters = parse(args.xml)
    corr = json.loads(args.corrections.read_text(encoding="utf-8")) if args.corrections else []
    extra = json.loads(args.source_extra.read_text(encoding="utf-8")) if args.source_extra else []
    n_files = n_corr = n_extra = 0
    for (code, chap), ch in sorted(chapters.items(), key=lambda kv: (list(BOOKS).index(kv[0][0]), kv[0][1])):
        folder = BOOKS[code][0]
        source = None
        if args.source_dir:
            sp = args.source_dir / folder / f"{folder}.{chap}.json"
            if sp.exists():
                source = json.loads(sp.read_text(encoding="utf-8"))
        data = build_json(code, chap, ch, source)
        n_corr += apply_corrections(data, corr, folder)
        n_extra += apply_source_extra(data, extra, folder)
        dest = args.out / folder / f"{folder}.{chap}.json"
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
        n_files += 1
    for w in WARNINGS:
        print("LET OP:", w, file=sys.stderr)
    print(f"{n_files} hoofdstukken geschreven naar {args.out}" + (f"; {n_corr} correcties toegepast" if corr else "")
          + (f"; {n_extra} bronteksten aangevuld" if extra else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
