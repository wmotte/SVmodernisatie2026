#!/usr/bin/env python3
"""Download de DBNL-XML van de Statenvertaling 1657 (_sta001stat02_01.xml).

Twee versies:
  actueel  de huidige XML van dbnl.org (standaard)
  2025     de XML zoals DBNL die op 21 januari 2025 aanbood, uit de Wayback Machine;
           op deze versie is input.sv gebaseerd

Het script controleert of het bestand TEI-XML is, toont de SHA-256 en vergelijkt die
met de bekende waarden hieronder. Een afwijkende hash bij ‘actueel’ betekent meestal
dat DBNL de XML opnieuw heeft bijgewerkt; draai dan compare.py om te zien wat er veranderd is.

Gebruik:
    python3 download_xml.py [--versie actueel|2025] [--doelmap .]
"""
from __future__ import annotations

import argparse
import hashlib
import sys
import urllib.request
from pathlib import Path

DBNL = "https://www.dbnl.org/nieuws/xml.php?id=_sta001stat02"
VERSIES = {
    "actueel": (DBNL, "_sta001stat02_01.xml"),
    "2025": ("https://web.archive.org/web/20250121163519id_/" + DBNL, "_sta001stat02_01_20250121.xml"),
}
BEKEND = {
    "5589d50f9e7afe359dec90cc58d8af06a12db2913e01095e2a455068ca7aad7f": "Wayback 21-01-2025 (basis van input.sv)",
    "fc0e88b23f37c9bdff8e1623cab8097930eaa76002181a25521f3455ff837e9e": "dbnl.org, gedownload 07-12-2026",
}


def download(url: str, dest: Path) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (sv1657_xml2json)"})
    h = hashlib.sha256()
    tmp = dest.with_suffix(dest.suffix + ".part")
    with urllib.request.urlopen(req, timeout=300) as r, tmp.open("wb") as f:
        while chunk := r.read(1 << 20):
            h.update(chunk)
            f.write(chunk)
    head = tmp.read_bytes()[:2000]
    if not head.lstrip(b"\xef\xbb\xbf \r\n\t").startswith(b"<?xml") or b"<TEI" not in head:
        tmp.unlink()
        raise SystemExit(f"FOUT: {url} gaf geen TEI-XML terug")
    tmp.replace(dest)
    return h.hexdigest()


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--versie", choices=VERSIES, default="actueel")
    ap.add_argument("--doelmap", type=Path, default=Path("."))
    a = ap.parse_args(argv)
    url, name = VERSIES[a.versie]
    a.doelmap.mkdir(parents=True, exist_ok=True)
    dest = a.doelmap / name
    print(f"downloaden: {url}")
    sha = download(url, dest)
    size = dest.stat().st_size / 1e6
    print(f"opgeslagen: {dest} ({size:.1f} MB)\nSHA-256: {sha}")
    print("herkend:", BEKEND.get(sha, "onbekende versie (DBNL heeft de XML mogelijk bijgewerkt)"))
    if a.versie == "2025" and sha not in BEKEND:
        print("LET OP: de Wayback-kopie wijkt af van de verwachte versie", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
