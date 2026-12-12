"""Regression cases for PMG editorial checks. Run with python -B -m unittest checks.test_checks."""
from pathlib import Path
import tempfile
import unittest

from .library import Library
from .site import check_site


class EditorialTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        for lang in ("ru", "en"):
            (self.root / lang).mkdir()
            (self.root / lang / "A.md").write_text(
                f"---\ntitle: A\nlang: {lang}\nrevision: 2\ntranslation_key: a\n"
                "translated_revision: 2\n---\n\nText.\n\n## X $z$\n", encoding="utf-8")

    def add(self, text):
        with (self.root / "ru/A.md").open("a", encoding="utf-8") as file:
            file.write(text + "\n")
        return Library(self.root)

    def test_links(self):
        lib = self.add("[[#X $z$|here]] and $[X](1+t)$\n\n\x60[[ignore]]\x60\n\n"
                       "\x60\x60\x60python\n[[ignore]]\n\x60\x60\x60\n[[absent]]\n[[#bad]]")
        lib.check_links(lib.pages["ru/A"])
        self.assertEqual(len(lib.refs["ru/A"]), 3)
        self.assertEqual(len(lib.issues), 2)
        self.assertIn("absent", lib.issues[0][2])
        self.assertIn("#bad", lib.issues[1][2])

    def test_language_link_and_idempotence(self):
        lib = Library(self.root)
        suggested = lib.with_language_link("ru/A")
        self.assertIn("[[en/A|English]]", suggested)
        self.assertNotEqual(suggested, (self.root / "ru/A.md").read_text(encoding="utf-8"))
        (self.root / "ru/A.md").write_text(suggested, encoding="utf-8")
        self.assertEqual(Library(self.root).with_language_link("ru/A"), suggested)

    def test_unmatched_delimiter(self):
        lib = self.add("> $$\n> a=b")
        lib.check_metadata(lib.pages["ru/A"])
        self.assertTrue(any("unclosed display" in note for _, _, note in lib.issues))

    def test_translation_keeps_multiplicity(self):
        lib = self.add("$v$ and $H$ and $v$")
        with (self.root / "en/A.md").open("a", encoding="utf-8") as file:
            file.write("$H$ and $v$\n")
        lib = Library(self.root)
        lib.check_translation("ru/A", detailed=True)
        self.assertTrue(any("inline math" in m for _, _, m in lib.issues))

    def test_reference_history(self):
        lib = self.add("| 1 | 2026-10-09 | Created |")
        page = lib.pages["ru/A"]
        page.meta.update(translation_key="pmg-core-specification", updated="2026-12-12")
        lib.check_metadata(page)
        self.assertTrue(any("history" in m for _, _, m in lib.issues))

    def test_duplicate_key(self):
        path = self.root / "ru/A.md"
        text = path.read_text(encoding="utf-8").replace("lang: ru", "lang: ru\nlang: ru")
        path.write_text(text, encoding="utf-8")
        self.assertTrue(any("duplicate YAML" in m for _, _, m in Library(self.root).issues))

    def test_rendered_output(self):
        (self.root / "index.html").write_text(
            '<article><a href="/pmg-notes">Home</a><a href="ru/a#valid">A</a>'
            '<a href="ru/a#missing">B</a><img src="missing.svg">'
            '<span class="katex-error"></span><code>[[code]]</code>[[literal]]</article>',
            encoding="utf-8")
        (self.root / "ru/a.html").write_text('<h2 id="valid">ok</h2>', encoding="utf-8")
        (self.root / "alias.html").write_text(
            '<meta http-equiv="refresh" content="0; url=alias.html">', encoding="utf-8")
        errors = [m for status, m in check_site(self.root) if status == "ERROR"]
        self.assertEqual(len(errors), 5, errors)
        for match in ("missing anchor", "missing.svg", "KaTeX", "literal wikilink", "redirect loop"):
            self.assertTrue(any(match in msg for msg in errors))


if __name__ == "__main__":
    unittest.main()
