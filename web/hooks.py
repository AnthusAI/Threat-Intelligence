"""Threat Intelligence on the standard Papyrus front end: the parts that are this publication's own.

Settings are in projection.json and the look is css/site-theme.css. What lives here is the page chrome (header,
masthead, footer), the line drawings that stand in for a cover, and the article and post page (pictogram figure, revision history, related rail). The front page and
the index pages are Papyrus's standard front layout (pages/*.md); the theme styles it.
"""

from __future__ import annotations

import re
from datetime import datetime
from html import escape

from papyrus_content.projection.standard.fragments import article_body

from pictograms import MASTHEAD_WEB, PLATES

NAME = "Threat Intelligence"
TAGLINE = "Practical advice for staying secure as the threat landscape shifts."
THEME_STORAGE_KEY = "anthus-threat-intelligence-theme"

# What each page depends on: every page reads every Story, so a Story in any topic refreshes the front page and listings.
DEPENDS_ON = None

PRE_PAINT_THEME_SCRIPT = (
    "(function(){try{var s=window.localStorage.getItem(%r);"
    "document.documentElement.setAttribute('data-theme',s==='light'||s==='dark'||s==='system'?s:'system');}"
    "catch(e){document.documentElement.setAttribute('data-theme','system');}})();" % THEME_STORAGE_KEY
)

BRAND_MARK = (
    '<svg aria-hidden="true" class="brand-web-mark" height="{size}" viewBox="0 0 20 20" width="{size}">'
    '<g class="f-none s-line" stroke-width="1"><polygon points="18,10 15.66,15.66 10,18 4.34,15.66 2,10 4.34,4.34 10,2 15.66,4.34"/>'
    '<polygon points="14,10 12.83,12.83 10,14 7.17,12.83 6,10 7.17,7.17 10,6 12.83,7.17"/>'
    '<path d="M2 10H18M10 2V18M4.34 4.34L15.66 15.66M15.66 4.34L4.34 15.66"/></g>'
    '<circle class="f-signal" cx="15.66" cy="15.66" r="2.4"/></svg>'
)

THEME_ICONS = {
    "system": '<svg aria-hidden="true" fill="none" height="16" stroke="currentColor" stroke-width="1.5" viewBox="0 0 16 16" width="16"><rect height="9" rx="1.5" width="12" x="2" y="2.5"/><path d="M5.5 14h5M8 11.5V14" stroke-linecap="round"/></svg>',
    "light": '<svg aria-hidden="true" fill="none" height="16" stroke="currentColor" stroke-linecap="round" stroke-width="1.5" viewBox="0 0 16 16" width="16"><circle cx="8" cy="8" r="3"/><path d="M8 1.5v1.5M8 13v1.5M1.5 8H3M13 8h1.5M3.4 3.4l1 1M11.6 11.6l1 1M3.4 12.6l1-1M11.6 4.4l1-1"/></svg>',
    "dark": '<svg aria-hidden="true" fill="none" height="16" stroke="currentColor" stroke-linejoin="round" stroke-width="1.5" viewBox="0 0 16 16" width="16"><path d="M13.5 9.6A5.75 5.75 0 0 1 6.4 2.5a5.75 5.75 0 1 0 7.1 7.1Z"/></svg>',
}


def _date_label(entry) -> str:
    try:
        day = datetime.fromisoformat(entry.date[:10])
    except ValueError:
        return ""
    return f"{day.strftime('%b')} {day.day}"


def _published(entry) -> str:
    return entry.summary.published_at or entry.date


DESKS = {
    "ai": "AI",
    "aws": "AWS",
    "azure": "Azure",
    "gaming": "Gaming",
    "mission": "Mission",
    "newsroom": "Newsroom",
}


def _desk(entry) -> str:
    """The topic the Story is about. Pages live under their type, so the topic is the stored section, not the page group."""
    return DESKS.get(entry.topic or "", "")


def _plate(entry) -> str:
    return PLATES.get(entry.slug, "")


PLACEHOLDER_PLATE = f'<div class="figure-plate pictogram-plate"><span class="pictogram-plate__placeholder-mark">{BRAND_MARK.format(size=96)}</span></div>'


# ---------------------------------------------------------------------------------------------------- chrome

def _theme_switch() -> str:
    buttons = "".join(
        f'<button aria-label="{label} theme" aria-pressed="false" class="ti-theme-switch__button" data-theme-choice="{value}" title="{label} theme" type="button">{THEME_ICONS[value]}</button>'
        for value, label in (("system", "System"), ("light", "Light"), ("dark", "Dark"))
    )
    return f'<div aria-label="Theme" class="ti-theme-switch" role="group">{buttons}</div>'


def _footer_inner() -> str:
    return (
        '<div class="ti-site-footer"><div class="ti-site-footer__columns"><div class="ti-site-footer__about">'
        f'<a aria-label="Anthus AI Solutions, Threat Intelligence home" class="ti-site-footer__brand" href="/">{BRAND_MARK.format(size=24)}<span>Anthus Threat Intelligence</span></a>'
        f'<p class="ti-site-footer__description">{escape(TAGLINE)}<br/>Published by Anthus AI Solutions.</p>'
        f'{_theme_switch()}</div>'
        '<nav aria-label="Footer" class="ti-site-footer__links"><ul class="ti-site-footer__utility-links">'
        '<li><a href="/">Posts</a></li><li><a href="/feed.xml">RSS feed</a></li><li><a class="ti-text-button" href="/newsroom">Log in</a></li>'
        '<li><a href="https://anth.us/privacy/">Privacy</a></li><li><a href="#cookie-settings">Cookie settings</a></li>'
        '</ul></nav></div>'
        f'<p aria-hidden="true" class="ti-site-footer__wordmark">{NAME}</p></div>'
    )


def _footer() -> str:
    return f'<footer>{_footer_inner()}</footer>'


def _shell(main: str) -> str:
    return (
        '<a class="ti-skip-link" href="#main">Skip to content</a>'
        f'<div class="ti-container"><main id="main">{main}</main>{_footer()}</div>'
    )


def head_extra(page) -> str:
    return f"<script>{PRE_PAINT_THEME_SCRIPT}</script>"


def body_class(page) -> str:
    return "ti-site"


# ---------------------------------------------------------------------------------------------------- pages

def card_picture(entry, page) -> str:
    """The picture of a Story with no stored cover: its line drawing, or the publication's web on the same dot-grid plate."""
    return _plate(entry) or PLACEHOLDER_PLATE


def card_kicker(entry, page) -> str:
    return _desk(entry)


def _sections_panel(page) -> str:
    """The front page's side column: the sections under the lead, each a link to its place on the page, on the dot grid. The Story in the lead is not counted twice."""
    articles = page.ranked([entry for entry in page.entries if entry.type == "article" and entry.url])
    lead = next(iter(articles), None)
    counts: dict[str, int] = {}
    for entry in articles:
        if entry.topic and entry is not lead:
            counts[entry.topic] = counts.get(entry.topic, 0) + 1
    if not counts:
        return ""
    rows = "".join(
        f'<li><a href="#section-{escape(topic)}"><span class="ti-sections__name">{escape(DESKS.get(topic, topic))}</span>'
        f'<span class="ti-sections__count">{count}</span></a></li>'
        for topic, count in counts.items()
    )
    return f'<nav aria-label="Sections" class="ti-sections figure-plate"><h2 class="ti-sections__label">Sections</h2><ul>{rows}</ul>{BRAND_MARK.format(size=320)}</nav>'


def block(name, attributes, page) -> str:
    if name == "ti-masthead":
        return _masthead(attributes.get("title", NAME), attributes.get("dek", ""))
    if name == "ti-sections":
        return _sections_panel(page)
    return ""


def masthead(page) -> str:
    """No header bar: the brand, Posts, Log in and the theme switch live in the footer, so the page starts with the masthead's web."""
    return ""


def footer(page) -> str:
    return _footer_inner()


def _masthead(title: str = NAME, dek: str = "") -> str:
    """The network drawing at the top edge with the page's title beside it. An index page's title sits in the same place as the publication's name on the front page."""
    line = f'<a href="/">{NAME}</a>. {escape(dek)}' if dek else escape(TAGLINE.rstrip("."))
    return (
        '<section aria-labelledby="ti-masthead-wordmark" class="ti-masthead"><div class="ti-masthead__web">'
        f'<div aria-hidden="true" class="blog-page-background">{MASTHEAD_WEB}</div></div>'
        f'<div class="ti-masthead__copy"><h1 class="ti-masthead__wordmark" id="ti-masthead-wordmark">{escape(title)}</h1>'
        f'<p class="ti-masthead__tagline">{line}</p></div></section>'
    )


def _post(page) -> str:
    """An article or post page laid out like Machines on Machines: the text with its concepts and public revision history, and beside it on a wide
    window (under it on a narrow one) the related Stories and the related References."""
    entry = page.entry
    desk = f"<span>{escape(_desk(entry))}</span>" if _desk(entry) else ""
    dek = f'<p class="ti-article__dek">{escape(entry.summary_text)}</p>' if entry.summary_text else ""
    figure = f'<div class="ti-article__figure ti-post__image">{_plate(entry)}</div>' if _plate(entry) else ""
    updated_date = page.story_updated_date()
    body = _with_concepts_before_references(article_body(page.fragment), _concepts(page))
    rail = _related_rail(page)
    columns_class = "ti-article__columns ti-article__columns--with-rail" if rail else "ti-article__columns"
    return (
        f'{page.page_actions}<article class="ti-article ti-post"><header class="ti-article__header">'
        f'<p class="ti-kicker"><a class="ti-kicker__signal" href="/">{"Article" if getattr(entry, "type", "") == "article" else "Post"}</a>{desk}<time datetime="{escape(_published(entry))}">{escape(_date_label(entry))}</time>{updated_date}</p>'
        f'<h1 class="ti-article__headline ti-post__headline">{escape(entry.title)}</h1>{dek}</header>'
        f'{figure}<div class="{columns_class}"><div class="ti-article__main"><div class="ti-article__body">{body}</div>'
        f'{page.story_spime(mode="detailed")}</div>{rail}</div></article>'
        '<p class="ti-article__back"><a class="ti-secondary-button" href="/">Back to the feed</a></p>'
    )


REFERENCES_HEADING_AND_LIST = re.compile(r'(?:<h2 id="references">[^<]*</h2>\s*)?<ol class="citationslist"><li')


def _concepts(page) -> str:
    """The concept pages the Story is tagged with, the ones the most Stories use first, as a row of links."""
    concept_links = [link for link in getattr(page, "concept_links", ()) if link.get("href") and link.get("name")]
    if not concept_links:
        return ""
    concept_links.sort(key=lambda link: (-(link.get("stories") or 0), str(link["name"]).casefold()))
    items = "".join(f'<li><a class="ti-concepts__link" href="{escape(link["href"])}">{escape(link["name"])}</a></li>' for link in concept_links)
    return f'<section aria-label="Concepts" class="ti-concepts"><ul class="ti-concepts__list">{items}</ul></section>'


def _with_concepts_before_references(body: str, concepts: str) -> str:
    if not concepts:
        return body
    references = REFERENCES_HEADING_AND_LIST.search(body)
    if references is None:
        return body + concepts
    return f"{body[:references.start()]}{concepts}{body[references.start():]}"


def _root_absolute_picture_path(path):
    """A stored picture path (`media/assets/<slug>/<file>`) as the address it is served from (`/assets/<slug>/<file>`), so it resolves from any page."""
    if not path or re.match(r"^(https?:)?//", path) or path.startswith("/"):
        return path
    return "/" + (path[len("media/"):] if path.startswith("media/assets/") else path)


def _related_story_picture(story) -> str:
    image = _root_absolute_picture_path(story.get("image"))
    if image:
        return f'<span class="ti-related-story__picture"><img alt="" decoding="async" loading="lazy" src="{escape(image)}"/></span>'
    slug_from_address = str(story.get("url") or "").rstrip("/").rsplit("/", 1)[-1]
    plate = PLATES.get(slug_from_address, "")
    return f'<span aria-hidden="true" class="ti-related-story__picture">{plate}</span>' if plate else ""


def _related_story_card(story) -> str:
    summary = f'<span class="ti-related-story__summary">{escape(story["summary"])}</span>' if story.get("summary") else ""
    date = _date_label_of_stamp(story.get("date") or "")
    date_line = f'<span class="ti-related-story__date">{escape(date)}</span>' if date else ""
    return (
        f'<a class="ti-related-story" href="{escape(story["url"])}">{_related_story_picture(story)}'
        f'<span class="ti-related-story__text"><span class="ti-related-story__title">{escape(story["title"])}</span>{summary}{date_line}</span></a>'
    )


def _related_reference_tile(reference) -> str:
    """Somebody else's page: a quiet text tile (the site, the headline, a short summary) that opens in a new tab."""
    medium_label = "Video" if reference.get("medium") == "video" else ""
    host_line = " · ".join(part for part in (reference.get("host") or "", medium_label) if part)
    summary = f'<span class="ti-related-reference__summary">{escape(reference["summary"])}</span>' if reference.get("summary") else ""
    return (
        f'<a class="ti-related-reference" href="{escape(reference["url"])}" rel="noopener noreferrer" target="_blank">'
        f'<span class="ti-related-reference__host">{escape(host_line)}<span aria-hidden="true" class="ti-related-reference__external"> ↗</span>'
        '<span class="ti-visually-hidden"> (opens in a new tab)</span></span>'
        f'<span class="ti-related-reference__title">{escape(reference["title"])}</span>{summary}</a>'
    )


def _rail_section(identifier: str, title: str, items_class: str, items: str) -> str:
    return (
        f'<section aria-labelledby="{identifier}" class="ti-related-rail__section"><h2 class="ti-related-rail__title" id="{identifier}">{escape(title)}</h2>'
        f'<div class="{items_class}">{items}</div></section>'
    )


def _related_rail(page) -> str:
    """See also (related articles), Posts (related posts) and Related findings (accepted References linked to the Story), each only when there is something in it."""
    related_stories = [story for story in getattr(page, "related_stories", ()) if story.get("url") and story.get("title")]
    related_articles = [story for story in related_stories if story.get("type") == "article"]
    related_posts = [story for story in related_stories if story.get("type") != "article"]
    related_references = [reference for reference in getattr(page, "related_references", ()) if reference.get("url") and reference.get("title")]
    sections = []
    if related_articles:
        sections.append(_rail_section("ti-see-also", "See also", "ti-related-rail__stories", "".join(_related_story_card(story) for story in related_articles)))
    if related_posts:
        sections.append(_rail_section("ti-related-posts", "Posts", "ti-related-rail__stories", "".join(_related_story_card(story) for story in related_posts)))
    if related_references:
        sections.append(_rail_section("ti-related-findings", "Related findings", "ti-related-rail__references", "".join(_related_reference_tile(reference) for reference in related_references)))
    return f'<aside aria-label="Related" class="ti-related-rail">{"".join(sections)}</aside>' if sections else ""


def _date_label_of_stamp(stamp: str) -> str:
    try:
        day = datetime.fromisoformat(stamp[:10])
    except ValueError:
        return ""
    return f"{day.strftime('%b')} {day.day}, {day.year}"


def page_body(page):
    if page.kind == "item":
        return _shell(_post(page))
    return None
