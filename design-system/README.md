Threat Intelligence Figures is the diagram and illustration system for threat-intelligence.anth.us. It is a fork of the Machines on Machines figure system: the same rules, shapes and checks, with Threat Intelligence's own page colours, its Geist typeface and its alarm red. It covers attack paths, trust boundaries, agent and tool architectures, measured results from security research, and editorial cover illustrations.

It replaces the site's first visual language, outlined line-art pictograms on a dot grid. Those pictograms stay on the pages that animate them; new Story figures and covers are drawn in this system.

## Principles

- **Show the mechanism, not the mood.** A Threat Intelligence figure explains how an attack moves or where a control has to sit. No hooded hackers, padlocks, skulls, green code or red-eyed robots, in figures or in any other picture on the site.
- **Alarm red is a budget of one.** Most of a figure sits at medium contrast: `{ink}` labels, `{structure}` connectors, `{region}` fills. Only the one thing the reader must take away is `{focal}`, outlined in `{focal-mark}`: the compromised element, the hijacked step or the tool the attacker reaches. The path that leads to it may be drawn in `{focal-mark}`. If two things seem focal, make two figures.
- **Untrusted is not the same as compromised.** Amber (`{alert-fill}`, `{alert-mark}`) marks anything an attacker can control: a sign in the scene, a web page, an email, a tool result. Red marks what went wrong. A figure usually has some amber and one red.
- **No stark extremes.** Grounds are never pure white or pure black, and no region is inverted: by day every word is darker than the fill under it, by night lighter.
- **Stand off the page.** Every figure sits in a `{ground}` frame that differs from the page: darker by day, lighter by night. The `{inset}` panel inside matches the page.
- **Group with fills, not rules.** Systems, lanes and trust zones are flat `{region}` fills. No outline boxes and no divider rules; the focal outline is the one exception.
- **Label directly, in plain words.** Names sit beside the shape they name. Spell out every abbreviation; the reader is a defender, not necessarily a machine-learning specialist.

## Colour roles

| Role | Fill / mark / text | Means |
| --- | --- | --- |
| Focal (alarm) | `{focal}` / `{focal-mark}` / `{on-focal}` | The point of the figure, almost always the failure: the compromised node, the hijacked action, the number that matters. One per figure. |
| Untrusted (amber) | `{alert-fill}` / `{alert-mark}` / `{on-alert}` | Input or a zone an attacker can control. A trust boundary is the edge of an amber region. |
| Model | `{model-fill}` / `{model-mark}` / `{on-model}` | An AI model or agent: the thing that reads and decides. |
| Machine | `{machine-fill}` / `{machine-mark}` / `{on-machine}` | Systems, tools, data and automated steps the model can call. |
| Human | `{human-fill}` / `{human-mark}` / `{on-human}` | The user, the defender, an approval. Warm sand, kept from the site's first palette. |
| Neutral | `{inset}`, `{region}`, `{ink}`, `{ink-muted}`, `{structure}` | Everything else. Neutral is the default. |

Use at most two category tints besides the focal mark in one figure, and never let a tint be the only cue: a model tile carries the `#machine` glyph or the word "model", an untrusted tile the `#file` glyph or a word that says where it came from, a person the `#person` glyph.

`{brand}` (graphite) and `{on-brand}` are paint for illustrations only: asphalt, sign posts, a car body. They never appear in a diagram or chart.

## Type

One family, Geist, the site's own sans-serif, embedded from `fonts/Geist-Variable.ttf` (SIL OFL).

- `t-statement` (26px, 700): names and the key tile.
- `t-label` (22px, 500): everything else on a tile or axis.
- `t-detail` (19px, 500): a second line under a label.
- `t-head` (22px, 600, uppercase, tracked): group and column heads, and a sign's lettering in an illustration.
- `t-numeral` (40px, 700): step numbers.
- `t-stamp` (19px, 700, uppercase, tracked): INVENTED EXAMPLE, FORECAST, NOT DATA.

The site sets eyebrows in Geist Mono; figures do not use monospace, so heads use tracked uppercase Geist instead.

## Forms for security stories

- **Attack path:** top to bottom, from the untrusted input (amber) through the model to the action it reaches (focal). Draw the missing or required control as a dashed wall across the path, labelled.
- **Trust boundary:** an amber region for what an attacker controls, a neutral region for the system, the crossing drawn as the one red connector.
- **Layers of defence:** walls as bars across the canvas, each with its gap; the path through every gap in `{focal-mark}`.
- **Measured results:** horizontal bars on a `{region}` track that shows the whole (for example 90 runs), the finding's group headed by the focal tile and its bars in `{focal-mark}`, everything else in `{ink-muted}`. Name the source in the credit.
- **Cover illustration:** a flat side view of the place where the attack happens, with the attacker's object (a sign, a sticker, a speaker, a screen) as the single focal subject. No real brands, faces or places.

## Worked examples

- `examples/scene-to-tools`: an attack path (smart glasses).
- `examples/hijack-to-action`: measured results (road signs, DriveInject).
- `examples/sign-that-gives-orders`: a cover illustration (road signs).

Render any of them with `papyrus figures render ./examples/NAME --design-system .`; both themes must report `ok`.

## Don't

- No gradients, drop shadows, glows, textures, 3D or perspective.
- No dot-grid plates and no outlined line-art: that was the first style.
- No saturated red fills with white text on them, and no red used for anything that is not the point.
- No credit on our own figures. A figure that shows someone else's numbers says `Source: NAME.`; a picture we did not make is credited with its licence.
