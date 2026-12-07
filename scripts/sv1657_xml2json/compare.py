#!/usr/bin/env python3
"""Vergelijk twee input.sv-mappen (bijv. verse conversie vs. repo) veld voor veld.

Schrijft een leesbaar rapport (markdown, met woorddiff per verschil) en een
unified diff over alle bestanden.

Gebruik:
    python3 compare.py NIEUW REPO RAPPORT.md [--udiff DIFF.patch] [--fields text,introduction,epilogue]
"""
from __future__ import annotations

import argparse
import difflib
import json
import re
import sys
from collections import Counter
from pathlib import Path


def tokens(s: str) -> list[str]:
    return re.findall(r"\s+|[^\s]+", s)


def worddiff(a: str, b: str) -> str:
    ta, tb = tokens(a), tokens(b)
    out = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, ta, tb, autojunk=False).get_opcodes():
        if op == "equal":
            seg = "".join(ta[i1:i2])
            out.append(seg if len(seg) <= 80 else seg[:35] + " … " + seg[-35:])
        else:
            if i2 > i1:
                out.append("[-" + "".join(ta[i1:i2]) + "-]")
            if j2 > j1:
                out.append("{+" + "".join(tb[j1:j2]) + "+}")
    return "".join(out)


def layout_key(s: str) -> str:
    """Tekst zonder afbreekstreepjes, witruimte en apostrofvarianten: gelijk = alleen opmaakverschil."""
    s = s.replace("'", "’")
    s = re.sub(r"(?<=\w)-\s*(?=\w)", "", s)
    return re.sub(r"\s+", "", s)


def note_key(s: str) -> str:
    """Als layout_key, maar ook zonder noot-haken <>, $ en [fol.]-restanten."""
    s = re.sub(r"\[fol\.[^\]]*\]", "", s)
    return layout_key(re.sub(r"[<>$]", "", s))


def fields(d: dict, wanted: set[str]) -> dict[str, str]:
    f = {}
    for k in ("introduction", "epilogue"):
        if k in wanted and (k in d):
            f[k] = d.get(k, "")
    for v in d.get("verses", []):
        for k in ("text", "source_text"):
            if k in wanted:
                f[f"{v['verse_number']}:{k}"] = v.get(k, "")
    return f


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("new", type=Path)
    ap.add_argument("repo", type=Path)
    ap.add_argument("report", type=Path)
    ap.add_argument("--udiff", type=Path)
    ap.add_argument("--fields", default="text,introduction,epilogue,source_text")
    ap.add_argument("--labels", default="conversie,repo", help="namen voor de linker- en rechterkant")
    a = ap.parse_args(argv)
    wanted = set(a.fields.split(","))
    left, right = a.labels.split(",")

    new_files = {p.relative_to(a.new) for p in a.new.glob("*/*.json")}
    repo_files = {p.relative_to(a.repo) for p in a.repo.glob("*/*.json")}
    rows, udiff, kinds = [], [], Counter()
    for rel in sorted(new_files & repo_files, key=lambda p: (p.parts[0], int(p.stem.split(".")[1]))):
        n = json.loads((a.new / rel).read_text(encoding="utf-8"))
        r = json.loads((a.repo / rel).read_text(encoding="utf-8"))
        fn, fr = fields(n, wanted), fields(r, wanted)
        for k in sorted(set(fn) | set(fr), key=lambda k: (k[0].isalpha(), int(k.split(":")[0]) if k[0].isdigit() else 0, k)):
            vn, vr = fn.get(k), fr.get(k)
            if vn == vr:
                continue
            if vn is not None and vr is not None and layout_key(vn) == layout_key(vr):
                kind = "opmaak (afbreking, spatie, apostrof)"
            elif vn is not None and vr is not None and note_key(vn) == note_key(vr):
                kind = "notemarkering (<…>/$…$ of [fol.])"
            else:
                kind = "ontbreekt rechts" if vr is None else "ontbreekt links" if vn is None else "inhoudelijk"
            kinds[kind] += 1
            rows.append((kind, str(rel), k, worddiff(vn or "", vr or "")))
        if a.udiff:
            udiff.extend(difflib.unified_diff(
                json.dumps(n, ensure_ascii=False, indent=2).splitlines(),
                json.dumps(r, ensure_ascii=False, indent=2).splitlines(),
                f"{left}/{rel}", f"{right}/{rel}", lineterm="", n=0))

    only_new = sorted(map(str, new_files - repo_files))
    only_repo = sorted(map(str, repo_files - new_files))
    lines = [
        f"# Verschillen: {left} (links) tegenover {right} (rechts)",
        "",
        f"- bestanden in beide: {len(new_files & repo_files)}; alleen {left}: {len(only_new)}; alleen {right}: {len(only_repo)}",
        f"- verschillende velden: {len(rows)} ({', '.join(f'{k}: {v}' for k, v in kinds.items()) or 'geen'})",
        "",
        f"Notatie: `[-tekst-]` staat alleen in {left}, `{{+tekst+}}` alleen in {right}. Ontbreekt links/rechts = veld bestaat alleen aan de andere kant.",
        "",
    ]
    if only_new:
        lines += [f"Alleen in {left}: " + ", ".join(only_new), ""]
    if only_repo:
        lines += [f"Alleen in {right}: " + ", ".join(only_repo), ""]
    order = ["inhoudelijk", "ontbreekt links", "ontbreekt rechts",
             "notemarkering (<…>/$…$ of [fol.])", "opmaak (afbreking, spatie, apostrof)"]
    for kind in order:
        sel = [r for r in rows if r[0] == kind]
        if not sel:
            continue
        lines += [f"# {kind[0].upper() + kind[1:]} ({len(sel)})", ""]
        for _, rel, k, d in sel:
            lines += [f"## {rel} · {k}", "", d, ""]
    a.report.parent.mkdir(parents=True, exist_ok=True)
    a.report.write_text("\n".join(lines), encoding="utf-8")
    if a.udiff:
        a.udiff.parent.mkdir(parents=True, exist_ok=True)
        a.udiff.write_text("\n".join(udiff) + "\n", encoding="utf-8")
    print(f"{len(rows)} verschillen -> {a.report}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
