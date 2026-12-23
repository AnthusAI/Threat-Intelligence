"""The rules in web/hooks.py that are plain functions of a story's text. Run with a Python that has papyrus-newsroom installed:
python -m unittest tests/test_reader_hooks.py
"""
import json
import re
import struct
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace

WEB = Path(__file__).resolve().parents[1] / "web"
sys.path.insert(0, str(WEB))

import hooks  # noqa: E402
from plates import PLATES, PUBLICATION_PLATE  # noqa: E402


def article(slug, topic="aws", **front_matter):
    return SimpleNamespace(slug=slug, topic=topic, type="article", url=f"/articles/{slug}/", title=slug, data=front_matter, image=None, image_dark=None)


def page_of(*entries):
    return SimpleNamespace(entries=entries, ranked=list)


class CheckNowInAStory(unittest.TestCase):
    def test_each_paragraph_is_one_item_in_order_and_leaves_the_text(self):
        checks, body = hooks._split_checks(
            "<p>Before.</p>\n<p>What to check now: list the buckets that hold names. Then ask who can read them.</p>\n<p>What to check now: review one role.</p>\n<p>After.</p>"
        )
        self.assertEqual(checks, ["<strong>List the buckets that hold names.</strong> Then ask who can read them.", "<strong>Review one role.</strong>"])
        self.assertEqual(body, "<p>Before.</p>\n<p>After.</p>")

    def test_a_closing_list_of_checks_moves_with_its_heading(self):
        checks, body = hooks._split_checks(
            '<p>Text.</p>\n<h2 id="checks-to-run-this-week">Checks to run this week</h2>\n<ul>\n<li><strong>Read the change.</strong> Not only the test.</li>\n<li>Run it twice.</li>\n</ul>\n<h2 id="references">References</h2>'
        )
        self.assertEqual(checks, ["<strong>Read the change.</strong> Not only the test.", "<strong>Run it twice.</strong>"])
        self.assertEqual(body, '<p>Text.</p>\n<h2 id="references">References</h2>')

    def test_a_story_with_no_checks_is_unchanged_and_has_no_box(self):
        text = "<p>Check coverage before trusting completeness.</p>"
        self.assertEqual(hooks._split_checks(text), ([], text))
        self.assertEqual(hooks._check_now([]), "")


class CheckNowOnTheFrontPage(unittest.TestCase):
    def test_the_first_article_with_checks_supplies_up_to_three(self):
        markup = hooks._front_page_checks(page_of(article("plain"), article("listed", checks=["One & all", "Two", "Three", "Four"]), article(hooks.FRONT_PAGE_CHECKS_STORY)))
        self.assertIn("One &amp; all", markup)
        self.assertNotIn("Four", markup)
        self.assertIn('href="/articles/listed/"', markup)

    def test_without_one_the_kept_checks_stand_while_their_story_is_published(self):
        self.assertIn("attackers give up", hooks._front_page_checks(page_of(article("plain"), article(hooks.FRONT_PAGE_CHECKS_STORY))))
        self.assertEqual(hooks._front_page_checks(page_of(article("plain"))), "")


class TheOpeningPicture(unittest.TestCase):
    def test_a_picture_the_text_starts_with_moves_into_the_opening(self):
        figure = '<figure class="papyrus-image papyrus-image--inline"><img loading="lazy" src="/a.png"></figure>'
        picture, body = hooks._split_opening_picture(f"<style>x</style>{figure}\n<p>Text.</p>")
        self.assertIn('loading="eager"', picture)
        self.assertEqual(body, "<style>x</style>\n<p>Text.</p>")

    def test_a_picture_further_down_stays_in_the_text(self):
        text = '<p>Text.</p><figure class="papyrus-image"><img src="/a.png"></figure>'
        self.assertEqual(hooks._split_opening_picture(text), ("", text))

    def test_a_story_with_no_cover_shows_its_plate_or_the_publications(self):
        known = next(iter(PLATES))
        self.assertEqual(hooks._opening_picture(article(known), ""), PLATES[known])
        self.assertEqual(hooks._opening_picture(article("unknown"), ""), PUBLICATION_PLATE)


class SectionLinks(unittest.TestCase):
    def test_a_section_whose_only_article_is_the_lead_has_no_link(self):
        self.assertEqual(hooks._front_page_sections(page_of(article("lead", "ai"), article("a", "aws"), article("b", "azure"), article("c", "aws"))), ["aws", "azure"])


class SectionNames(unittest.TestCase):
    def test_a_section_the_newsroom_adds_is_named_without_hyphens(self):
        self.assertEqual(hooks._section_name("threat-models"), "Threat Models")
        self.assertEqual(hooks._section_name("physical-ai"), "Physical AI")
        self.assertEqual(hooks._section_name("models-data"), "Models & Data")
        self.assertEqual(hooks._section_name(""), "")
        self.assertEqual(hooks.card_kicker(article("a", "threat-models"), None), "Threat Models")

    def test_section_headings_have_the_same_names_and_other_headings_are_unchanged(self):
        heading = '<h2 class="papyrus-group-title">{}</h2>'
        self.assertEqual(hooks.page_finish(heading.format("threat-models") + heading.format("models-data"), None), heading.format("Threat Models") + heading.format("Models &amp; Data"))
        self.assertEqual(hooks.page_finish(heading.format("More stories"), None), heading.format("More stories"))


class TheUpdatedDate(unittest.TestCase):
    def test_it_has_the_same_format_as_the_published_date(self):
        markup = '<span class="spime-updated">Updated <time class="spime-updated-date" datetime="2026-12-23T01:41:20.000Z">December 23, 2026</time></span>'
        self.assertEqual(hooks._updated_line(markup), 'Updated <time datetime="2026-12-23T01:41:20.000Z">23 December 2026</time>.')
        self.assertEqual(hooks._updated_line(""), "")


class Plates(unittest.TestCase):
    def test_every_plate_is_sixteen_by_nine_and_described(self):
        for markup in (*PLATES.values(), PUBLICATION_PLATE):
            width, height = markup.split('viewBox="')[1].split('"')[0].split()[2:]
            self.assertAlmostEqual(float(width) / float(height), 16 / 9, places=2)
            self.assertIn('aria-label="', markup)


class WebIcons(unittest.TestCase):
    def test_public_pages_and_the_newsroom_name_the_same_icon_files_and_they_exist(self):
        icons = json.loads((WEB / "projection.json").read_text())["icons"]
        brand = (WEB.parent / "publication" / "brand.ts").read_text()
        light, touch = re.search(r'icons: \{ light: "([^"]+)", appleTouch: "([^"]+)" \}', brand).groups()
        self.assertEqual((icons["icon"], icons["appleTouch"]), (light, touch))
        for address in (light, touch):
            self.assertTrue((WEB / address.lstrip("/")).is_file(), address)

    def test_the_home_screen_icon_is_180_pixels_and_opaque(self):
        header = (WEB / "assets" / "apple-touch-icon.png").read_bytes()[16:26]
        width, height, _depth, colour = struct.unpack(">IIBB", header)
        self.assertEqual((width, height), (180, 180))
        self.assertIn(colour, (0, 2, 3))


if __name__ == "__main__":
    unittest.main()
