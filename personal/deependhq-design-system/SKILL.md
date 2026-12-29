---
name: "deependhq-design-system"
description: "The locked design system for deependhq.com (Deep's personal build-in-public site). MANDATORY TRIGGER for any work touching deependhq.com or The Deep End: building or editing a page, section, or component; \"update my site\", \"fix the homepage\", \"add a section to deependhq\", \"redesign the command page\"; reviewing or implementing a designer's mockups or a Figma handoff for the site; producing a new design handoff spec; or any question about the site's colors, type, spacing, components, or accessibility rules. Also trigger for personal-brand surfaces built in the same language. Enforces the editorial-shell / terminal-core hybrid, the density law, measured contrast, and the honesty rule."
---

# deependhq.com Design System

**Design references (Champ).** Before you pick a hero, effect, component, library or style, open the Design Reference Library in Notion (search for that title, it sits under Mission Control). Read its house rules, query its "Design references" database by product, type and Champ's verdict, and check "Code reuse" before you copy anything. If you cannot open it, use the `design-director` house rules and say the library was not checked. On this site the locked design system and Champ's 21st.dev bookmarks below win over anything in the library.

The locked design language for deependhq.com, Sreedeep Surapaneni's ("Deep") public build-in-public site. Apply this to every surface of that site, and to any personal-brand surface built in the same language.

Absolute no-nos: Champ's 21 signs of AI slop, in `design/skills/design-director/references/ai-slop-signs.md`. That list beats anything below, including named styles and references. What the live site already ships (the badge with its cream circle, Paper as a text colour, the light ground `#F6F5F2`) stays until Champ changes it. Do not add new cream grounds, bento boards, glow or random dot art.

## Before anything else

1. Never use em dashes. Anywhere. Copy, code, comments, annotations. Periods, commas, colons, or restructure.
2. Never name real team members on any public surface. The group patriarch is "Chief" and nothing else. Anonymize external prospects and clients in active deals to roles.
3. Deep's standing instruction: **visual-first, always.** A card full of paragraph text next to blank space is a rejected design, not a draft.

## The direction: editorial shell, terminal core

Every surface is either **editorial** or **operator**. Never both. The mode is set on a section wrapper and changes exactly four things: display typeface, accent hue, density, measure. Everything else is shared, which is what stops the site reading as two sites.

| | Editorial | Operator |
|---|---|---|
| Applies to | hero, manifesto, proof, writing index, post body, now, about, CTA, footer top | command, journey log, toolkit, field notes, status board, ticker, heatmap, constellation, terminal, build lanes |
| Display type | Fraunces 700/800, tracking -0.015em | Inter 700/800, tracking -0.03em |
| Body type | Inter 400 at 17px, lh 1.6 | JetBrains Mono 400 at 15px, lh 1.65 |
| Accent | `--win` gold #C9A84C | `--build` green #30E060 |
| Measure | 65ch cap | uncapped |
| Card padding | 24 to 32px | 16 to 20px |
| Density | one idea per block | maximum information per 100px of scroll |

Mode boundaries use one of two devices only: a 1px `--line` hairline with a 48px flat segment in the new mode's accent at the content gutter, or an eyebrow handoff (editorial eyebrows are gold Inter 600 small caps, operator eyebrows are green mono uppercase with a leading dot).

Not doing: gold everywhere, terminal everywhere, or a visible accent-theme switcher between dark looks.

**The voice is decided by the surface's job, and mono is never a headline.** Story surfaces (home hero and home editorial sections, pillars, writing index, post, company pages, privacy, footer sign-off) set h1 and h2 in Fraunces 800. Tool surfaces (/toolkit, the Toolkit host with sign-in and account, lead-scorer, enrich, now, the mission log, field notes, the Deep Agent panel, Deepbot) set them in Inter 800. JetBrains Mono carries eyebrows, counters, dates, chips, code and terminal blocks only. Check the computed `font-family` of every h1 across a route table before calling a release coherent: tokens can agree on every page while three display faces are live at once (a mono home hero, an Inter Toolkit and a Fraunces 900 Writing page all shipped on identical palette values), so a token matrix alone proves nothing about type.

**One offer, in Deep's words only.** The site and the Deep Agent publish exactly one thing people book him for: founders, thirty minutes, no deck, bring the thing you are stuck on in B2B growth or GTM. The founders door on the home page (`id="help"`) is the answer to "How can Deep help?", and the agent's answer is the same sentence plus the booking action. Never add a service, price or outcome he has not stated, and test the agent with that exact question: retrieval otherwise matches the word "help" to the article about what the assistant can do.

**The launcher yields to fixed chrome and to footer links, never to page content.** The Ask Deep launcher sits at the safe bottom-right inset and lifts only when fixed chrome intersects it on both axes. Every footer link group that can pass the launcher corner keeps the `--dh-launcher-clearance: 88px` reservation, not only the final row. In-flow content may scroll beneath it. A brief that demands zero overlap with every page control cannot be satisfied by a stationary launcher and stalls the lane; gate on dock and footer-link collisions and report the rest. Measure the launcher in its fallback state as well: when the widget host does not load, `widget.js` paints a plain "Contact Deep" link 142px wide at right 20px, which is wider than the 88px reservation and covered 26px of a "back to top" link placed in the footer's bottom-right corner, so keep that corner empty. Empty means text as well as links: once "back to top" moved left, the build-date line flowed into the corner and lost the "ago)" of its age under the fallback (26px at 1280 to 1600, 51px at 375). Test every footer text-node rect (`Range.getClientRects`) against fixed chrome at the final scroll position, not only `footer a`, and keep the last row's text 162px clear of the right edge. The same fallback links to a home anchor by id: before renaming a home section id, read the fallback's `href` in the live DOM and keep the old id resolving.

**Scheme: system light and dark, dark when the system has no preference.** `prefers-color-scheme` decides; a nav toggle cycles system, light, dark and writes `dh_scheme` to localStorage, clearing it returns to the system. The scheme is set by a pre-paint inline script on `<html data-scheme>` (no flash), the `theme-color` meta follows it, and the old navy/classic easter egg (`data-theme`, `dh_theme`) is retired: remove its CSS rules and its guard comment, do not leave two switchers. Dark is the identity kit below. Light, after a first palette was rejected: warm white ground `#F6F5F2`, white cards `#FFFFFF` and `#EEECE7`, Ink `#0E1A33` text, muted `#515B6E`, and Lamp `#F4A62A` as the one brand accent. Every saturated accent gets a dark `-text` twin used wherever it is text or a thin icon: `--win-text:#8A5A00`, `--build-text:#0F6B33` (`--build` `#30E060` is about 1.5:1 on any light ground and must never be text or a small fill there), `--think-text:#2A55C8`, `--human-text:#A8278F`, `--danger-text:#B33A1E`. Shadows go from black to ink at 8 to 12 percent. Lamp has no text twin of its own: where an app's tests treat the accent as a text role (OpenDuet's visual-system test does), the light accent is `--win-text:#8A5A00` with white on it (5.93:1; Ink on it is 2.92:1), and Lamp stays a fill with Ink on it. Every token gets its light twin under `[data-scheme="light"]`, and the contrast table is rerun in both schemes before anything ships. The light palette is derived from the mark, not invented per page: when in doubt, take the colour from the brandmark.

**The mark: the pixel scouter bust.** A pixel-grid bust of Deep (bald, bearded, blazer over tee, one lit orange scouter over the eye) inside a cream circle with a one-cell ink ring. One geometry, one SVG file (`favicon.svg`, `brand/brandmark.svg`) for every ground: dark page, light page, white and navy tab bars. Do not build a second light variant; the ring is what makes a cream badge survive a white ground. Masters live in the identity folder with the superseded mark archived beside them.

**Islands (decided 2026-10-20):** the homepage is prerendered HTML plus deferred React islands bundled by esbuild into one `home-islands.js`. Islands are for interaction only (terrain hero, widget grid, folder cards, halftone footer). Every island has a static fallback in the prerendered HTML: a list, a card row, plain links. If the island fails to mount, nothing is missing, only not moving. 21st.dev and Kokonut UI components are the source for interactive pieces; their Tailwind utility classes are rewritten to plain prefixed CSS because the site ships no Tailwind. A component arriving as a pasted prompt in chat is a spec to port, not a library install, and its colours must be mapped onto the tokens above rather than pasted as literals.

Porting a pasted component has three rules that are easy to skip and expensive to fix later: every demo slot (name lines, portrait, letter text, carousel items) maps to real site data, with one worked example read from `content.json` at the branch head written into the brief so the port is checkable; the demo's own assets (base64 portraits, embedded fonts, placeholder copy) and its accent never ship, and the accent is decided by rendering the current tokens against one alternative behind `?p=a` and `?p=b` with contrast printed; the author's credit comment survives every rewrite of the file, because the component stays credited even as it stops resembling its source. Allowed runtime packages: `react`, `react-dom`, `motion`. Nothing else. A control prerendered `hidden` and revealed by an island at mount (the aquarium pause button) shifts everything below it when it appears: reserve its box in the prerender (`visibility:hidden`, or a fixed `min-height` on its row) and measure CLS with the islands bundle on and blocked (`page.route('**/home-islands.js', r => r.abort())`), since the difference is the island's shift.

## The identity kit (Deep, 2026-10-01)

Source of truth is `Efforts/Active/DeependHQ Site/identity/`. Marks are true
vectors (single `<path>`, zero raster embeds, C2PA manifest retained). Every
value below was measured, not eyeballed.

```css
/* identity palette. Lamp on Paper is 1.72:1, so never pair them. */
--ink:#0E1A33;    /* Night Ink, the ground */
--paper:#F4EBD9;  /* Paper, the light text and the cream tile */
--lamp:#F4A62A;   /* Lamp, the single accent. 8.51:1 on ink */
--mare:#A9ABA6;   /* the grey mare. 7.46:1 on ink, 5.82:1 on card */
```

Hard rules:

- **Lamp never sits on Paper.** 1.72:1. On light grounds use Ink text on a Lamp fill instead (8.51:1).
- **One accent, so meaning moves to words.** The old system leaned on three arc hues (green building, gold outcome, blue thinking). With a single accent those collapse, so every arc keeps a **text tag**. Colour is never the only carrier of state, and here it cannot be.
- **The brandmark had a generation speck.** `marks.py` mapped one stray source-red path (a 78x40 rectangle inside the D counter) to cream, shipping a stray block in the letter. Fixed in source and in both built variants. When recolouring generated SVG, drop source colours that are not part of the intended palette rather than mapping them somewhere.
- **The marks are AI-generated, so they are not registrable as-is.** Redraw before any trademark filing. Rules differ by country.

The D-under-water brandmark and the flame-terminal wordmark split one tagline:
"Go deep" sinks the D below the waterline, "stay lit" ends the p in a flame. The
mare's face blaze is the same idea in the mascot.

## Tokens

Copy these verbatim. Do not invent new values. If something needs a value not on a scale, the design is wrong.

**What production serves wins.** The ramp below is the identity-kit Navy, the palette the mark was derived from. The stylesheet actually served by deependhq.com (`site-v3.css`, `:root`) reads `--bg:#0D0F14 --surface:#12151D --card:#181C26 --card-2:#1E2330 --line:#2A2E3A --line-2:#3A3F50 --text:#E8E4DC --muted:#A8A8A2 --dim:#8A8A92 --win:#C9A84C`, and computed body background confirms it. Before building any surface, fetch the live `:root` (or read `getComputedStyle(document.body)`) and build on the served values: a component set on the identity ramp while the page serves the near-black ramp visibly fails to match the page. The contrast ratios below were measured on the identity palette only, so re-run them on whatever production serves before claiming AA.

```css
/* identity-kit surfaces (the mark's ramp, still the light scheme's source).
   The ramp moves toward Slate #24314F, never toward cream, or the surfaces go
   light and every text token collapses. */
--bg:#0E1A33; --surface:#1A2742; --card:#212E4B;
--line:#24314F;

/* text: three tiers. every pair verified AA on bg, surface AND card. */
--text:#F4EBD9;   /* 14.60 on bg, 12.55 on surface, 11.39 on card */
--muted:#B4B0AB;  /*  8.02 on bg,  6.89 on surface,  6.25 on card */
--dim:#999998;    /*  6.07 on bg,  5.21 on surface,  4.73 on card */

/* accents, by meaning */
--build:#30E060;   /* shipped, running, live. 9.70:1 on card */
--think:#4A7BF7;   /* thinking, in progress */
--win:#C9A84C;     /* a real outcome, money, a signed thing. 7.45:1 on card */
--human:#E052C0;   /* off the clock */
--danger:#E05030;  /* broken, stale, needs attention */

/* text-only twins: the saturated hue fails AA as small text on a card */
--think-text:#6D95FF;   /* 6.00:1 on card */
--human-text:#E96BCC;   /* 6.03:1 on card */
--danger-text:#EC6A4A;  /* measured 4.32:1 on card #212E4B: FAILS as small text there. On a card use #F28267 (danger-text 85% + white in oklab, 5.24:1). */
/* think, human and danger keep full saturation for borders, dots, fills, strokes */

--{accent}-hover: color-mix(in oklab, var(--{accent}) 85%, white);
--{accent}-dim:   color-mix(in oklab, var(--{accent}) 45%, var(--card));
--{accent}-wash:  color-mix(in oklab, var(--{accent}) 12%, transparent);
--{accent}-glow:  0 0 20px color-mix(in oklab, var(--{accent}) 18%, transparent);  /* live site only, not for new work: use a 1px accent border */

/* type */
--font-display:'Fraunces',Georgia,serif;      /* editorial headings ONLY */
--font-ui:'Inter',system-ui,sans-serif;        /* operator headings, all UI, editorial body */
--font-mono:'JetBrains Mono',ui-monospace,monospace;  /* operator body, all data */

/* Fraunces is variable with four axes. Setting one static weight wastes the
   whole reason to pick it over a generic serif. Verified by rendering all four
   axes side by side: WONK rewrites the g, h, y and k, it does not just add
   weight. Below 32px every axis except opsz must return to 0 or the wonk turns
   to mush. Serve the axes, not one instance:
   family=Fraunces:ital,opsz,wght,SOFT,WONK@0,9..144,300..900,0..100,0..1 */
--fv-display:'opsz' 144,'wght' 800,'SOFT' 40,'WONK' 1;  /* 32px and up */
--fv-text:'opsz' 14,'wght' 700,'SOFT' 0,'WONK' 0;       /* below 32px */
/* no script face. A display serif plus script plus mono trio is the 2019 to 2023
   indie coffee-roaster formula and reads as a period reference in 2026. */

--text-hero:clamp(2.5rem,5vw,4.25rem);
--text-h1:clamp(1.875rem,3.2vw,2.75rem);
--text-h2:clamp(1.375rem,2.4vw,1.875rem);
--text-h3:1.125rem; --text-lg:1.0625rem; --text-md:.9375rem;
--text-sm:.8125rem; --text-xs:.6875rem;
--track-display:-.03em; --track-serif:-.015em; --track-caps:.08em;

/* spacing: 4px base, 11 steps, no exceptions */
--s1:4 --s2:8 --s3:12 --s4:16 --s5:20 --s6:24 --s8:32 --s10:40 --s12:48 --s16:64 --s24:96

--pad:20px;  /* 32px at 40rem, 48px at 64rem. responsive page padding is mandatory */
--content-max:1200px; --prose-max:65ch; --bento-gap:14px;
--section-y:64px; --section-y-lg:96px;   /* 96px is the ceiling */

--r-sm:4px --r-md:6px --r-lg:10px --r-pill:100px
--shadow-1:0 1px 3px rgba(0,0,0,.3)
--shadow-2:0 4px 12px rgba(0,0,0,.4)
--shadow-3:0 8px 32px rgba(0,0,0,.5)
--dur-1:120ms --dur-2:200ms --dur-3:400ms
--ease-out:cubic-bezier(.16,1,.3,1)

/* breakpoints, rem based, five names, no others */
--bp-sm:30rem --bp-md:40rem --bp-lg:48rem --bp-xl:64rem --bp-2xl:73.75rem
```

Design and test at 375, 768, 1280, 1600. **375 is the binding constraint.** Grid tracks use `minmax(min(100%, 280px), 1fr)`, never a bare 300px, which overflows every phone below 414px.

## The density law

Five rules. A component failing any of them is not done.

1. No card contains more than **3 lines** of body prose. Needs more? It needs a stat, a meter, a chip row, or a link to a detail page.
2. **No section has an empty column.** A two-thirds content block in a full-width section means the remaining third carries instrumentation, meta, or a visual.
3. No two sibling cards end with identical text. Vary the CTA by content kind.
4. Interactive graphics click through to something. A node you can hover but not open is decoration.
5. Section padding tops out at 96px. Larger reads as abandonment.

A line read verbatim from a record (a post title as proof, a quote) is sized by its data, not by the brief's word "line": measure its rendered line count at 375, 768 and 1440 before writing "one linked line" or "three lines or fewer" into acceptance, and say in the brief whether a long value is clamped or shown whole. The week 50 title (147 chars) wrapped to 4, 5 and 3 lines and took door 01 to 7 lines of prose at 375.

Company cards must never look inactive. The word "quiet" is banned in copy, "quiet in the public log" included. Fallback order when there is no recent entry: product chips, then tags, then last-ship date. There is always something to show.

## Accessibility acceptance criteria

Non-negotiable. Verify, do not assume.

- Every text-on-background pair measures **4.5:1 or better** at body size, 3:1 at 24px+ or 19px bold. Compute it, do not eyeball it.
- **Never apply `opacity` to text.** Use `--dim`. Every historical contrast failure on this site came from stacking opacity onto already-muted color.
- Every interactive element has a visible `:focus-visible`: 2px solid `--accent`, 2px offset. No `outline: 0` without a designed replacement.
- Every touch target is **44x44 minimum**, measured including padding. A 36px control is only permitted inside 8px of surrounding padding.
- Inline targets inside running text (citation chips, footnote numbers) are the exception: never grow them vertically with a negative-inset pseudo element, because the lower line's expansion paints over the chip above and a click opens the wrong source. Expand sideways only into the chip's own margin, report the real height as a shortfall (WCAG 2.5.8 inline exception), and keep a full-size alternate link (the numbered source row). A brief that asks for a 44px inline chip, or proves it with `elementFromPoint` 20px above and below centre, is wrong: gate on each chip owning its visible centre, top+3 and bottom-3 under a real pointer on stacked one-chip-per-line text.
- Every hover-revealed fact has a focus and a touch equivalent. Data visualizations are the usual offenders.
- Skip link and `<main>` on every page.
- Colour is never the only carrier of state. Active nav gets `aria-current`. Arc colour is paired with a text tag.
- Modals: `aria-modal`, focus trap, focus restore, Escape. Close on click, not `mousedown`.
- Reduced motion is designed, not merely disabled. A paused ticker must still convey what a scrolling one conveys.

## Fixed chrome over the footer

The dock and the Ask Deep button are `position:fixed`, so they cover whatever scrolls under them. The halftone footer is the one place with a 300px graphic, so a dock that is fine everywhere else reads as "the footer is cut off" there. Three footer passes missed it because each tested only the final scroll position (where body padding clears the dock) and each card said "do not touch the dock". Rules: the wordmark is drawn whole (`--hwf-crop:0`), the dock retreats while the footer is in view, and any footer or dock test scrolls the whole page in steps and asserts no intersection at every step. Whoever owns the footer owns the dock-footer interaction.

## The honesty rule

The site's entire claim is that it is live and self-updating. So:

- Anything displaying a date shows its own age and turns `--danger` past a threshold: journal 2 weekdays, `now` 21 days, build lanes 21 days, shoutouts 30 days.
- Anything that cannot be true is not rendered. A hardcoded weather string on a Day 287 site is worse than no weather.
- Every derived number is derived at build time, never stored. Stored counts drift.
- A count in a caption must equal the marks that carry its label. A calendar or heatmap window that starts before the first record gives those earlier days their own class and label ("before the log"), never the miss label: the year heatmap shipped 137 squares labelled "a missed weekday" beside a line reading "12 weekdays missed", because 125 of them predated the first entry. Assert the two numbers against each other in the selftest, and reword any "in the year shown" line at widths that show fewer weeks. When the narrower window holds none of the counted marks (all 12 misses fell before the phone's 20 weeks), the line says so ("none in the weeks shown", derived from the rendered cells) and the legend drops keys the grid does not contain.
- A score shown to visitors from a word matcher matches whole tokens, never substrings, and its test carries held-out jobs in the audience's own words: `text.includes(word)` matched "ai" inside "email", "go" inside "categories" and "sign" inside "signals", so "go to market" chose the Lead Scorer and the page said the tool shared a word with the job.
- Every failure state is designed: fetch failure, empty, stale, offline. An undesigned graceful fallback still looks like a bug.
- If the newest journal entry is more than 2 weekdays old, a stale banner renders at the top of the site, in Deep's voice. Building in public means publishing the misses.

## Performance budget

- No component's primary content requires client JS to render. Islands are for interaction, not text.
- CSS budget 40KB gzipped sitewide.
- Fonts self-hosted, subset, `font-display: swap`, maximum 4 files.
- Third-party CDN scripts only on `/command`, all with SRI, all deferred, all with a designed fallback.
- No full-viewport WebGL running while the tab is hidden.

## Implementing a designer's handoff

When mockups or a Figma file come back:

1. Diff the returned design against the tokens above. Any new value is a decision that needs an explicit reason, not a silent addition.
2. Map Figma names to code paths. The convention is `Primitive/*` to `components/ui/*`, `Journal/*` to `components/journal/*`, `Card/*` to `components/cards/*`, `Live/*` to `components/client/*`, `Editorial/*` to `components/editorial/*`. Variant properties are `mode`, `size`, `state`, `accent`.
3. Build against the Next.js app, not the legacy static kit. Target stack is Next App Router, React 19, Tailwind v4 via `@theme inline`, TypeScript strict, no `any`.
4. Server components read content directly. Client components never import the data module, they receive serializable props from a server parent.
5. Run the definition of done below before claiming a route is complete.

## Definition of done

- [ ] Renders at 375, 768, 1280, 1600 with zero horizontal scroll
- [ ] Every text pair measures 4.5:1 or better, verified
- [ ] Every interactive element has a visible focus state
- [ ] Every touch target 44x44 or larger
- [ ] No hover-only information
- [ ] No card exceeds 3 lines of prose
- [ ] No section has an empty column
- [ ] No two sibling cards end with identical text
- [ ] Every date shows its age and fails loudly when stale
- [ ] Every fetch has a designed loading, empty and error state
- [ ] Reduced-motion variant designed
- [ ] Zero em dashes
- [ ] Primary content renders without client JS

Sign off with: *That's the deep end.*

## Home hero: one full scene

Standing rule for the home hero: one full-bleed scene with the copy on top of it. A boxed interactive scene beside the copy reads as a widget and is rejected; so is a letter-assembly headline (the split-flap board is retired, plain prerendered type only).

- **Scene:** `islands/aquarium.island.jsx` wraps the Ascii Aquarium port and fills `.v3-hero`. It is decoration (`aria-hidden`); the headline and both actions are prerendered plain text and never wait on it. No split-flap or letter assembly headline.
- **Scrim is a pocket, not a column.** Put a feathered block of `--bg` behind the copy (`box-shadow` blur on a pseudo element). A full-height column gradient reads as a second panel and hides every fish that swims left.
- **No box around anything on the scene.** A bordered card on the canvas turns the scene back into a widget. Use a soft radial of `--bg` behind small text instead.
- **Phones: copy and both actions first, the scene as a band below.** Text over the scene fails contrast at phone sizes, and a band above the copy pushes the booking action under the fixed dock.
- **Canvas components cannot read `var(--token)`.** Resolve each token through a probe element and a 1x1 canvas at mount and on every `data-scheme` change, then pass hex. Never hard-code a colour in the island.
- **Prove legibility on pixels.** Make hero text transparent, screenshot 8 frames while the scene moves, compare every pixel behind each text box with that text colour. Hide fixed overlays and grow the viewport to the hero height first, or the dock and the fold give false readings. Script: `qa/hero-aquarium/hero_qa.py`.
- **`npm run check` and `npm run build` rewrite data.js, feed.xml, llms*.txt, agents.txt, humans.txt.** Restore them before committing a design change.
- **A selftest that asserts markup you retired on purpose gets rewritten to the new markup's guarantee**, never deleted (the flip-board check became "headline is readable before JS").

## The aquarium art is ours

`islands/ascii-aquarium.tsx` is a changed copy of the upstream component; every change is marked `Ours:`. Never paste the upstream file back over it, and never touch the `// ls:keep` choreography lines.

- **Fish are written in Deep's words**, one phrase per fish, picked by grid cell with odd rows started half a phrase on, like brickwork (`word[(c + (r & 1) * (word.length >> 1)) % word.length]`; a five-letter row offset read as scrambled), so the text stays put and a fish reveals it. Picking by body position makes the words read backwards whenever a fish turns.
- **The schooling minnows are `>_` prompts.** The lone drifters stay `>=<`.
- **No creature without choreography.** A seahorse built as a bobbing tile sprite was rejected the same night: next to fish that bend and turn on measured keyframes, anything that only translates reads as dead. Add a creature only when it comes with its own motion data, and never claim motion quality from still frames.
- **The source never goes to a public repo.** `Champ-Deep/deependhq-site` has been public (its visibility has changed since, so read it before every push and never assume), and the upstream licence allows changing and bundling the component but forbids publishing its source, changed or not; its top comment stays byte-identical, so notes about our changes go below the import. Run `gh repo view --json isPrivate` before any push that carries a pasted component, and remember every branch push starts a Cloudflare Workers build.
- **New words must be Deep's own published lines** (headline, tagline, the one offer). Nothing invented goes on a fish.

## Fan-in output reviews

Before assembling before and after sheets for branches cut from a pinned base, run `gh api repos/Champ-Deep/deependhq-site/compare/<base>...main` and `git merge-tree --write-tree main <branch>` in a scratch clone. When main has moved, "before from live" no longer shows the base: render the base locally from `git archive <base>` and label it with its sha, and name in the review which branch changes main already ships and which files conflict. W50 found main 115 commits ahead on review day, the 44px chips and a regular-weight gold nav CTA already live, and system.css conflicting.

`[data-reveal]` cards animate on `animation-timeline: view()` (system.css), so a full-page capture shows them at opacity 0 even after scrolling: inject `[data-reveal]{animation:none!important}` on both sides of a comparison and assert zero `[data-reveal]` with opacity under 1 before the shutter. The W50 /now before shot otherwise showed the 13 focus and lane cards as an empty gap.

## The home page is short and ends once

Deep rejected a 16-screen home with a sign-off band above a two-part footer. Measure page height with motion ON: scroll-pinned sections double under motion (the seven-stage day was 2,123px reduced and 4,145px playing), so a reduced-motion measurement hides the problem.

- Ceiling: about 6 screens at 1440 by 900. Order: hero, how I can help (the doors, with the booking action), the log as proof, things to try, the twelve companies, writing, off the clock, one final call, one footer.
- Long explanations leave the home page for the page they explain (the day anatomy lives on the Mission Log).
- One ending: no sign-off band above the footer, no giant wordmark below it. Footer 360px or less at 1440.
- Components come from Deep's 21st.dev bookmarks first (`list_bookmarks`, and the list named "Try for DeependHQ"). Squiggly Text, Encrypted Text and the Floating Dock are his picks: keep them when a section is rebuilt. Text Flipping Board is for counters, never a headline. Skip a saved component when the site has no real data for it (testimonials) or when it adds scroll pinning.

## One mode per page

A heading-only fix leaves hybrids: a Fraunces headline over a green mono kicker and a mono lede. The mode class on the page wrapper (`mode-editorial` or `mode-operator`, tokens in `system.css`) must decide the display face, accent, eyebrow and body together. When a page looks like another site, read its wrapper's mode first: pillars and privacy shipped as `mode-operator`, and writing, posts and company pages shipped with no mode at all.

**A variant switch on a mode-classed wrapper can lose to the scheme rule.** `:root[data-scheme="light"] .mode-editorial { --accent: ... }` in `system.css` has specificity 0,3,0, so a component rule such as `.ea-hero[data-p=b] { --accent: ... }` (0,2,0) silently does nothing in the light scheme while dark looks right. Prove every accent or palette switch by computed colour in both schemes, and treat two variant screenshots with the same sha256 as a failed switch, not a match.

**A scroll-drawn stroke binds to its host's timeline, not its own.** `animation-timeline: view()` on a 12px `::after` tracks only that pseudo, so on a long pull quote (W50, 328 characters) the stroke was still 4.22% clipped with the quote at viewport centre. Name the host's timeline (`.ep-pull { view-timeline-name: --ep-pull }`, then `animation-timeline: --ep-pull` on the pseudo) and keep the range; prove it by reading the pseudo's computed `clip-path` at centre on the longest record, not the shortest.

**Unmounting an island unmounts every effect it ran.** The aquarium island also ran the Encrypted Text decrypt on `[data-v3-encrypted]`. Before you swap an island out of a page, grep it for `querySelector` and carry each page-level effect into the replacement, so Deep's picks keep moving.
