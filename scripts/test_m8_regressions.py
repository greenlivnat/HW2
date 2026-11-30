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


class ReviewR1Regressions(unittest.TestCase):
    """Findings of the final independent review, round 1 (docs/FINAL_INDEPENDENT_REVIEW.md)."""

    def test_f01_hebrew_between_paths_stays_outside_nolinkurl(self):
        out = inline("ראו [docs/A.md; prompts/15_x.txt עד prompts/18_y.txt].")
        self.assertIn(r"\nolinkurl{prompts/15_x.txt} עד \nolinkurl{prompts/18_y.txt}", out)
        self.assertIn(r"\nolinkurl{docs/A.md}; \nolinkurl", out)

    def test_f02_title_not_cut_at_abbreviation_or_inside_parentheses(self):
        t, _ = make_bib.split_title("Mata v. Avianca, Inc., No. 22 (S.D.N.Y. 2023). https://x")
        self.assertTrue(t.startswith("Mata v. Avianca"))
        t, _ = make_bib.split_title("Extracting Data (PDF, USENIX 21, pp. 2633–2650). https://x")
        self.assertTrue(t.endswith("2633–2650)"))

    def test_f02_corporate_author_with_initials_stays_whole(self):
        self.assertEqual(make_bib.bib_authors("U.S. Copyright Office."), "{U.S. Copyright Office}")

    def test_f02_corporate_author_without_year_and_year_range(self):
        e = make_bib.entry("S-x", "EU-OSHA. Regulation 2024/1689/EU – artificial intelligence. https://e.eu/a")
        self.assertIn("author = {{EU-OSHA}}", e)
        e = make_bib.entry("S-y", "U.S. Copyright Office. (2024–2025). Copyright and AI. https://c.gov/ai/")
        self.assertIn("year = {2024–2025}", e)
        e = make_bib.entry("S-z", "Gebru, T., et al. (2018; v8 2021). Datasheets for Datasets. https://a.org/x")
        self.assertIn("note = {v8 2021}", e)

    def test_f10_paragraphs_end_with_blank_line(self):
        from txt2tex import convert
        tex = convert(["פרק 9 — כותרת", "", "שאלה?", "## סעיף", "", "פסקה ראשונה.", "", "פסקה שנייה."], "09")
        self.assertIn("פסקה ראשונה.\n\nפסקה שנייה.", tex)


class BibliographyRegressions(unittest.TestCase):
    def test_every_hebrew_note_has_an_english_rendering(self):
        refs = make_bib.collect()
        out = "\n".join(make_bib.entry(k, v) for k, v in refs.items())
        out = make_bib.english_notes(out)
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
