"""Tests for the front matter reader (aims-template/scripts/frontmatter.py)."""

import unittest

from frontmatter import FrontMatterError, parse

VALID = """---
id: RISK-0007
title: Bias in applicant scoring: a risk
iso: [6.1.2, A.5.2]
empty_list: []
note:

---
# Body
"""


class ParseValidTest(unittest.TestCase):
    def setUp(self):
        self.data, self.body = parse(VALID)

    def test_reads_strings(self):
        self.assertEqual(self.data["id"], "RISK-0007")

    def test_keeps_colons_in_values(self):
        self.assertEqual(self.data["title"], "Bias in applicant scoring: a risk")

    def test_reads_lists(self):
        self.assertEqual(self.data["iso"], ["6.1.2", "A.5.2"])
        self.assertEqual(self.data["empty_list"], [])

    def test_allows_empty_values(self):
        self.assertEqual(self.data["note"], "")

    def test_returns_the_body(self):
        self.assertEqual(self.body, "# Body\n")


class ParseInvalidTest(unittest.TestCase):
    def assert_rejected(self, front_matter, message):
        with self.assertRaisesRegex(FrontMatterError, message):
            parse(f"---\n{front_matter}\n---\nBody\n")

    def test_rejects_missing_front_matter(self):
        with self.assertRaisesRegex(FrontMatterError, "missing front matter"):
            parse("# No front matter\n")

    def test_rejects_unclosed_front_matter(self):
        with self.assertRaisesRegex(FrontMatterError, "not closed"):
            parse("---\nid: X\n")

    def test_rejects_indentation(self):
        self.assert_rejected("owner:\n  name: X", "indentation")

    def test_rejects_lines_without_key(self):
        self.assert_rejected("- item", "expected 'key: value'")

    def test_rejects_missing_space_after_colon(self):
        self.assert_rejected("id:X", "expected a space")

    def test_rejects_duplicate_keys(self):
        self.assert_rejected("id: A\nid: B", "duplicate key")

    def test_rejects_nested_structures(self):
        self.assert_rejected("owner: {name: X}", "outside the allowed subset")
        self.assert_rejected("text: |", "outside the allowed subset")

    def test_rejects_invalid_lists(self):
        self.assert_rejected("iso: [6.1.2, A.5.2", "must end with")
        self.assert_rejected("iso: [a, [b]]", "invalid list item")
        self.assert_rejected("iso: [a, , b]", "invalid list item")


if __name__ == "__main__":
    unittest.main()
