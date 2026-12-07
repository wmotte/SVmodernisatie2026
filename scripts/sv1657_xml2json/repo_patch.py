#!/usr/bin/env python3
"""Maak git-patches die de verschillen tussen een conversie en de repo in input.sv/ overnemen.

De patches zijn cumulatief en worden in deze volgorde toegepast:

    01_inhoud.patch   ontbrekende of afwijkende tekst: alinea's, verzen (met source_text),
                      epilogen
    02_noten.patch    kanttekeningen en kruisverwijzingen zonder <…>/$…$
    03_opmaak.patch   afbreekstreepjes, spaties en apostroffen

Velden die alleen in de repo bestaan blijven ongemoeid. Elk repo-bestand houdt zijn
eigen inspringing (2 of 4 spaties) en wel of geen slotregel.

Gebruik (vanuit de map met de scripts):
    python3 repo_patch.py CONVERSIE REPO/input.sv UITMAP
    cd REPO && git apply --check UITMAP/01_inhoud.patch && git apply UITMAP/01_inhoud.patch
"""
from __future__ import annotations

import argparse
import copy
import difflib
import json
import sys
from pathlib import Path

from compare import fields, layout_key, note_key

STAGES = [("01_inhoud", "inhoud"), ("02_noten", "noten"), ("03_opmaak", "opmaak")]


def classify(vn: str, vr: str | None) -> str:
    if vr is None:
        return "inhoud"
    if layout_key(vn) == layout_key(vr):
        return "opmaak"
    if note_key(vn) == note_key(vr):
        return "noten"
    return "inhoud"


def style(raw: str) -> tuple[int, bool]:
    second = raw.split("\n", 2)[1]
    return len(second) - len(second.lstrip(" ")), raw.endswith("\n")


def dump(d: dict, indent: int, newline: bool) -> str:
    return json.dumps(d, ensure_ascii=False, indent=indent) + ("\n" if newline else "")


def set_field(d: dict, conv: dict, key: str) -> None:
    if key in ("introduction", "epilogue"):
        d[key] = conv[key]
        return
    num, name = key.split(":")
    num = int(num)
    for v in d["verses"]:
        if v["verse_number"] == num:
            v[name] = next(c for c in conv["verses"] if c["verse_number"] == num)[name]
            return
    new = copy.deepcopy(next(c for c in conv["verses"] if c["verse_number"] == num))
    d["verses"].append(new)
    d["verses"].sort(key=lambda v: v["verse_number"])


def git_diff(rel: str, a: str, b: str) -> list[str]:
    out = [f"diff --git a/{rel} b/{rel}\n"]
    for line in difflib.unified_diff(a.splitlines(True), b.splitlines(True), f"a/{rel}", f"b/{rel}", n=3):
        out.append(line if line.endswith("\n") else line + "\n\\ No newline at end of file\n")
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("conv", type=Path, help="uitvoer van sv_xml2json.py")
    ap.add_argument("repo", type=Path, help="input.sv-map van de repo")
    ap.add_argument("out", type=Path)
    ap.add_argument("--prefix", default="input.sv", help="pad van de map binnen de repo (standaard input.sv)")
    a = ap.parse_args(argv)
    wanted = {"text", "introduction", "epilogue", "source_text"}

    patches = {name: [] for name, _ in STAGES}
    counts = {name: 0 for name, _ in STAGES}
    changed_files = {name: 0 for name, _ in STAGES}
    for rp in sorted(a.repo.glob("*/*.json")):
        cp = a.conv / rp.relative_to(a.repo)
        if not cp.exists():
            continue
        raw = rp.read_text(encoding="utf-8")
        repo, conv = json.loads(raw), json.loads(cp.read_text(encoding="utf-8"))
        indent, newline = style(raw)
        if dump(repo, indent, newline) != raw:
            print(f"LET OP: {rp} laat zich niet byte-exact herschrijven; overgeslagen", file=sys.stderr)
            continue
        fc, fr = fields(conv, wanted), fields(repo, wanted)
        by_stage = {kind: [] for _, kind in STAGES}
        for k, vn in fc.items():
            if fr.get(k) != vn:
                by_stage[classify(vn, fr.get(k))].append(k)
        rel = f"{a.prefix}/{rp.relative_to(a.repo).as_posix()}"
        cur = copy.deepcopy(repo)
        for name, kind in STAGES:
            if not by_stage[kind]:
                continue
            before = dump(cur, indent, newline)
            for k in by_stage[kind]:
                set_field(cur, conv, k)
            patches[name] += git_diff(rel, before, dump(cur, indent, newline))
            counts[name] += len(by_stage[kind])
            changed_files[name] += 1

    a.out.mkdir(parents=True, exist_ok=True)
    for name, _ in STAGES:
        target = a.out / f"{name}.patch"
        if not patches[name]:  # git apply weigert een lege patch
            target.unlink(missing_ok=True)
            print(f"{name}.patch: geen wijzigingen, niet geschreven")
            continue
        target.write_text("".join(patches[name]), encoding="utf-8")
        print(f"{name}.patch: {counts[name]} velden in {changed_files[name]} bestanden")
    return 0


if __name__ == "__main__":
    sys.exit(main())
