"""Summaries on index pages and paragraphs in a story share one text size. Run with any Python:
python -m unittest tests/test_body_text_size.py
"""
import re
import unittest
from pathlib import Path

STYLESHEET = (Path(__file__).resolve().parents[1] / "web" / "css" / "site-theme.css").read_text(encoding="utf-8")


def rules_for(class_name):
    return [body for selector, body in re.findall(r"([^{}]+)\{([^{}]*)\}", STYLESHEET) if re.search(rf"\.{class_name}\s*$", selector.strip())]


class SharedBodyTextSize(unittest.TestCase):
    def test_article_text_takes_the_shared_size_and_line_height(self):
        rules = " ".join(rules_for("ti-article__body"))
        self.assertEqual(re.findall(r"font-size: ([^;]+);", rules), ["var(--papyrus-text-body-size)"])
        self.assertEqual(re.findall(r"line-height: ([^;]+);", rules), ["var(--papyrus-text-body-line)"])

    def test_the_site_gives_index_page_summaries_no_size_of_their_own(self):
        rules = rules_for("markus-card-summary") + rules_for("papyrus-brief-blurb")
        self.assertTrue(rules)
        for rule in rules:
            self.assertNotRegex(rule, r"font-size|line-height")


if __name__ == "__main__":
    unittest.main()
