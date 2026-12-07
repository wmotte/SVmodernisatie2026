"""Tests voor sv_xml2json.py, compare.py en repo_patch.py.

    python3 -m unittest discover -s tests -v

De integratietest draait alleen als SV_XML naar de DBNL-XML wijst. De grondtekst komt
uit input.grondtekst/ en de vergelijking gaat tegen input.sv/, beide twee mappen hoger
(als deze map in scripts/ van de repo staat) of via SV_GRONDTEKST en SV_REPO.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import textwrap
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
import sv_xml2json as conv  # noqa: E402

XML = textwrap.dedent("""\
    <?xml version="1.0" encoding="UTF-8"?>
    <TEI.2><text><body>
    <div type="chapter"><div type="svvcap">
    <interpGrp><interp type="primair" value="bibmatt001"/></interpGrp>
    <head rend="h3">Het Eerste Capittel.</head>
    <div type="svvcapinl"><p>1 Afkomste <hi rend="i">Iesu Christi</hi>. 18 Sijne ontfangenisse.</p></div>
    <div type="svvbijbelvers">
    <interpGrp><interp type="primair" value="bibmatt001:01"/></interpGrp>
    <head>1</head><p>HET <note n="1" place="margin">D. geslacht-register <hi rend="i">Christi.</hi></note> boeck des soons <note n="a" place="margin">Luce 1.31, 32.</note> Davids , 't welck.</p>
    </div>
    <div type="svvbijbelvers">
    <interpGrp><interp type="primair" value="bibmatt001:02"/></interpGrp>
    <head>2</head><p>Abraham gewan <note n="24[25]" place="margin">Gr. <hi rend="i">verordineert.</hi></note> Isaac, inne-[kolom 2]men [kolom] ende <pb n="3r" ed="fol."/>Iacob.</p>
    <p>ende de tweede alinea.</p>
    <p>3 Ende Iudas gewan Phares.</p>
    </div>
    <div type="svvbijbelvers">
    <interpGrp><interp type="primair" value="bibmatt0001:04"/></interpGrp>
    <head>4</head><p>Ende Aram gewan Aminadab.<seg type="svvslotzin"><note n="*" place="margin">Onderschrift.</note> [<hi rend="i">Slot</hi>] zin.</seg></p>
    </div>
    </div></div>
    <div type="svvboekeinde"><p><hi rend="i">Eynde</hi> MATTHEI.</p></div>
    <div type="chapter"><div type="svvcap">
    <interpGrp><interp type="primair" value="bibpsal119"/></interpGrp>
    <div type="svvcapinl"><p>Inleiding. <hi rend="i">ALEPH</hi>.</p></div>
    <div type="svvbijbelvers">
    <interpGrp><interp type="primair" value="bibpsal119:08"/></interpGrp>
    <head>8</head><p>Verlaet my niet.</p><p><hi rend="i">BETH</hi>.</p>
    </div>
    </div></div>
    </body></text></TEI.2>
    """)


class ConvertTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.xml = Path(cls.tmp.name) / "mini.xml"
        cls.xml.write_text(XML, encoding="utf-8")
        conv.WARNINGS.clear()
        cls.chapters = conv.parse(cls.xml)
        cls.mat = conv.build_json("matt", 1, cls.chapters[("matt", 1)], None)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def verse(self, n):
        return next(v for v in self.mat["verses"] if v["verse_number"] == n)["text"]

    def test_book_codes(self):
        self.assertEqual(self.mat["book"], "MATT")
        self.assertEqual(conv.BOOKS["job_"], ("JOB", "JOB"))
        self.assertEqual(len(conv.BOOKS), 66)

    def test_introduction_without_markup(self):
        self.assertEqual(self.mat["introduction"], "1 Afkomste Iesu Christi. 18 Sijne ontfangenisse.")

    def test_kanttekening_and_crossref(self):
        self.assertEqual(self.verse(1),
                         "HET <D. geslacht-register Christi.> boeck des soons $Luce 1.31, 32.$ Davids, ’t welck.")

    def test_irregular_note_number_stays_kanttekening(self):
        self.assertIn("<Gr. verordineert.>", self.verse(2))

    def test_column_markers_and_hyphenation(self):
        v2 = self.verse(2)
        self.assertIn("innemen", v2)
        self.assertNotIn("kolom", v2)
        self.assertIn("ende Iacob.", v2)

    def test_second_paragraph_kept(self):
        self.assertTrue(self.verse(2).endswith("Iacob. ende de tweede alinea."))

    def test_verse_hidden_in_previous_verse_is_split(self):
        self.assertEqual(self.verse(3), "Ende Iudas gewan Phares.")

    def test_four_digit_chapter_code(self):
        self.assertEqual(self.verse(4), "Ende Aram gewan Aminadab.")

    def test_epilogue(self):
        self.assertEqual(self.mat["epilogue"], "Onderschrift. [Slot] zin. Eynde MATTHEI.")

    def test_psalm119_letter_headings_dropped(self):
        ps = conv.build_json("psal", 119, self.chapters[("psal", 119)], None)
        self.assertEqual(ps["introduction"], "Inleiding.")
        self.assertEqual(ps["verses"][0]["text"], "Verlaet my niet.")

    def test_source_text_and_corrections(self):
        src = {"verses": [{"verse_number": 1, "source_text": "Βίβλος γενέσεως"}]}
        data = conv.build_json("matt", 1, self.chapters[("matt", 1)], src)
        self.assertEqual(data["verses"][0]["source_text"], "Βίβλος γενέσεως")
        self.assertEqual(data["verses"][1]["source_text"], "")
        n = conv.apply_corrections(data, [{"book": "MAT", "chapter": 1, "verse": 1,
                                           "old": "Luce 1.31", "new": "Luce 1.32"}], "MAT")
        self.assertEqual(n, 1)
        self.assertIn("$Luce 1.32, 32.$", data["verses"][0]["text"])
        m = conv.apply_source_extra(data, [{"book": "MAT", "chapter": 1, "verse": 2, "source_text": "Ἀβραὰμ "}], "MAT")
        self.assertEqual((m, data["verses"][1]["source_text"]), (1, "Ἀβραὰμ "))
        self.assertEqual(conv.apply_source_extra(data, [{"book": "MAT", "chapter": 1, "verse": 1,
                                                          "source_text": "x"}], "MAT"), 0)  # niet overschrijven

    def test_cli_writes_repo_layout(self):
        out = Path(self.tmp.name) / "out"
        subprocess.run([sys.executable, str(HERE / "sv_xml2json.py"), str(self.xml), str(out)],
                       check=True, capture_output=True)
        f = out / "MAT" / "MAT.1.json"
        d = json.loads(f.read_text(encoding="utf-8"))
        self.assertEqual(list(d), ["book", "chapter", "introduction", "verses", "epilogue"])
        self.assertEqual(list(d["verses"][0]), ["verse_number", "text", "source_text"])
        self.assertFalse(f.read_text(encoding="utf-8").endswith("\n"))  # zoals input.sv


class RepoPatchTest(unittest.TestCase):
    """repo_patch.py: cumulatieve git-patches die repo-opmaak (inspringing, slotregel) behouden."""

    def test_patches_apply_with_git(self):
        import shutil
        if not shutil.which("git"):
            self.skipTest("git ontbreekt")
        with tempfile.TemporaryDirectory() as t:
            t = Path(t)
            repo, convd, out = t / "repo", t / "conv", t / "patches"
            (repo / "input.sv" / "MAT").mkdir(parents=True)
            (convd / "MAT").mkdir(parents=True)
            old = {"book": "MATT", "chapter": 1, "introduction": "Inleiding D. kort",
                   "verses": [{"verse_number": 1, "text": "HET D. boeck inne-men", "source_text": "Βίβλος "},
                              {"verse_number": 3, "text": "Ende Iu-das", "source_text": "Ἰούδας "}]}
            new = json.loads(json.dumps(old))
            new["verses"][0]["text"] = "HET <D.> boeck innemen ende meer"
            new["verses"].insert(1, {"verse_number": 2, "text": "Abraham", "source_text": "Ἀβραὰμ "})
            new["epilogue"] = "Eynde"
            new["introduction"] = "Inleiding <D. kort>"  # noten
            new["verses"][2]["text"] = "Ende Iudas"  # opmaak
            raw = json.dumps(old, ensure_ascii=False, indent=4)
            (repo / "input.sv" / "MAT" / "MAT.1.json").write_text(raw, encoding="utf-8")
            (convd / "MAT" / "MAT.1.json").write_text(json.dumps(new, ensure_ascii=False, indent=2), encoding="utf-8")
            subprocess.run(["git", "init", "-q", str(repo)], check=True)
            subprocess.run([sys.executable, str(HERE / "repo_patch.py"), str(convd), str(repo / "input.sv"), str(out)],
                           check=True, capture_output=True)
            for name in ("01_inhoud", "02_noten", "03_opmaak"):
                subprocess.run(["git", "apply", str(out / f"{name}.patch")], cwd=repo, check=True)
            got = (repo / "input.sv" / "MAT" / "MAT.1.json").read_text(encoding="utf-8")
            self.assertEqual(json.loads(got), new)
            self.assertEqual(got, json.dumps(new, ensure_ascii=False, indent=4))  # 4 spaties, geen slotregel
            # tekstverschil met extra woorden is inhoud; vers 2 en epiloog ontbreken in de repo
            self.assertIn("Abraham", (out / "01_inhoud.patch").read_text(encoding="utf-8"))
            self.assertIn("Eynde", (out / "01_inhoud.patch").read_text(encoding="utf-8"))
            self.assertIn("<D. kort>", (out / "02_noten.patch").read_text(encoding="utf-8"))
            self.assertIn("Ende Iudas", (out / "03_opmaak.patch").read_text(encoding="utf-8"))

    def test_empty_stage_is_not_written(self):
        with tempfile.TemporaryDirectory() as t:
            t = Path(t)
            for d in ("repo/MAT", "conv/MAT"):
                (t / d).mkdir(parents=True)
            base = {"book": "MATT", "chapter": 1, "introduction": "", "verses": [
                {"verse_number": 1, "text": "Het boeck", "source_text": ""}]}
            (t / "repo/MAT/MAT.1.json").write_text(json.dumps(base, indent=2), encoding="utf-8")
            base["verses"][0]["text"] = "Het boeck des soons"
            (t / "conv/MAT/MAT.1.json").write_text(json.dumps(base, indent=2), encoding="utf-8")
            subprocess.run([sys.executable, str(HERE / "repo_patch.py"), str(t / "conv"), str(t / "repo"), str(t / "out")],
                           check=True, capture_output=True)
            self.assertEqual(sorted(p.name for p in (t / "out").iterdir()), ["01_inhoud.patch"])


def _repo_dir(env: str, name: str) -> str | None:
    """Pad uit de omgevingsvariabele, of de map twee mappen hoger (scripts/sv1657_xml2json/ in de repo)."""
    if os.environ.get(env):
        return os.environ[env]
    guess = HERE.parent.parent / name
    return str(guess) if guess.is_dir() else None


def _repo_input() -> str | None:
    return _repo_dir("SV_REPO", "input.sv")


def _grondtekst() -> str | None:
    return _repo_dir("SV_GRONDTEKST", "input.grondtekst") or _repo_input()


@unittest.skipUnless(os.environ.get("SV_XML") and _repo_input() and _grondtekst(),
                     "SV_XML niet gezet, of input.sv/input.grondtekst niet gevonden")
class IntegrationTest(unittest.TestCase):
    """Volledige conversie tegen input.sv: alle bestanden, geen tekst die alleen in input.sv staat,
    en na de drie patches op een kopie geen enkel verschil meer."""

    def test_conversion_and_patches(self):
        import shutil
        repo_in = _repo_input()
        with tempfile.TemporaryDirectory() as t:
            t = Path(t)
            out, rep = t / "out", t / "r.md"
            subprocess.run([sys.executable, str(HERE / "sv_xml2json.py"), os.environ["SV_XML"], str(out),
                            "--source-dir", _grondtekst(),
                            "--corrections", str(HERE / "corrections.json"),
                            "--source-extra", str(HERE / "source_text_extra.json")], check=True, capture_output=True)
            self.assertEqual(len(list(out.glob("*/*.json"))), 1189)
            isa = json.loads((out / "ISA" / "ISA.15.json").read_text(encoding="utf-8"))
            self.assertEqual(isa["verses"][3]["verse_number"], 4)
            self.assertTrue(isa["verses"][3]["source_text"].startswith("וַתִּזְעַ֤ק"))
            subprocess.run([sys.executable, str(HERE / "compare.py"), str(out), repo_in, str(rep)],
                           check=True, capture_output=True)
            self.assertNotIn("\n# Ontbreekt links", rep.read_text(encoding="utf-8"))

            copy = t / "kopie"
            shutil.copytree(repo_in, copy / "input.sv")
            subprocess.run(["git", "init", "-q", str(copy)], check=True)
            subprocess.run([sys.executable, str(HERE / "repo_patch.py"), str(out), str(copy / "input.sv"), str(t / "p")],
                           check=True, capture_output=True)
            for patch in sorted((t / "p").glob("*.patch")):
                subprocess.run(["git", "apply", str(patch)], cwd=copy, check=True)
            subprocess.run([sys.executable, str(HERE / "compare.py"), str(out), str(copy / "input.sv"), str(rep)],
                           check=True, capture_output=True)
            self.assertIn("verschillende velden: 0 (geen)", rep.read_text(encoding="utf-8"))

    @unittest.skipUnless((HERE.parent.parent / "input.grondtekst").is_dir(), "input.grondtekst niet gevonden")
    def test_bouw_input_sv_reproduces_local_copy(self):
        with tempfile.TemporaryDirectory() as t:
            dest = Path(t) / "input.sv"
            subprocess.run([sys.executable, str(HERE / "bouw_input_sv.py"), "--xml", os.environ["SV_XML"],
                            "--doel", str(dest)], check=True, capture_output=True)
            rep = Path(t) / "r.md"
            subprocess.run([sys.executable, str(HERE / "compare.py"), str(dest), _repo_input(), str(rep)],
                           check=True, capture_output=True)
            self.assertIn("verschillende velden: 0 (geen)", rep.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
