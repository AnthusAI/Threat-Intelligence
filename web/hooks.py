"""Threat Intelligence on the standard Papyrus front end: the parts that are this publication's own.

Settings are in projection.json and the look is css/site-theme.css. What lives here is the page chrome (header,
masthead, footer), the line drawings that stand in for a cover, and the post page with its pictogram figure. The front page and
the index pages are Papyrus's standard front layout (pages/*.md); the theme styles it.
"""

from __future__ import annotations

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
    entry = page.entry
    desk = f"<span>{escape(_desk(entry))}</span>" if _desk(entry) else ""
    dek = f'<p class="ti-article__dek">{escape(entry.summary_text)}</p>' if entry.summary_text else ""
    figure = f'<div class="ti-article__figure ti-post__image">{_plate(entry)}</div>' if _plate(entry) else ""
    return (
        f'{page.page_actions}<article class="ti-article ti-post"><header class="ti-article__header">'
        f'<p class="ti-kicker"><a class="ti-kicker__signal" href="/">{"Article" if getattr(entry, "type", "") == "article" else "Post"}</a>{desk}<time datetime="{escape(_published(entry))}">{escape(_date_label(entry))}</time></p>'
        f'<h1 class="ti-article__headline ti-post__headline">{escape(entry.title)}</h1>{dek}</header>'
        f'{figure}<div class="ti-article__body">{article_body(page.fragment)}</div></article>'
        '<p class="ti-article__back"><a class="ti-secondary-button" href="/">Back to the feed</a></p>'
    )


def page_body(page):
    if page.kind == "item":
        return _shell(_post(page))
    return None
