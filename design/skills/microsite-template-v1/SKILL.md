---
name: microsite-template-v1
description: Builds a Champions Group list-selling microsite homepage from one site.json using microsite template v1, the "list shelf" pattern Champ approved on 18 Dec 2026 (prepackagelists.com version B). Use when refreshing any data-list microsite whose job is "find a ready-made list, then ask for a quote", when someone says "use the microsite template", "use the prepackagelists template", "do what we did for prepackagelists", or when refresh-site needs a proven page shape for a list catalog. Not for corporate group pages (use venture-story) or paid single-offer pages (use span-landing-page).
---

# Microsite template v1 (the list shelf)

One self-contained page that sells ready-made contact lists. Approved by Champ on 18 Dec 2026 as "version B" of the prepackagelists.com refresh, built for the CMO leadership deck's before and after, plus his same-day changes: a globe second fold, the request form as the fourth fold, and "Ready to launch. Built for you." positioning. Reference build: `examples/prepackagelists/`. Its output must stay byte-identical to the approved page (`tests/test_build.py` pins the hash).

This is an opt-in skin for the `refresh-site` pipeline. Run the pipeline's intake, copy and gates as usual; use this template at the build step when the site sells a catalog of lists.

## What Champ said, and what the template does about it

| His feedback (18 Dec 2026) | What the template does |
|---|---|
| "The list as boxes is a really nice idea" | Hero is a shelf: every list is a box on a plank, coloured by buyer group. Search and group chips filter it. Tapping a box opens a packing slip with the list page and the quote button. A search with no match offers "Request this audience" so it never dead-ends. |
| "Everything under the first scroll is so bad. Use 21st dev components" | Every section below the hero is built from 21st.dev structures (ids below) plus the Systra blocks: floating cluster stat, metric cards, highlight text that draws its icon. |
| "The list can be done much better" | List explorer: one expanding panel per buyer group (opens on hover on desktop, tap on phones), each list a real link, hub page link when the live site has one, then a "Not on the shelf?" strip. |
| "The drop data part really sucks... needs to be one of the CTAs for the hero" | The list check is a hero button, "Check your list first", which opens a dialog with the drop zone. It reads CSV or Excel in the browser and reports usable, blank, broken and duplicate emails, personal inboxes and column fill rates. Nothing is uploaded. The sample file is labelled as made up. |
| "The footer really needs to be improved" | Footer has three contact cards (call, write, free quote), every list by group, company links, a legal line with back to top, and a giant gradient wordmark. |
| He picked version B over A (check as its own section) | Keep the check in the hero dialog. Do not add it back as a page section. |
| "Make the second fold like one of the globes from our Champ Harbinger landing pages" | Second fold is a dotted canvas globe (no library): drag to spin, a pin per region the lists cover, arcs between pins, buttons that spin to a region, and a card with that region's list links. Pins come from `globe_pins` and must name real lists. |
| "The fourth fold should pull back to the form... if they scroll to the bottom they need to see the form" | Fourth fold is the request builder: tap lists (colour coded by group), describe the buyers, name and work email, a live "crate" of picked lists, and steps that light up as each part is filled. The shelf's packing slip has "Add to my request", and a no-match search fills the audience box. Sending opens an email to the site's address with the request filled in, beside a link to the site's own quote page. The footer's third card jumps back to it. |
| "Prepackaged... kind of sucks", then "built for you is good" | Copy says "Ready to launch. Built for you." The domain and logo keep the brand name. |

## Page order

1. Sticky navy nav: transparent logo, four intent links (Find a list, Check your list, How buying works, About), phone, "Get a free quote".
2. Hero shelf (signature moment) with search, chips, two hero actions: quote (primary) and "Check your list first" (opens the dialog).
3. Globe: the list count, the interactive globe of regions, region buttons and three metric cards.
4. List explorer (expanding panels) and the "Not on the shelf?" strip.
5. Request builder (navy band) with the three steps, the form, and two rows of list names moving in opposite directions.
6. FAQ accordion.
7. Footer as above.

## Build

```bash
python3 design/skills/microsite-template-v1/scripts/build.py <site-folder>            # writes <site-folder>/dist/index.html
python3 -m pytest -q design/skills/microsite-template-v1/tests                       # must pass before any handoff
```

`<site-folder>` holds `site.json` and the transparent logo it names. Copy the prepackagelists example and edit every field. Copy changes go in `site.json`, never in built HTML.

### site.json fields

- `base_url` (https only), `logo` (transparent PNG, white or light on dark), `brand_name`, `org_name`, `itemlist_name`, `title`, `meta_description`, optional `search_meta`.
- `theme`: `brand` (logo colour for fills), `brand_ink_light` and `brand_ink_dark` (text versions at 4.5:1 or better; use `refresh-site/scripts/logo_palette.py`), `navy`.
- `contact`: `phone`, `tel`, `email`, `quote_path`, `about_path`.
- `copy`: `eyebrow`, `h1_html` (one `<em>` for the coloured words), `subhead` (may use `{{N}}` for the list count), `search_hint`, `list_noun`, `cluster_core`, `cluster_h2`, `cluster_highlight`, `cluster_sub`, `build_h2_html`, `build_sub`, `foot_blurb`, `legal`, `wordmark`.
- `globe_pins`: 2 to 12 pins, each `name`, `lat`, `lon` and `lists` (names that exist in `groups`; the pin takes the first list's group colour). Only places the lists really cover.
- `metric_cards`: three cards. Each number must be a count of something on the page (groups, lists, regions). Never a market claim.
- `steps` (the request builder's three stages; icons: search, quote, download), `faq`, `social` (linkedin, x, facebook, pinterest), `company_links`, `hub_line`.
- `groups`: 2 to 6 buyer groups, each with `id`, `name`, `short`, `who`, `icon` (monitor, globe, cross, briefcase, pin, lines), `color`, `hub` (`[label, path]` or `null`) and `lists` (`[name, path, search keywords]`). Every list and hub comes from the live site's navigation. Never invent a list.

### What the build stops on

Unfilled tokens, a globe pin naming a list that is not in `groups`, an em dash, en dash or section sign anywhere in the output, an http link, a missing logo, an unknown icon, fewer than 2 or more than 6 groups.

## House rules carried by the template

Full width with no dead margins. Rectangular CTAs, labels not bold. Varied button effects (arrow slide on primary, underline sweep on line buttons, icon lift on the ghost button). Logo transparent, never in a white box. No short rule before eyebrows. No dashes, no section signs. Light and dark themes. Every list a real `<a href>` and a JSON-LD ItemList so AI crawlers get the catalog from raw HTML. No invented stats, clients or results.

## 21st.dev structures used

file-upload-dropzone 47864 (check dialog), how-it-works timeline 19863 (now the builder's steps), watermelon bento 01 51734 (group cards idea), accordion 45610, cta-with-text-marquee 8388, expanding cards 7840 (list explorer), beam wordmark footer 35251, giant wordmark footers 51518 and 54294. Pull fresh code with the 21st connector only when changing a section's structure; the template already carries the adapted markup.

## Gates (still required, in refresh-site order)

Build and tests, `no-ai-slop` lint on the visible copy, `agent_audit.py`, `click_depth.py`, `visual-verify` at 390 and 1440 in both themes (measure `scrollWidth` at a 390 viewport; the chips row and the marquee scroll inside their own boxes by design), then the `ten-out-of-ten` scorecard. Known to-dos: the request form sends by email until engineers wire it to the site's quote endpoint; the Excel reader library loads with `defer` on first view; lazy-load it on the first file drop for a faster first paint.

## Rollout rules

- Applying this template to another live microsite needs Champ's OK for that site. Build the preview, show before and after, and wait.
- Nothing deploys without his yes. Deploys go on Cloudflare (see `ship-page`).
- After each use, ask him for critique and log it in `design-director`'s feedback log, then update this skill and bump the template version (v2) rather than editing v1 in place once another site depends on it.

## Third-party data

`scripts/land.json` holds land points sampled from the `global-land-mask` Python package (MIT licence; NOAA GLOBE 1 km land mask, public domain).
