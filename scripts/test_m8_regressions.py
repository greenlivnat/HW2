"""Regression tests for the M8 (v1.0.1) fixes. Complements test_codex_regressions.py (Liat's
Codex review). Run from scripts/:  python -m unittest test_m8_regressions test_codex_regressions -v
"""
import re
import unittest

import make_bib
from qa import ROOT
from txt2tex import inline


class ConverterRegressions(unittest.TestCase):
    def test_ltr_quote_uses_english_quotes_and_keeps_question_mark(self):
        out = inline('בשאלה [LTR:"Can machines think?"], כלומר')
        self.assertIn("\\textenglish{\u201cCan machines think?\u201d}", out)

    def test_citation_is_tied_to_previous_word(self):
        out = inline("נמדד בנפרד [S-ch05-04].")
        self.assertIn("בנפרד~\\cite{S-ch05-04}.", out)
        self.assertNotIn(" \\cite{", out)

    def test_adjacent_citations_merge_into_one_tied_cite(self):
        out = inline("מוגדרת כך [S-ch03-01] [S-ch03-02]: כל")
        self.assertIn("כך~\\cite{S-ch03-01,S-ch03-02}:", out)

    def test_project_paths_beyond_docs_are_converted(self):
        for path in (".claude/skills/", "scripts/qa.py"):
            out = inline(f"נשמרו כקבצים [{path}].")
            self.assertIn("\\projref{\\nolinkurl{" + path + "}", out)


class BibliographyRegressions(unittest.TestCase):
    def test_every_hebrew_note_has_an_english_rendering(self):
        refs = make_bib.collect()
        out = "\n".join(make_bib.entry(k, v) for k, v in refs.items())
        for he, en in make_bib.HEBREW_NOTES.items():
            out = out.replace(he, en)
        self.assertFalse(make_bib.HEBREW.search(out), "Hebrew text left in a bibliography entry")

    def test_generated_bib_has_english_note_for_entry_60(self):
        bib = (ROOT / "references.bib").read_text(encoding="utf-8")
        self.assertIn("(information page)", bib)
        self.assertFalse(re.search(r"[\u0590-\u05FF]", bib))


class ClassRegressions(unittest.TestCase):
    cls = (ROOT / "latex" / "aibook.cls").read_text(encoding="utf-8")

    def test_inline_math_cannot_break(self):
        self.assertRegex(self.cls, r"\\binoppenalty=10000")
        self.assertRegex(self.cls, r"\\relpenalty=10000")

    def test_url_scheme_is_boxed(self):
        self.assertIn("\\def\\aibook@urlsplit#1://#2#3\\aibook@urlend", self.cls)

    def test_no_widows(self):
        self.assertRegex(self.cls, r"\\widowpenalty=10000")


if __name__ == "__main__":
    unittest.main()
