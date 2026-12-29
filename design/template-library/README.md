# Champions template library

Tested page templates with one shared kit of heroes, cards, charts and slides. Built from Champ's picks over three rounds (10 and 11 December 2026), using 21st.dev components rebuilt in plain HTML, CSS and JS. The `design-director` skill starts here.

## What is here

| Path | What it is |
|---|---|
| `src/kit.css`, `src/kit.js` | The kit. No dependencies, every behaviour is opt in by class or data attribute |
| `src/pages/*.html` | Page sources. Each starts with a JSON comment: title, brand, hero, heroes, desc |
| `src/build.py` | Builds `examples/` from `src/`: inlines the kit and logos, adds the preview bar, fails on any em dash, en dash or section sign |
| `src/standalone/` | Whole pages that do not use the kit, plus `build_standalone.py`, which swaps in the logo and writes them to `examples/` |
| `src/logo/` | Transparent Champions Group and LakeB2B logos, light and reversed |
| `examples/` | Built pages. Open `index.html` for the gallery with every hero on every page |

Rebuild after any change: `python3 design/template-library/src/build.py`, and for standalone pages `python3 design/template-library/src/standalone/build_standalone.py`.

## Templates

| File | Template | Default hero | Feeds these skills |
|---|---|---|---|
| `p1.html` | Counterparty meeting prep | Beam | meeting-prep, client-call-prep, showcase-page |
| `readout-unslop.html` | Client results readout, QBR (first choice): standalone page from a full unslop pass, with a booking wall hero (one square per meeting) and purple only for results after the change that mattered | booking wall | showcase-page, visual-report-builder, campaign-visualization, b2b-growth-showcase |
| `r1.html` | Client results readout, QBR (kit version, all eight heroes) | Lift | showcase-page, visual-report-builder, campaign-visualization, b2b-growth-showcase |
| `q1.html` | Partner and reseller pitch | Radar (Confluence also fits) | showcase-page, frontend-design-pro |
| `x1.html` | Decision one-pager | Confluence | executive-one-pager |
| `d2.html` | Team showcase deck, visual (the pick) | Orbit on the cover | power-design, clf-meeting-prep |
| `d1.html` | Team showcase deck, rich (kept for reference) | | power-design |

## Heroes

Switch with `html[data-hero=...]`, a `#hero-name` hash, or the preview bar. One hero markup (`<section class="hero" data-hv>` with an `.hvis` block holding `.orbit` and `.fan`) serves all eight.

| Hero | What it shows | Data it reads |
|---|---|---|
| Beam | Grid, light cone, running beams; alive before any scroll | none |
| Lift | Beam's light plus cards that rise and spread as you scroll (`--lp`) | the `.fan` cards |
| Radar | A sweep finds icon blips one at a time; each pops a small card | `data-radar` on the hero (else the orbit items), `data-radar-center`, `data-radar-label` |
| Confluence | Tagged streams merging into one, on canvas (port of 21st.dev Data Confluence Hero) | `data-flow` on the hero: `[["ID","label"], ...]`, up to six |
| Orbit | Icons on tilted orbits that keep moving; hover stops it and opens the icon into a card; tap pins it | `data-orbit` `[{"t":"title","d":"detail","i":"icon"}]`, `data-center="figure|label"` |
| Stack | Light hero with fanned cards | the `.fan` cards |
| Dusk, Aurora | Atmospheric colour | none |

Icon keys for `i`: mail, phone, net, chart, users, userplus, building, globe, target, coin, clock, cal, shield, cart, zap, db, file, check, trend, layers, heart, flag, tag, pin, swap, home, screen, video, help, leaf. Without `i`, a keyword in the title picks one.

Write JSON in single quoted attributes and escape apostrophes as `&#39;`. An unescaped apostrophe cuts the attribute and the hero renders empty.

## Cards and sections

Flip cards (`.flip`), cards that open into a full panel (`[data-x]` with `.xmore`), morph cards (`.mc`), bento grids, sliding segment controls (`.seg`), sortable tables (`table[data-sortable]`), comparison tables with a moving highlight (`.ctab`), sticky scroll stories, timelines (`.tl`), sparkline and column charts (`K.spark`, `K.line`, `K.cols`), and a slide deck engine (`main.dk` with `section.ds`, keyboard, slide index on G).

## Sources on 21st.dev

Data Confluence Hero (automateflows), Radar Effect (Aceternity), Orbiting Circles, Expanding Icon Button, Orbit Card, Aurora Hero, Background Grid Beam, Spotlight (Aceternity), Radial Orbital Timeline, Hero Section with Cards, Tweenly Chart KPI, Spotlight Comparison Table, Flip Card, Tilt Flip Card, Radial Chart.

## Feedback

Every delivery built from this library ends with a feedback question. Answers go in `design/feedback/LOG.md`; see the `design-director` skill for how a note becomes a rule.

## The unslop results readout

`readout-unslop.html` came from running the unslop skill (github.com/heydamir/unslop, by Damir Sokolovsky, CC BY 4.0) in full on `r1.html`: audit, a five line direction, then nine passes in order (spacing, colour, icons, copy, type, layout, details, visuals, motion). The direction sits in a comment at the top of the file.

- **Moment:** the hero is the data. Each month is a column of small squares, one per meeting, against the monthly target line. Hover or tap a column for that month's figures.
- **Colour has one meaning:** purple marks only what came after the change that mattered (here, the September message). Chrome stays in warm paper neutrals; buttons are ink.
- **Second moment:** a sticky email window that changes as the story scrolls (old message, the reply that asked the real question, new message, results side by side).
- **Kept from Champ's rules where unslop differs:** cards that turn over or open, scroll reveals, rectangular 6px buttons, varied button motion.
- **To reuse it:** swap the arrays at the top of the script (`meet`, `pipe`, `rr`, `TARGET`, `FROM`) and the copy. `FROM` is the index of the first month after the change.
