# Champions template library

Tested page templates with one shared kit of heroes, cards, charts and slides. Built from Champ's picks over three rounds (10 and 11 December 2026) and redrawn on 30 December 2026 to clear his 21 signs of AI slop, using 21st.dev components rebuilt in plain HTML, CSS and JS. The `design-director` skill starts here.

## What is here

| Path | What it is |
|---|---|
| `src/kit.css`, `src/kit.js` | The kit. No dependencies, every behaviour is opt in by class or data attribute |
| `src/pages/*.html` | Page sources. Each starts with a JSON comment: title, brand, hero, heroes, desc |
| `src/build.py` | Builds `examples/` from `src/`: inlines the kit and logos, adds the preview bar, fails on any em dash, en dash or section sign |
| `src/logo/` | Transparent Champions Group and LakeB2B logos, light and reversed |
| `examples/` | Built pages. Open `index.html` for the gallery with every hero on every page |

Rebuild after any change: `python3 design/template-library/src/build.py`.

## Templates

| File | Template | Default hero | Feeds these skills |
|---|---|---|---|
| `p1.html` | Counterparty meeting prep | Beam | meeting-prep, client-call-prep, showcase-page |
| `r1.html` | Client results readout, QBR | Lift | showcase-page, visual-report-builder, campaign-visualization, b2b-growth-showcase |
| `q1.html` | Partner and reseller pitch | Radar (Confluence also fits) | showcase-page, frontend-design-pro |
| `x1.html` | Decision one-pager | Confluence | executive-one-pager |
| `d2.html` | Team showcase deck, visual (the pick) | Orbit on the cover | power-design, clf-meeting-prep |
| `d1.html` | Team showcase deck, rich (kept for reference) | | power-design |

## Heroes

Switch with `html[data-hero=...]`, a `#hero-name` hash, or the preview bar. One hero markup (`<section class="hero" data-hv>` with an `.hvis` block holding `.orbit` and `.fan`) serves all eight.

| Hero | What it shows | Data it reads |
|---|---|---|
| Beam | Ruled grid, one solid wedge of brand colour and a short solid dash that runs along a rule | none |
| Lift | Ruled grid plus cards that rise and spread as you scroll (`--lp`) | the `.fan` cards |
| Radar | A solid hand and one flat slice find icon blips one at a time; each pops a small card | `data-radar` on the hero (else the orbit items), `data-radar-center`, `data-radar-label` |
| Confluence | A transit map: each source is one solid, named line, and the lines join into one trunk (idea from 21st.dev Data Confluence Hero, drawn flat in SVG) | `data-flow` on the hero: `[["ID","label"], ...]`, up to six |
| Orbit | Icons on tilted orbits that keep moving; hover stops it and opens the icon into a card; tap pins it | `data-orbit` `[{"t":"title","d":"detail","i":"icon"}]`, `data-center="figure|label"` |
| Stack | Light hero with fanned cards | the `.fan` cards |
| Dusk | Flat dark field, solid horizon bands and a half disc | none |
| Aurora | Three solid discs that drift at the edges | none |

Icon keys for `i`: mail, phone, net, chart, users, userplus, building, globe, target, coin, clock, cal, shield, cart, zap, db, file, check, trend, layers, heart, flag, tag, pin, swap, home, screen, video, help, leaf. Without `i`, a keyword in the title picks one.

Write JSON in single quoted attributes and escape apostrophes as `&#39;`. An unescaped apostrophe cuts the attribute and the hero renders empty.

## The 21 signs

Every page here passes `python3 .proof/proof.py check design/template-library/src design/template-library/examples`. `build.py` runs that check after every build and stops on a finding. Keep it that way: flat colour, solid line, white or true grey behind the content, no glow, no blur, nothing scattered by code. The list and the way out for each sign are in `design/skills/design-director/references/ai-slop-signs.md`. The sample company names were taken out too, so put a real name in or leave the plain description.

## Cards and sections

Flip cards (`.flip`), cards that open into a full panel (`[data-x]` with `.xmore`), morph cards (`.mc`), a full width lead with ruled rows (`.lead-row`, `.ruled`), solid cards for dark bands (`.slab`), sliding segment controls (`.seg`), sortable tables (`table[data-sortable]`), comparison tables with a moving highlight (`.ctab`), sticky scroll stories, timelines (`.tl`), sparkline and column charts (`K.spark`, `K.line`, `K.cols`), and a slide deck engine (`main.dk` with `section.ds`, keyboard, slide index on G).

## Sources on 21st.dev

Data Confluence Hero (automateflows), Radar Effect (Aceternity), Orbiting Circles, Expanding Icon Button, Orbit Card, Aurora Hero, Background Grid Beam, Spotlight (Aceternity), Radial Orbital Timeline, Hero Section with Cards, Tweenly Chart KPI, Spotlight Comparison Table, Flip Card, Tilt Flip Card, Radial Chart.

## Feedback

Every delivery built from this library ends with a feedback question. Answers go in `design/feedback/LOG.md`; see the `design-director` skill for how a note becomes a rule.
