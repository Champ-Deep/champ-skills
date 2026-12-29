---
name: "scroll-journey-kit"
description: "Builds landing pages that feel alive: solid-horizon opening scrolling into an interactive hero, scroll scenes, interactive sections and a broad MicroKit micro-interaction set via LakeKit."
---

# Scroll Journey Kit

Absolute no-nos: Champ's 21 signs of AI slop, in `design/skills/design-director/references/ai-slop-signs.md`. That list beats anything below, including named styles and references.

Pages that only fade in on scroll and highlight one button read as flat. This skill is the default motion layer for every LakeB2B landing page: a scroll journey (opening scene that scrubs into the interactive hero), interactive sections, and a wide set of micro-interactions. It was proven on the Living Data Globe page (Oct 2026), where a horizon rises into a WebGL globe the visitor can hover, pin and filter, then scrolls on into content sections.

For a landing page about a place or experience (Champions Club yachts, Champions Island, the Ranch, a retreat, a cruise), load `film-journey-page` instead. It holds the approved film journey template: a scroll-driven film or depth-glide hero, die-cut postcards, a painted postcard board, a ticket that is the enquiry form and a sticker footer.

Source of the micro-interactions: MicroKit (github.com/henriquegpb/microkit, microkit.co, MIT, 49 shadcn registry items). Deep's note that triggered this skill: "the scroll effects, the beautiful interactive sections, ideally even more micro interactions and not just the one you use to highlight a button." Use a broad set, not one.

The working kit is in the Celsus vault at `Other/Skills/lakekit/`: `lakekit.css`, `lakekit.js`, `lakekit-demo.html` (every effect on one page), `README.md`, and `LakeB2B_Living_Data_Globe_reference.html` (the full pinned journey into a WebGL globe). Copy `lakekit.css` and `lakekit.js` into the page; do not retype them. When the vault is not mounted, build the same attributes from the table below and the rules in this file.


**House rules (Champ).** Before building, load `design-director` and apply its house rules: full width with no dead margins, rectangular CTAs with labels that are not bold, varied button effects (never one magnetic effect on every button), transparent logos with no white box, no short rule before an eyebrow, zero em or en dashes and no section signs, expandable or flippable cards, mobile first, 21st.dev components and MicroKit interactions, the live signature blocks (`executive-one-pager/references/systra-blocks.md`) where the page has sourced figures, and pages hosted on Cloudflare.

**Design references (Champ).** Before you pick a hero, effect, component, library or style, open the Design Reference Library in Notion (search for that title, it sits under Mission Control). Read its house rules, query its "Design references" database by product, type and Champ's verdict, and check "Code reuse" before you copy anything. If you cannot open it, use the `design-director` house rules and say the library was not checked.

## Workflow

1. **Plan the journey before layout.** Pick the scenes: (1) opening, (2) the hero object the visitor can interact with (globe, map, product, dashboard, calculator), (3) content sections, (4) finale. Name the interactive thing in scene 2. A page with no interactive scene still gets scene 1 plus interactive sections.
2. **Install the kit.** Head probe first in `<head>` (sets `jr` and `rv-on`), `lakekit.css` after the page CSS, then the flat overrides below, `lakekit.js` before `</body>`. GSAP 3.12.5 and ScrollTrigger from cdnjs with SRI only when a pinned journey is used.
3. **Build scene 1.** `.lk-journey > .lk-stage > .lk-horizon + .lk-title + .lk-next`. The horizon is three solid rings around the edge of the hero object (a band of brand purple, a thinner lavender band, a 3px white line), each in one flat colour. No haze, no blend modes and no blur filters. Headline words arrive one by one with a blur-to-sharp.
4. **Scrub into scene 2.** Read `--p` (0 to 1) in CSS or the `lk:progress` event in JS. Move the hero object from the centre of the stage to its resting place, fade the horizon out, bring the copy in. Hover, pin, drag and filter logic stays live the moment the object lands. The entrance finishes when p passes about 0.6, then the page unpins.
5. **Add content sections.** Split `h2`, `.rv` blocks with `--d` stagger, `data-mk="spot"` on cards and steps, `data-mk-count` on figures, `data-mk-slide` on any chip or tab row, `data-rail` on each section, `body[data-mk-progress]`. Add one section that deepens the hero object (industry lanes, market table, case proof).
6. **Assign micro-interactions across the whole page.** Use the table below. Different elements get different effects; never the same effect on every button.
7. **Fallbacks and checks.** Run the checks at the end of this file.

## Attributes (LakeKit)

| Attribute | Effect | Use on |
|---|---|---|
| `data-mk="magnetic"` | leans toward the pointer | primary CTA |
| `data-mk="glow"` | one flat colour fills the button from under the pointer | secondary or ghost button |
| `data-mk="shine"` | a solid line draws along the foot of the button | tertiary button, request actions |
| `data-mk="swap"` | letters roll up one by one (text only) | nav links, text links |
| `data-mk="underline"` | solid underline grows | inline links |
| `data-mk="spot"` | flat tint plus solid gold top rail | cards, steps, lanes |
| `data-mk="tilt"` | card leans toward the pointer | feature cards (not on `.rv` elements) |
| `data-mk="aura"` | switched off (it was a soft light that followed the pointer) | nothing; leave it out of new pages |
| `data-mk-slide` | one pill glides to the active child | chip rows, tabs |
| `data-rail="Label"` | side nav on a solid panel, sliding solid bar, scroll spy | each major section with an id, desktop 1280 and up |
| `body[data-mk-progress]` | page progress bar | body |
| `data-mk="split"` | headline words rise from a mask | h2 (drop `.rv` on the same element) |
| `.rv` or `data-mk="reveal"` | fade and rise, `--d` stagger | any block |
| `data-mk-count` | number counts up, exact text restored | stats |
| `data-mk-journey` | pinned scene, sets `--p`, fires `lk:progress` | `.lk-journey` |

### Flat overrides (paste after `lakekit.css`)

The vault copy of `lakekit.css` was written before the 21 signs and still draws blurred lights, glass and purple haze. Paste this block straight after it, so that every effect is flat colour and solid line. `signature-hero/reference/LakeB2B_Living_Data_Globe_cobe.html` already carries the same styles.

```css
/* horizon: three solid rings, no haze and no screen blending */
.lk-horizon{mix-blend-mode:normal}
.lk-horizon .arc{--k:1;background:none;width:calc(var(--hr,105vw)*2*var(--k));height:calc(var(--hr,105vw)*2*var(--k));left:calc(var(--hr,105vw)*-1*var(--k));top:calc(var(--hr,105vw)*-1*var(--k))}
.lk-horizon .a-p{--k:1.06;background:none;border:calc(var(--hr,105vw)*.042) solid #6D08BE}
.lk-horizon .a-l{--k:1.02;background:none;border:calc(var(--hr,105vw)*.016) solid #7A76DA}
.lk-horizon .a-w{--k:1.005;background:none;border:3px solid #fff}
.lk-title h1 b{text-shadow:none}
/* glow: one flat colour fills the button from under the pointer */
.mk-g{display:none}
.mk-g.a{display:block;left:var(--glow-x);top:50%;bottom:auto;width:230%;height:auto;aspect-ratio:1;border-radius:50%;filter:none;opacity:1;background:var(--mk-fill,#4B46B8);transform:translate(-50%,-50%) scale(0);transition:transform .5s var(--mk-ease)}
[data-mk~="glow"]:hover .mk-g.a,[data-mk~="glow"]:focus-visible .mk-g.a{opacity:1;transform:translate(-50%,-50%) scale(1)}
@media (hover:none){.mk-g.a{display:none}}
/* shine: a solid line draws along the foot */
[data-mk~="shine"]::after{inset:auto 0 0 0;height:2px;padding:0;opacity:1;-webkit-mask:none;mask:none;animation:none!important;background:var(--mk-accent);transform:scaleX(0);transform-origin:left center;transition:transform .45s var(--mk-ease)}
[data-mk~="shine"]:hover::after,[data-mk~="shine"]:focus-visible::after{transform:none}
/* underline, spot, rail, progress, aura */
[data-mk~="underline"]{background-image:linear-gradient(var(--mk-accent),var(--mk-accent))}
[data-mk~="spot"]::before{background:color-mix(in srgb,var(--mk-accent2) 16%,transparent)}
[data-mk~="spot"]::after{background:var(--mk-accent)}
.mk-rail{background:#01124C;-webkit-backdrop-filter:none;backdrop-filter:none}
.mk-rail-bar,.mk-rail a.cur i{box-shadow:none}
.mk-progress{background:var(--mk-accent)}
[data-mk~="aura"]::before{display:none}
```

## MicroKit catalog, grouped by job

Reach past the ported set when the element calls for it. In React: `npx shadcn@latest add @microkit/<name>`. In single-file HTML: port the CSS recipe and recolour orange to gold #FFB703 and blue to lavender #7A76DA. Items named glow, neon, aurora, blur or gradient ship with the look we ban: take the movement, then draw it in one flat colour.
- Pointer: cursor-edge-glow-button, cursor-follow-share-button, whats-new-glow-button, staggered-letter-glow-button, magnetic-fill-button
- Fill and wipe: yellow-fill-preview-button, orange-circle-fill-button, circle-surface-button, inset-circle-button, outline-wipe-button, expanding-newsletter-button, expanding-contact-button, talk-arrow-reveal-button
- Arrow and icon swaps: icon-swap-button, sliding-send-button, get-started-circle-swap, see-more-swap-button, next-reveal-button, next-dot-fill-button, projects-arrow-button, preview-browser-button, sliding-arrow-label, pricing-slide-link, read-more-swap, contact-reveal-button, white-contact-orbit-button, glow-arrow-button
- Text swaps and underlines: staggered-letter-text-swap, project-text-swap-button, view-more-text-swap, gradient-underline-button, contact-underline-button
- Rim and line: subscribe-shine-button, neon-invert-button (flat fill, no neon), floating-newsletter-button
- Navigation: spotlight-indicator, sliding-underline-tabs, sliding-content-tabs, expanding-icon-tabs, blur-glide-menu, preview-hover-toolbar
- Cards and inputs: social-highlight-cards, social-icon-buttons, contact-details-reveal, focus-input, scrub-number-field
- Commerce: secure-purchase-button

## Interactive sections

A section is interactive when the visitor changes what they see. Pick at least one per page, two for a showpiece:
- A filter row (chips with a sliding pill) that re-cuts a chart, map, globe or list.
- A hover or tap readout (solid tooltip card) tied to a real data row.
- A card grid where each card has a button that prefills the form (market, industry, plan).
- A calculator with `scrub-number-field`.
- A pinned scene whose progress drives a visual (camera, bars, a line draw).
Always keep a plain-HTML twin of the data (table or list) for crawlers and screen readers.

## Pitfalls

- Count-up figures must exist in the DOM before `lakekit.js` runs. `data-mk-count` snapshots the element's text at init and restores that snapshot when the count finishes, so any number your script computes (a countdown to an event date, a live total) has to be written by an inline script placed *before* the kit script tag; otherwise the animation lands on the stale placeholder you shipped.
- IntersectionObserver reveals never fire for content inside a hidden container. Items in a `display:none` tab or accordion panel stay hidden forever if only the observer reveals them; reveal them by replaying the stagger when the panel becomes visible (on tab select), or leave panel rows out of `.rv` and animate them at panel open. A `.rv:not(.in)` count over hidden panels is expected to be nonzero; do not chase it as a bug.
- When a pinned scene scales its image up to full size, scale from center (`transform-origin: 50% 50%`), not the bottom edge. A bottom origin pushes the settled scene down and the frame reads bottom-heavy at p=1.
- **Anything riding a scrubbed stroke must share the curve's subpath.** `stroke-dasharray` restarts at every SVG subpath, so an arrowhead placed after a `moveto`, or drawn as its own `<path>`, finishes drawing on the first frame and floats detached while the line is still arriving. Build the whole graphic as one continuous path of `lineto` commands, then screenshot a mid-draw frame next to the complete frame: the finished state looks perfect and hides this, so the settled shot alone cannot clear it.

## Motion signature and restraint

Learned from pikvita.com (Dec 2026), which feels more expensive than most of our pages with far fewer effects:
- One easing curve and two durations for the whole page, set as tokens: `--ease: cubic-bezier(0.25, 1, 0.5, 1)`, `--t-ui: .45s` for hovers and state changes, `--t-reveal: 1.2s` for scroll reveals. Effects vary by element role (the micro-interaction table above still applies), timing does not.
- Richness goes into one or two signature moments: the scene 1 to 2 journey, or a signature diagram such as a route map that draws in on scroll. Every other section uses only `.rv` reveals and the plain card effects. If more than three sections perform, cut back.
- Highlighter marks: a pale brand-tinted highlight behind key nouns in body copy and testimonials can sweep in left to right once when revealed (background-size from 0 to 100%, `--t-reveal`, `--ease`). Static under reduced motion.
- Handwritten note: at most two per page, a handwritten font plus an SVG arrow whose path draws in once (stroke-dashoffset). Never on body copy.
- A slow ambient loop (marquee of real logos or store names, a slowly turning badge) is fine once per page. It pauses under reduced motion.

## Rules

- Pointer effects run only on `(hover:hover) and (pointer:fine)` and never under reduced motion. Touch gets the plain element, and the button fill is hidden on touch.
- Reduced motion: no pinning, no hidden content, no count-up, no split. Content is final and visible.
- Pin only on desktop (1024 and up) when the hero object needs WebGL2 or enough memory. Phones and tablets get the same scenes as a normal-flow stack.
- Hide content in CSS only under `html.rv-on`, set by the head probe. A failed script must never leave a blank page. Ship SSR or static HTML copy readable via `curl` without JS, and pass `seo-toolkit/references/ssr-seo-hygiene.md` on public pages.
- Animate transform, opacity and CSS `translate`. No large blur filters on full-bleed layers.
- Swap and split keep the label in `aria-label`.
- Brand: navy #011A6B ground, lavender #7A76DA, gold #FFB703, magenta #DD1286, purple #6D08BE, muted #B9C0E4. Montserrat and IBM Plex Mono. Logo never animated. Zero em and en dashes. Sample figures labelled once in the footer.
- Budget: page JS under 300KB, LCP under 2.5s (poster first, scene loads after), 60fps on a laptop GPU, file under 16MB.

## Checks before delivery

1. Render at 1440, 768 and 400 with touch emulation, plus reduced motion. Open the screenshots and critique them.
2. Scroll the journey at 0, 40, 70 and 100 percent and look at each frame. A frame alone cannot prove the scrub ran: a mid-journey screenshot read as "the animation never fired" is usually scrub lag or a moment before the pin engaged. Settle first, then probe computed styles (the `--p` value on `.lk-journey`, headline opacity, scene opacity) and only then judge the screenshot against the numbers.
3. Hover or focus one element of each effect and confirm it settles back on leave.
4. Dash count 0. Zero console errors. No horizontal overflow at 400.
5. A heading never stays hidden when JS is blocked (test with scripts off).
6. Report real-GPU frame time as unverified unless it was measured on a real GPU.

## UI libraries

<!-- ui-library-picker -->
For React builds, pick set pieces with `ui-library-picker` (Magic UI, Aceternity for landing effects, motion for scroll and layout animation, Cobe for a globe) and install through the shadcn CLI so the code stays in the project. One animated accent per scene. Single-file HTML keeps the ported MicroKit recipes; only motion, Cobe, shiki and NumberFlow are marked usable without a bundler.
