# The public site is a static projection

`threat-intelligence.anth.us` serves the standard Papyrus front end: pages are written to the S3 projection bucket by the CMS backend (`backend.publication` in `papyrus.config.ts`, `staticDir: "web"`) and served by CloudFront distribution `E20NJAIXZ1WKWD` (stack `papyrus-edge-threat-intelligence`). The newsroom is unchanged: `/newsroom`, `/api/*`, `/_next/*` and `/cyclotron` go to this app on Amplify SSR (`main.d12wnrx15qbcc2.amplifyapp.com`). The staging host `threat-intelligence-staging.anth.us` is still plain Amplify SSR (drafts).

## What the site owns

- `web/projection.json`: settings. Stories are addressed by id (`urls.storyAddress: "id"`): an `article` is at `/articles/<id>/<slug>/` and a `post` at `/posts/<id>/<slug>/`, where the id selects the page and the slug only decorates it. The six topics (`AI`, `AWS`, `Azure`, `Gaming`, `Mission`, `Newsroom`) are the Stories' stored sections and show as the section label on cards; they no longer have listing pages. Before 2026-12-21 Stories lived at `/<section>/<slug>/` (the Newsroom section at `/inside-the-newsroom/`); each of the 18 articles then published keeps its old page, recorded once with `papyrus system content record-pre-switch-addresses`.
- `web/css/site-theme.css`: the look, from the Threat Intelligence design system: Anton and IBM Plex Sans, red, white and black, square corners, every picture 16:9 and whole; light, dark, system.
- `web/pages/home.md`, `articles.md`, `posts.md`: the front page and the index pages, composed with Papyrus's standard front layout (`::include{kind="top"}` and `layout="front"`).
- `web/hooks.py`: the name down the left edge, the section links, the brand card, Check now, the picture (`card_picture`) and label (`card_kicker`) of a card, footer and story page.
- `web/plates.py`: the flat plate of each story with no stored cover (keyed by slug), and the publication's own plate for a story with neither. A stored cover always wins; make covers 16:9.
- Check now on a story page is lifted from its text: each paragraph that starts "What to check now:", then the list under a closing heading that starts "Checks to run". The Markdown copy keeps them in place. On the front page it is the `checks` list in a story's front matter (the first ranked article that has one, up to three), else `FRONT_PAGE_CHECKS` in `web/hooks.py`.
- `tests/test_reader_hooks.py` checks those rules: `python -m unittest tests/test_reader_hooks.py`, with a Python that has papyrus-newsroom installed.
- Editorial values (title, description, date, aliases) are item front matter in the CMS. `bin/front_matter_migration.py` wrote them from the legacy headline and deck columns on 2026-10-21 (columns kept, so the Amplify reader still renders).

## URL shapes

Posts moved from `/posts/<slug>` to `/<section>/<slug>/`. Each old `/posts/<slug>` and `/articles/<slug>` (with and without the trailing slash) is a 301 through the redirects key-value store (an alias on each item). `/settings` redirects to `/`; `/icon.png` and `/icon-light.png` redirect to `/assets/`.

## Dropped on purpose

The in-page Log in button no longer starts the Cognito flow on the public pages: it links to `/newsroom`. The `/settings` page is gone (the theme switch is in the footer). The masthead and its web are gone (2026-12-22): the name stands down the left edge. Relative times ("3d ago") became dates.

## Operations

`papyrus ops content project --all` re-renders the site (the backend deploy does this itself). One `/*` invalidation per full render.

## Rollback

The Amplify app still serves the old public pages at `/` and `/posts/<slug>` (items keep their legacy columns). Update `papyrus-edge-threat-intelligence` with `infra/edge/threat-intelligence-amplify-origin.yaml` (the template as deployed before the cutover; give it `CertificateArn` and leave the other parameters out), read the change set (expect Modify on `CmsMainDistribution`, removal of the site function and OAC), execute it, then invalidate `/*` on `E20NJAIXZ1WKWD`. Aliases, certificate and DNS never moved.
