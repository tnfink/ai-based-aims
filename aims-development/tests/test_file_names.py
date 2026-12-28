"""Tests of the short names in file names (scripts/file_names.py)."""

import unicodedata
import unittest

from file_names import slug


class SlugTest(unittest.TestCase):
    def test_forms_a_readable_short_name(self):
        for title, expected in (
            ("Support chat", "support-chat"),
            ("Prüfung der Größe", "pruefung-der-groesse"),
            (unicodedata.normalize("NFD", "Prüfung der Größe"), "pruefung-der-groesse"),
            ("ÄRGER, STRAẞE", "aerger-strasse"),
            ("Café à la carte", "cafe-a-la-carte"),
            ("Łódź GmbH", "lodz-gmbh"),
            ("Smørrebrød Æther", "smorrebrod-aether"),
            ('  \\1 "Plus" | Pro/..', "1-plus-pro"),
            ("AI 日本 2", "ai-2"),
            ("日本", ""),
            ("???", ""),
        ):
            with self.subTest(title=title):
                self.assertEqual(slug(title), expected)

    def test_cuts_a_long_name_at_a_word(self):
        self.assertEqual(slug("word " * 20), "-".join(["word"] * 8))
        self.assertEqual(slug("a" * 50), "a" * 40)


if __name__ == "__main__":
    unittest.main()
