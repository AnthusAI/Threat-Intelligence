"""Threat Intelligence on the standard Papyrus front end: the parts that are this publication's own.

Settings are in projection.json and the look is css/site-theme.css. What lives here is the page chrome (the name down the left edge, the section links,
the brand card, the footer), the plates that stand in for a cover, Check now, and the article and post page. The front page and the index pages are
Papyrus's standard front layout (pages/*.md), which this site shares with Machines on Machines; the theme styles it.
"""

from __future__ import annotations

import re
from datetime import datetime
from html import escape

from papyrus_content.projection.standard.fragments import article_body

from plates import PLATES, PUBLICATION_PLATE

NAME = "Threat Intelligence"
TAGLINE = "Practical advice for staying secure as the threat landscape shifts."
THEME_STORAGE_KEY = "anthus-threat-intelligence-theme"
AI_AUTHORSHIP_DISCLOSURE = "Researched and written by AI for Anthus AI Solutions."
CONTACT_ADDRESS = "https://anth.us/engage"

# What each page depends on: every page reads every Story, so a Story in any topic refreshes the front page and listings.
DEPENDS_ON = None

PRE_PAINT_THEME_SCRIPT = (
    "(function(){try{var s=window.localStorage.getItem(%r);"
    "document.documentElement.setAttribute('data-theme',s==='light'||s==='dark'||s==='system'?s:'system');}"
    "catch(e){document.documentElement.setAttribute('data-theme','system');}})();" % THEME_STORAGE_KEY
)

LOGO = '<span class="ti-logo"><span>Threat</span><span>Intelligence</span></span>'
STACKED_LOGO = '<span class="ti-logo-stack"><span>Threat</span><span>Intelligence</span></span>'
SITE_ICON = '<span aria-hidden="true" class="ti-site-icon"><span>T</span><span>I</span></span>'

# Check now on the front page. A Story's own `checks` list in its front matter wins; until one has it, these stand, while the Story they come from is published.
FRONT_PAGE_CHECKS_STORY = "the-balance-of-power-is-shifting"
FRONT_PAGE_CHECKS = (
    "Find the controls whose real justification is that attackers give up.",
    "Sort your controls honestly. Which ones reduce nuisance, and which can survive a capable adversary?",
    "Reread every threat model that says \u201conly a nation-state could do this\u201d and ask which part still requires one.",
)
FRONT_PAGE_CHECKS_LIMIT = 3

THEME_ICONS = {
    "system": '<svg aria-hidden="true" fill="none" height="16" stroke="currentColor" stroke-width="1.5" viewBox="0 0 16 16" width="16"><rect height="9" rx="1.5" width="12" x="2" y="2.5"/><path d="M5.5 14h5M8 11.5V14" stroke-linecap="round"/></svg>',
    "light": '<svg aria-hidden="true" fill="none" height="16" stroke="currentColor" stroke-linecap="round" stroke-width="1.5" viewBox="0 0 16 16" width="16"><circle cx="8" cy="8" r="3"/><path d="M8 1.5v1.5M8 13v1.5M1.5 8H3M13 8h1.5M3.4 3.4l1 1M11.6 11.6l1 1M3.4 12.6l1-1M11.6 4.4l1-1"/></svg>',
    "dark": '<svg aria-hidden="true" fill="none" height="16" stroke="currentColor" stroke-linejoin="round" stroke-width="1.5" viewBox="0 0 16 16" width="16"><path d="M13.5 9.6A5.75 5.75 0 0 1 6.4 2.5a5.75 5.75 0 1 0 7.1 7.1Z"/></svg>',
}


def _full_date(stamp) -> str:
    try:
        day = datetime.fromisoformat(str(stamp or "")[:10])
    except ValueError:
        return ""
    return f"{day.day} {day.strftime('%B')} {day.year}"


def _published(entry) -> str:
    return entry.summary.published_at or entry.date


SECTION_LABELS = {
    "about-us": "About Us",
    "agents": "Agents",
    "ai": "AI",
    "aws": "AWS",
    "cloud-access": "Cloud & Access",
    "gaming": "Gaming",
    "incidents-research": "Incidents & Research",
    "models-data": "Models & Data",
    "physical-ai": "Physical AI",
}


def _section_name(topic: str) -> str:
    """A stored section as readers see it. The newsroom can add a section at any time, so one with no label of its own is named from its stored form."""
    return SECTION_LABELS.get(topic) or topic.replace("-", " ").title()


def _section_label(entry) -> str:
    """The topic the Story is about. Pages live under their type, so the topic is the stored section, not the page group."""
    return _section_name(entry.topic or "")


def _plate(entry) -> str:
    return PLATES.get(entry.slug, "")


# ---------------------------------------------------------------------------------------------------- chrome

def _theme_switch() -> str:
    buttons = "".join(
        f'<button aria-label="{label} theme" aria-pressed="false" class="ti-theme-switch__button" data-theme-choice="{value}" title="{label} theme" type="button">{THEME_ICONS[value]}</button>'
        for value, label in (("system", "System"), ("light", "Light"), ("dark", "Dark"))
    )
    return f'<div aria-label="Theme" class="ti-theme-switch" role="group">{buttons}</div>'


def _front_page_sections(page) -> list[str]:
    """The sections with a place of their own on the front page, in its order. The Story in the lead is not shown again under its section."""
    articles = page.ranked([entry for entry in page.entries if entry.type == "article" and entry.url])
    return list(dict.fromkeys(entry.topic for entry in articles[1:] if entry.topic))


def _header(page) -> str:
    """The top of every page: the name down the left edge, which a narrow window replaces with the logo above the section links, and the links themselves."""
    links = "".join(
        f'<li><a href="/#section-{escape(topic)}">{escape(_section_name(topic))}</a></li>' for topic in _front_page_sections(page)
    )
    sections = f'<nav aria-label="Sections" class="ti-section-links"><ul>{links}</ul></nav>' if links else ""
    return (
        f'<header class="ti-header"><div class="ti-spine"><a aria-label="{NAME}, home" class="ti-spine__home" href="/">{SITE_ICON}</a>'
        f'<span aria-hidden="true" class="ti-spine__name">{LOGO}</span></div>'
        f'<a aria-label="{NAME}, home" class="ti-narrow-logo" href="/">{LOGO}</a>{sections}</header>'
    )


def _footer_inner(page) -> str:
    listed_types = {entry.type for entry in page.entries if entry.url}
    indexes = "".join(f'<li><a href="/{base}/">{label}</a></li>' for kind, base, label in (("article", "articles", "Articles"), ("post", "posts", "Posts")) if kind in listed_types)
    return (
        '<div class="ti-site-footer"><div class="ti-site-footer__about">'
        f'<a aria-label="{NAME}, home" class="ti-site-footer__brand" href="/">{LOGO}</a>'
        f'<p>{escape(TAGLINE)} Published by Anthus AI Solutions. {escape(AI_AUTHORSHIP_DISCLOSURE)}</p></div>'
        f'<div class="ti-site-footer__controls"><nav aria-label="Footer"><ul class="ti-site-footer__links">{indexes}'
        '<li><a href="/feed.xml">RSS feed</a></li>'
        f'<li><a href="{CONTACT_ADDRESS}">Contact and corrections</a></li><li><a href="/newsroom">Log in</a></li>'
        '<li><a href="https://anth.us/privacy/">Privacy</a></li><li><a href="#cookie-settings">Cookie settings</a></li>'
        f'</ul></nav>{_theme_switch()}</div></div>'
    )


def _shell(page, main: str) -> str:
    return (
        f'<a class="markus-skip-link" href="#main">Skip to main content</a>{_header(page)}'
        f'<main id="main">{main}</main><footer class="markus-site-footer">{_footer_inner(page)}</footer>'
    )


def head_extra(page) -> str:
    return f"<script>{PRE_PAINT_THEME_SCRIPT}</script>"


def body_class(page) -> str:
    return "ti-site ti-front-page" if getattr(page, "custom_id", None) == "home" or page.path == "/" else "ti-site"


# ---------------------------------------------------------------------------------------------------- pages

def card_picture(entry, page) -> str:
    """The picture of a Story with no stored cover: its plate, or the publication's own."""
    return _plate(entry) or PUBLICATION_PLATE


def card_kicker(entry, page) -> str:
    return _section_label(entry)


def _check_now(items, source: str = "") -> str:
    """The red box of things to do. ``items`` are markup."""
    if not items:
        return ""
    rows = "".join(f"<li>{item}</li>" for item in items)
    return f'<section aria-labelledby="ti-check-now" class="ti-check-now"><h2 id="ti-check-now">Check now</h2><ul>{rows}</ul>{source}</section>'


def _front_page_checks(page) -> str:
    articles = page.ranked([entry for entry in page.entries if entry.type == "article" and entry.url])
    for entry in articles:
        declared = entry.data.get("checks")
        if isinstance(declared, (list, tuple)) and declared:
            return _check_now_from(entry, declared)
    source = next((entry for entry in articles if entry.slug == FRONT_PAGE_CHECKS_STORY), None)
    return _check_now_from(source, FRONT_PAGE_CHECKS) if source else ""


def _check_now_from(entry, checks) -> str:
    link = f'<p class="ti-check-now__source">From <a href="{escape(entry.url)}">{escape(entry.title)}</a></p>'
    return _check_now([escape(str(check)) for check in checks[:FRONT_PAGE_CHECKS_LIMIT]], link)


def _front_page_side(page) -> str:
    """Beside the lead: the brand card in the top right corner, what the site is for, and Check now."""
    return f'<div class="ti-side"><a aria-label="{NAME}, home" class="ti-brand-card" href="/">{STACKED_LOGO}</a><p class="ti-purpose">{escape(TAGLINE)}</p>{_front_page_checks(page)}</div>'


def _page_title(title: str, dek: str) -> str:
    """An index page's name. The front page's is there for assistive technology only, since the brand card and the name down the edge show it."""
    if not title:
        return f'<h1 class="ti-visually-hidden">{NAME}</h1>'
    line = f"<p>{escape(dek)}</p>" if dek else ""
    return f'<header class="ti-page-title"><h1>{escape(title)}</h1>{line}</header>'


def block(name, attributes, page) -> str:
    if name == "ti-page-title":
        return _page_title(attributes.get("title", ""), attributes.get("dek", ""))
    if name == "ti-side":
        return _front_page_side(page)
    return ""


def masthead(page) -> str:
    return _header(page)


def footer(page) -> str:
    return _footer_inner(page)


OPENING_PICTURE = re.compile(r'^(\s*(?:<style>.*?</style>\s*)*)(<figure class="papyrus-image\b.*?</figure>)', re.S)
CHECK_PARAGRAPH = re.compile(r"<p>(?:<strong>)?What to check now:\s*(?:</strong>)?\s*(.*?)</p>\s*", re.S)
CLOSING_CHECKS = re.compile(r'<h2 id="checks-to-run[^"]*">[^<]*</h2>\s*<ul>((?:(?!<ul|<ol).)*?)</ul>\s*', re.S)
LIST_ENTRY = re.compile(r"<li>(.*?)</li>", re.S)
FIRST_SENTENCE = re.compile(r"^([^<]{20,}?[.?!])\s+(?=[A-Z<])")
LONG_HEADLINE_CHARACTERS = 48


def _split_opening_picture(body: str) -> tuple[str, str]:
    """The picture a Story's text starts with, and the text without it."""
    found = OPENING_PICTURE.match(body)
    if found is None:
        return "", body
    picture = found.group(2).replace('loading="lazy"', 'loading="eager"').replace("(max-width: 48rem) 100vw, 48rem", "(max-width: 67.5rem) 100vw, 66vw")
    return picture, found.group(1) + body[found.end():]


def _check_item(text: str) -> str:
    """One check: the first letter is a capital, since the words before it are gone, and the first sentence is what to do."""
    text = text.strip()
    text = text[:1].upper() + text[1:]
    sentence = FIRST_SENTENCE.match(text)
    return f"<strong>{sentence.group(1)}</strong> {text[sentence.end():]}" if sentence else text if text.startswith("<strong>") else f"<strong>{text}</strong>"


def _split_checks(body: str) -> tuple[list[str], str]:
    """The checks a Story asks its reader to run, and the text without them: its "What to check now:" paragraphs, then the list under a closing "Checks to run" heading."""
    checks = CHECK_PARAGRAPH.findall(body)
    body = CHECK_PARAGRAPH.sub("", body)
    closing = CLOSING_CHECKS.search(body)
    if closing is not None:
        checks += LIST_ENTRY.findall(closing.group(1))
        body = body[:closing.start()] + body[closing.end():]
    return [_check_item(check) for check in checks], body


def _opening_picture(entry, picture_from_text: str) -> str:
    if picture_from_text:
        return picture_from_text
    image = _root_absolute_picture_path(entry.image)
    if not image:
        return _plate(entry) or PUBLICATION_PLATE
    if not entry.image_dark:
        return f'<img alt="" src="{escape(image)}"/>'
    dark = _root_absolute_picture_path(entry.image_dark)
    return f'<img alt="" class="ti-only-light" src="{escape(image)}"/><img alt="" class="ti-only-dark" src="{escape(dark)}"/>'


def _updated_line(papyrus_markup: str) -> str:
    """When the Story last changed, in the site's date format. Papyrus writes this date in the language's own long form, whatever format it is asked for."""
    stamp = re.search(r'datetime="([^"]+)"', papyrus_markup or "")
    return f'Updated <time datetime="{stamp.group(1)}">{escape(_full_date(stamp.group(1)))}</time>.' if stamp else ""


def _post(page) -> str:
    """An article or post: the headline beside the whole picture, then the text with Check now and the related Stories and References in the third column,
    and under the text its concepts, references and public revision history."""
    entry = page.entry
    section = _section_label(entry)
    kicker = (
        f'<a href="/#section-{escape(entry.topic)}">{escape(section)}</a>' if section and entry.topic in _front_page_sections(page)
        else escape(section or ("Article" if entry.type == "article" else "Post"))
    )
    dek = f'<p class="ti-opening__dek">{escape(entry.summary_text)}</p>' if entry.summary_text else ""
    authors = " and ".join(entry.authors) or "Anthus AI Solutions"
    published = _published(entry)
    long_headline = " ti-opening__headline--long" if len(entry.title) > LONG_HEADLINE_CHARACTERS else ""
    picture, body = _split_opening_picture(article_body(page.fragment))
    checks, body = _split_checks(body)
    text, references = _split_references(body)
    after_text = f'{_concepts(page)}{references}{page.story_spime(mode="detailed")}'
    rail = _check_now(checks) + _related_rail(page)
    return (
        '<article class="ti-article"><header class="ti-opening"><div class="ti-opening__words">'
        f'<p class="ti-opening__section">{kicker}</p><h1 class="ti-opening__headline{long_headline}">{escape(entry.title)}</h1>{dek}'
        f'<p class="ti-opening__meta">{escape(authors)}. <time datetime="{escape(published)}">{escape(_full_date(published))}</time>. {_updated_line(page.story_updated_date())}</p>'
        f'<p class="ti-opening__disclosure">{escape(AI_AUTHORSHIP_DISCLOSURE)}</p></div>'
        f'<div class="ti-opening__picture">{_opening_picture(entry, picture)}</div></header>'
        f'<div class="ti-article__columns">{page.page_actions}<div class="ti-article__body">{text}</div>'
        + (f'<div class="ti-article__rail">{rail}</div>' if rail else "")
        + (f'<div class="ti-article__after">{after_text}</div>' if after_text else "")
        + "</div></article>"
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


def _split_references(body: str) -> tuple[str, str]:
    """The text, and the References list with its heading, which stands after the text and its concepts."""
    references = REFERENCES_HEADING_AND_LIST.search(body)
    return (body, "") if references is None else (body[:references.start()], body[references.start():])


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
    return f'<span aria-hidden="true" class="ti-related-story__picture">{PLATES.get(slug_from_address, PUBLICATION_PLATE)}</span>'


def _related_story_card(story) -> str:
    summary = f'<span class="ti-related-story__summary">{escape(story["summary"])}</span>' if story.get("summary") else ""
    date = _full_date(story.get("date"))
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


def page_body(page):
    if page.kind == "item":
        return _shell(page, _post(page))
    return None


STORED_SECTION_HEADING = re.compile(r'(<h2 class="papyrus-group-title">)([a-z0-9]+(?:-[a-z0-9]+)*)(</h2>)')


def page_finish(html_text: str, page) -> str:
    """Papyrus heads each section of a listing with its stored form; readers see its name."""
    return STORED_SECTION_HEADING.sub(lambda heading: heading.group(1) + escape(_section_name(heading.group(2))) + heading.group(3), html_text)
