#!/usr/bin/env python3
"""Bouw input.sv/ lokaal op uit de DBNL-XML en input.grondtekst/.

input.sv/ staat niet in git: de 1657-tekst komt uit de XML van DBNL, die DBNL
inmiddels als auteursrechtelijk beschermd vermeldt. Dit script:

  1. downloadt de XML (standaard de versie van 21 januari 2025, de basis van
     het project) naar xml/, tenzij die er al staat;
  2. zet hem om met corrections.json en source_text_extra.json;
  3. neemt de Griekse en Hebreeuwse source_text over uit input.grondtekst/;
  4. schrijft het resultaat naar input.sv/ in de hoofdmap van de repo.

Gebruik, vanuit de hoofdmap van de repo of vanuit deze map:
    python3 scripts/sv1657_xml2json/bouw_input_sv.py [--versie 2025|actueel] [--xml PAD]
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))

import download_xml  # noqa: E402
import sv_xml2json  # noqa: E402


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--versie", choices=download_xml.VERSIES, default="2025",
                    help="welke XML downloaden als --xml ontbreekt (standaard 2025)")
    ap.add_argument("--xml", type=Path, help="bestaande XML gebruiken in plaats van downloaden")
    ap.add_argument("--doel", type=Path, default=ROOT / "input.sv")
    a = ap.parse_args(argv)

    xml = a.xml
    if xml is None:
        xml = HERE / "xml" / download_xml.VERSIES[a.versie][1]
        if not xml.exists():
            rc = download_xml.main(["--versie", a.versie, "--doelmap", str(xml.parent)])
            if rc:
                return rc
    return sv_xml2json.main([str(xml), str(a.doel),
                             "--source-dir", str(ROOT / "input.grondtekst"),
                             "--corrections", str(HERE / "corrections.json"),
                             "--source-extra", str(HERE / "source_text_extra.json")])


if __name__ == "__main__":
    sys.exit(main())
