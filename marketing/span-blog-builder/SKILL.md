---
name: "span-blog-builder"
description: "Build a Span Global Services (SGS) blog end to end: research, Word draft, readability rewrite, Span theme design and a WordPress-safe paste-ready code block."
---

# Span Blog Builder

Absolute no-nos: Champ's 21 signs of AI slop, in `design/skills/design-director/references/ai-slop-signs.md`. That list beats anything below, including named styles and references.

Turns a blog topic for Span Global Services into four deliverables, in this order, pausing for review between stages:

1. Word draft for writers (no design)
2. Readability before and after report (only if asked, or if the draft reads templated)
3. Span theme page design (full HTML preview)
4. Final paste-ready WordPress code: an interactive version and an inline-styles-only version

## Before You Start: Model and Tool Reminder

Tell Champ in one line at the start of every run:

> Tip: for the design stages, Claude Design (the Design artifact type) is faster for visual iteration, and a Sonnet model is enough for drafting and building this kind of blog. Switch model in the model picker if you want to save usage.

If the Artifact tool lists a Design type, offer to build stage 3 there instead of a local HTML file.

## Stage 1: Research and Word Draft

- Load `b2b-blog-writer` for method, then research with WebSearch and WebFetch. Every company or vendor claim needs a public source (press release, case study). Never invent a stat.
- **Check for an existing Span post on the same keyword first** (grep `blog/post-sitemap.xml` for the topic). If one exists, write the new piece as a full refresh at that URL, not a new post, and flag outdated or unsourced claims in the old one. After the refresh the editor changes the publish date to the refresh date (no risk: Span blog URLs carry no date). Remind the editor to set a time already passed so WordPress does not switch the post to Scheduled.
- Date every company claim in the copy ("case study published May 22, 2026"). A case study proves use on its publish date, not today. Drop candidates whose source page now redirects or is very old.
- Pull Span's own numbers from the live Span page for the topic (for example the technology list page). Quote them with the month verified.
- **Internal links must be live.** Fetch `https://www.spanglobalservices.com/page-sitemap.xml` and `https://www.spanglobalservices.com/blog/post-sitemap.xml`, pick relevant pages, then `curl -o /dev/null -L -w '%{http_code}'` each one. Only use links that return 200, and use the final canonical URL after redirects (for example technology lists live under /technology-lists/, professional lists under /professional-lists/).
- **Link each internal URL once in the body.** Keep the first, most relevant occurrence and turn later mentions into plain text. CTA buttons are the only allowed repeat. Check with code (count hrefs) before delivery.
- CTAs: "Request a Free Sample" (`/request-sample-list`) and "Book 30 Minutes With Span" (`https://scheduler.zoom.us/span-global-services/30-mins-with-span-global`). Add `?utm_source=blog&utm_medium=cta&utm_campaign=<slug>` to every CTA.
- Word file via the `docx` skill: editor brief at top (SEO title under 60 characters, meta description under 155, slug, keywords, fact check note), then the article, then a Sources list. Verify character counts with code, not by eye. The Sources list lives in the Word draft only, never in the designed page.
- **Dates:** check every relative phrase ("within the last two years") against today's date. Prefer absolute phrasing ("since April 2024").
- Crisp by default: 1,500 to 2,200 words. Top N lists may go from 15 to 20 entries.

## Stage 2: Readability Check (Anti Template)

Run `vinh-copywriting` then `no-ai-slop` (Gate mode) on the draft. Lessons from past runs:

- Do not give every list entry the same labelled form ("POS platform:", "Footprint:", "Who should target them:" repeated 20 times read as a template). Vary entry shape, or put the scannable fact in the heading ("Applebee's Runs Toast").
- Open with a real, dated sequence of events (relived, not reported).
- Merge thin entries that have one weak fact.
- Replace "pitch X rather than Y" contrasts with direct advice.
- Measure before and after with code: Flesch Reading Ease, Flesch Kincaid grade, Gunning Fog, sentence count under 8 words, repeated labels, top sentence openers, percent of sentences with a number. Note that scores are directional.

## Stage 3: Span Theme Design

Reference look: `https://www.spanglobalservices.com/blog/types-of-semiconductor-companies-to-target/`. Its body is itself built with inline styles: extract `.blog-span-content` from the live HTML and reuse its component styles (stat tiles, cards, chips, dark banners, two-box rows). Do not copy its uppercase letter-spaced kicker labels.

Design tokens:

```
ink #0d1b12 (body accents only)   heading #2e4a3a   body #35453b   muted #55655b
green #27B441   green-dark #036733   deep #06331C   stat-on-dark #6bdb7f
mint #EEF8F0   mint-2 #D7EEDC   line #E1E8E3 / #E4EAE6   wash #F3F6F4 / #F9FBFA   amber #FBBC05
```

Rules:

- Font Mulish across the page. Paragraphs 18px, line height 1.75.
- **Headings use #2e4a3a, never near-black.** H2 weight 800, H3 and H4 weight 700.
- All headings in Title Case. Zero em dashes and en dashes anywhere (search the final file for the characters).
- No eyebrow or overline labels (no small uppercase letter-spaced kickers). Use title-case labels instead.
- **No H1 and no Sources section in the design.** The code starts at the first body paragraph; the theme renders title, byline and featured image.
- Generous breathing space: 56 to 88px between sections, 24 to 36px card padding (about 22px horizontal so text is not cramped on phones).
- Use full width: main column plus a 380px sticky sidebar (TOC and CTA card). No narrow centered column.
- Components: dark green gradient section banners, white cards with a 5px green left border (a plain number only when the cards are steps in order), rounded tag chips, two-box row (white facts box plus mint box), mint CTA strips mid-article, big green gradient CTA block, FAQ cards with green left border. Vary one visual per card (stat tiles, quote, before and after route, amber buying-signal note) so cards do not read as a template.
- CTA buttons are rectangular (4px radius, never pills) and the label is not bold (weight 500).
- Mobile: 16px side padding, single column, hide low-value table columns or wrap the table in an `overflow-x:auto` box with a "swipe sideways" hint, no horizontal page scroll (check `document.documentElement.scrollWidth` equals viewport width at 390px).
- **Logos on dark grounds:** never invert the Span logo with a CSS filter (it flattens the two tone diamonds into a white shape). Use the reversed logo: grey lettering turned white, the dark green diamond lifted to a light mint (#8ee59f), the other greens unchanged. On light grounds use the original transparent logo. Never place a logo in a white box.
- **Buttons: no single hover behaviour for everything.** Do not use the magnetic move plus click ripple on every button. Pick a different behaviour per role from this set: Wipe (outline fills left to right), Roll (label rolls up), Orbit (arrow disc floods the button, main action), Shine (glint crosses), Trace (light runs round the border), Press (tactile key), Fill (a solid colour spreads from the cursor), Letters (letters hop), Link (gradient underline plus arrow, for card links), Expand (icon grows to a pill). Typical mix: Orbit for the main CTA, Wipe for secondary, Fill for book a call, Link for card links, Press for copy and submit, Roll for header buttons.
- **Video first.** Video is the easiest converter for Span. Put a watch section (featured player plus playlist) high on thank you pages and landing pages. Use a lite facade player: thumbnail and play button, with the YouTube player created only on click using youtube-nocookie.com, rel=0, title, allow, allowfullscreen and a 16:9 wrapper. Never use bare fixed size iframes (the live gallery does and is slow and 4:3).

### Present Options, Then Combine

For any design decision with more than one good answer (footer, button animation set, video layout, hero), build a live options page showing two to four variants side by side, with a pick control per option and a notes box. Ask Champ to pick what is good from each, then combine (frankenstein) the picks. Do not ship one unreviewed option when the choice is subjective.

## Stage 4: WordPress Code (Must Survive WordPress)

Deliver two files: an interactive version (scoped `<style>` plus one IIFE `<script>`) and an inline-styles-only version (every style in `style=""`, no style or script blocks) for editors that strip them. When Champ asks for inline CSS only, ship only the inline version. Output starts at the first intro paragraph; the Span theme renders title, byline, featured image and sidebar TOC. No Sources section.

Generate the HTML from a small Python builder (helper functions per component that append the guard properties to every style) rather than hand-writing 100KB of inline styles.

### WordPress Safety Rules (learned the hard way)

WordPress `wpautop` inserts `<p>` and `<br>` into pasted HTML. It broke the first build: filter bar stacked, legend text ran together, and `<p>` tags landed inside the CSS and JS. The Span theme also forces `text-transform:uppercase` and letter spacing on links and spans, and sets `a{text-decoration:none!important}`.

1. **Minify to one line.** No newlines anywhere: collapse whitespace between tags, minify CSS, run JS through `terser -c -m`, strip HTML comments.
2. **No inline element directly after a closing block tag, and wrap images and buttons in their own div.** `wpautop` wraps any `span`, `a`, `b`, `button`, `img`, `select`, `input` or `label` that sits next to block tags in a new `<p>`. Use `div` for badges, tags, hints, counts and icons; wrap buttons, images, CTAs, selects and inputs in their own `div`; never put block content inside `label` (use a `div role="checkbox" aria-checked` toggled by JS instead of a checkbox input); put `<script>` tags inside a `<div style="display:none">`.
3. **Guard CSS** in the interactive version: `#id br{display:none!important}`, `#id p:empty{display:none!important}`, `#id,#id *{text-transform:none!important;letter-spacing:normal!important}`, reset button, select and input margins and line height, set list-style explicitly, and give generic spans an explicit color. In the inline version, append `text-transform:none!important;letter-spacing:normal!important` to every styled element, set color on every span, and use `text-decoration:underline!important` on body links (the theme strips underlines with !important).
4. **Verify with real WordPress code.** Download `wp-includes/formatting.php` from `raw.githubusercontent.com/WordPress/wordpress-develop/trunk/src/wp-includes/formatting.php` and run `wpautop()` in PHP on the output. Extract only `wpautop`, `_autop_newline_preservation_helper`, `wp_html_split`, `get_html_split_regex` and `wp_replace_in_html_tags`, and stub `apply_filters`, `__`, `_x`, `get_option`, `get_shortcode_regex` (return `(?!)`) and `wp_spaces_regexp`. Sanity check the harness with `<div>x</div><span>y</span>` (it must gain a `<p>`). The real output must equal the input once newlines are removed.
5. **Render inside the real Span theme CSS.** Load Span's `bootstrap.min.css`, `assets/css/style.min.css`, `responsive.css` and `style.css` from `spanglobalservices.com/blog/wp-content/themes/spanglobalblog-theme/` in a Playwright test page, put the wpautop output in `section.blog-details-span .container .row .col-lg-8 .blog-detail-spanleft-side .blog-span-content`, and screenshot at 1440px and 390px. Check: no uppercase text, no letter spacing, Mulish everywhere, legend spacing correct, filter bar in one row, zero page errors, no horizontal scroll, filters return expected counts. Look at the screenshots (label wrapping in charts, cramped cards on mobile) before delivering.
6. **WP Rocket delays JavaScript on spanglobalservices.com.** The live site overrides `addEventListener`, so click handlers in pasted scripts can stay dormant until the first user interaction and will not fire in automated tests. Tell devs to add a keyword from the snippet to the Delay JavaScript exclusions, and make interactive elements real links or native elements that work without JS.

### Interactive Version Contents

Count-up stats, clickable bar chart that filters cards, sortable at-a-glance table with jump links, horizontal timeline with arrow buttons, sticky filter bar (sector pills, platform dropdown, search, "Showing X of N", reset; static on mobile), fade-in cards, signal checker with a 4-step meter and CTA, FAQ accordion with FAQPage JSON-LD. Respect `prefers-reduced-motion`.

### Inline Version Contents

Stat row, bar chart with inline `width:%` bars (label column wide enough that "Before: 24 hours" does not wrap), striped table with jump links, horizontal scroll timeline, "Jump to a group" pill links, banners, cards, CTA strips, numbered signals with a static "Score the Account" key, CTA block, FAQ as native `<details>`. Anchor targets get `scroll-margin-top:110px`. Responsive with `flex-wrap` and `flex:1 1 <min>px` instead of media queries. Do not promise hover, animation, filters, sorting or sticky bars here.

### Final Checks (with code)

Zero newlines, zero em or en dashes, zero `<style>`/`<script>`, zero `<h1>`, no "Sources" heading, and each internal href appears once (CTA buttons excepted).

### Dev Notes to Include

- Paste into the Custom HTML block or the editor's Text or HTML tab, never the visual tab.
- If the interactive version shows plain styling, the editor stripped the style or script block: use the inline version.
- Adjust the sticky filter bar `top` offset and anchor `scroll-margin-top` to the real header height, and exclude the block from lazy-load or JS-deferral plugins (WP Rocket Delay JavaScript).

## Delivery

- Write files to `/mnt/user-data/outputs/` and send with SendUserFile: the paste-ready code as an attachment, plus desktop and mobile preview screenshots rendered in the Span theme. Keep the reply short: first two lines carry the outcome.
- Name what changed and anything writers or devs must check.

## Feedback Loop (Every Run)

End every stage by asking Champ one question:

> Any changes or critiques on this stage? I will fold them into the span-blog-builder skill so the next blog gets them by default.

When he gives feedback:

1. Apply it to the current deliverable.
2. If it is a standing preference (colour, spacing, tone, structure, a banned pattern), add it to the matching stage above and log it below.
3. Propose the updated skill with `propose_skills` (kind: improvement, target: span-blog-builder) carrying the full SKILL.md. Do not wait to be asked.

## Feedback Log

- 2026-10-05: Draft read as templatized. Vary entry shapes, open with a dated story, run vinh-copywriting and no-ai-slop.
- 2026-10-06: Needs proper Span theme, breathing space, title case headings, no em dashes.
- 2026-10-06: Final code should be inline and start where the blog body starts; add interactive visuals.
- 2026-10-06: Headings too dark black. Use #2e4a3a for headings.
- 2026-10-06: Remind to use Claude Design and Sonnet models for this kind of task.
- 2026-10-06: Editor may strip style and script blocks. Always ship an inline-styles-only version alongside the interactive one.
- 2026-10-06: Pasted blog rendered broken (stacked filter bar, run-together legend). Cause: WordPress wpautop plus Span theme uppercase rules. Minify to one line, avoid inline elements after block closes, add guard CSS, and test with real wpautop and the real Span theme CSS.
- 2026-10-12: Thank you page footer logo looked bad (CSS inverted to a flat white shape). Use a proper reversed logo or a light footer. Do not use the same magnetic and ripple button for everything; vary the hover behaviour by role. Present options and combine picks. Push video as the main converter and fix the video gallery player setup.
- 2026-10-19: Existing Span post already covered the keyword. Refresh at the same URL instead of a new post; editor resets the publish date after the refresh.
- 2026-10-20: Repeated internal links in the content. Link each internal URL once (CTA buttons excepted). No Sources section in the design. Inline CSS only, starting from the body, no heading.