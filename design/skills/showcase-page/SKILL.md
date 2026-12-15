---
name: "showcase-page"
description: "Builds premium scroll pages that prove a result (case studies, campaign wins, event recaps, data snapshots, partner check-ins) with animated data visuals, MicroKit micro-interactions, 21st.dev components, Artifact plus PDF and PNG export."
---

# Showcase Page

Entry point: `research-to-visual` picks the format and writes the verdict brief; load this skill after it for the Showcase craft (atmospheric hero, MicroKit, 21st.dev components, PDF and PNG export). A showcase proves a result we delivered. An audit, review or pitch document is a Report (`visual-report-builder`); a decision page is `executive-one-pager`.

A showcase page proves one result to a buyer who skims. It earns a second look the way Paddle and passionfroot pages do: one atmospheric moment at the top, editorial numbers, real charts that animate to their values, and small responses under the pointer that make the page feel built with care. The LakeB2B case study v2 set (Oct 2026) is the reference build: `Atlas/Context Docs/Lake B2B/Case Studies/v2/` in the Celsus vault. The Champions Group x Onex check-in (`Calendar/Meetings/2026-10-07 - Champions Group x Onex Check-in.html`) is the reference for a post-meeting partner page.

The working kit is the `kit/` folder in this skill's directory (`core.css`, `core.js`, `build.py`, `shoot.py`, worked cases 02 and 03). The vault copy at `Other/Skills/showcase-page/kit/` has more worked cases (04, 05, 06, `fin`), which are worth reading for structure.


**House rules (Champ).** Before building, load `design-director` and apply its house rules: full width with no dead margins, rectangular CTAs with labels that are not bold, varied button effects (never one magnetic effect on every button), transparent logos with no white box, no short rule before an eyebrow, zero em or en dashes and no section signs, expandable or flippable cards, mobile first, 21st.dev components and MicroKit interactions, the live signature blocks (`executive-one-pager/references/systra-blocks.md`) where the page has sourced figures, and pages hosted on Cloudflare.

## Start here: compose on the kit, whatever model you are

The kit is what makes these pages beautiful, and it is not optional. In a same-brief bake-off (Opus 5.5, GPT-6.2 Astra, GPT-6.2 Sol, 2026-11-19, `Efforts/LLM Bake-off/Showcase Page Eval v1/`), all three pages passed every technical gate. Deep picked the Opus page. It was the only one built on the kit: 70 kit classes, 21 scroll reveals, 12 count-ups, waffle charts, spotlight panels, and a 6 by 3 matrix of buying roles by channel. The other two read the skill, then wrote a standalone page from scratch with their own CSS: zero count-ups, zero unit charts, zero spotlight. The Astra page took one write and one look and was done in 7 minutes. It was also the plainest. Follow these steps in order:

1. **Copy, never build in place.** `cp -R <skill_dir>/kit <out>/kit`. This includes the vault copy at `Other/Skills/showcase-page/kit/`: it is a shared kit, and `build.py` writes `dist/` next to itself while `shoot.py` writes `shots/`, so a build there publishes unreviewed bytes to the path other lanes read from and two runs overwrite each other. When a page is already built into the shared kit, copy the `dist/` output to the deliverable path in the same command rather than leaving the shared `dist/` as the file of record.
2. **Read before writing.** Read `kit/core.css`, `kit/core.js` and one worked case (`kit/cases/02.html` plus `02.json`) in full before you write any page markup. Model the new case on the worked case's placeholders (`{{NAV}}`, `{{CTA}}`, `{{FOOT}}`), classes and data attributes.
3. **Build through the kit.** Write `kit/cases/<id>.html` and `<id>.json`, then run `python3 build.py <id>`. Copy `dist/<slug>.html` to the filename the brief asks for. A hand-written standalone page with its own stylesheet fails this skill even when it passes every gate. Page-specific CSS goes in the case JSON `css` key on top of `core.css`, never in place of it.
4. **Required set pieces for a case study.** Each is a kit feature:
   - an atmospheric hero with a word-split headline (`data-words`);
   - three floating `.fcard` stat cards that count up (`data-count`);
   - a unit or waffle chart (`data-waffle`) for each count that has its own unit;
   - one matrix or diagram that shows the mechanism (for example roles by channel), not three icons in a row;
   - a scorecard `.band`;
   - `.panel` cards with the spotlight;
   - `data-reveal` on every section.
   Keep the hero atmosphere inside the brand palette. The one critique of the winning page was a neon sunset horizon that read as a consumer brand, not B2B data.
5. **Kit fingerprint gate.** Run this before calling the page done. It counts markup attributes only, because inlined `core.js` also contains these names inside selectors:
   `for a in data-reveal data-count data-waffle data-words; do printf "%s=%s " $a $(grep -oE "$a(=\"|[ >])" index.html | wc -l); done`
   - Pass: `data-reveal` at least 8, `data-count` at least 3, `data-waffle` at least 1, `data-words` at least 1.
   - A zero means a hand-written page. Rebuild it on the kit; do not patch it.
   - Calibration on the bake-off pages: the kit page measured 21, 12, 2 and 1, and both hand-written pages scored zero on all of the last three.
6. **At least two critique rounds.** Each round:
   - screenshot 1440 and 390;
   - open each screenshot in three bands (hero, middle, bottom) with the vision tool;
   - list the defects, fix them, and reshoot.
   Stop only when a round finds nothing worth fixing. One write followed by one look is not a design pass.
   **Tell the vision pass what is deliberate before you ask it for defects**, and ask for concrete breakage (clipping, collision, contrast, dead space, unequal panels). A critique given no intent reports the page's signature as the defect, so a night-into-sunset hero comes back as "generic B2B sunset" and tilted stat cards as "haphazard". Discount style objections unless the brief named them as wrong: fixing them away is how a page loses its identity and ends up reading as the plain one.

## What went wrong before (do not repeat)

The v1 LakeB2B case studies were called "really mediocre, so basic" by Deep: static, flat, one chart each, no motion, generic cards, a funnel that put accounts and contacts on one scale. A page that only restates numbers in boxes fails, however clean it is.

The first Onex partner page (Oct 2026) looked good but failed on basics Deep noticed at once:
- an invented logo (an orange tile with a crown) inside a white pill instead of the real logo file;
- a selected tab whose white text sat on a light pill in dark mode, so the selection could not be seen;
- an eyebrow with a short horizontal rule line before it, in spaced uppercase mono with dot separators. Deep reads that pattern as a tell-tale AI sign.

## Hard rules

1. **Never invent a number.** Every figure comes from the evidence (vault client folders, the Case Study Library doc, a confirmed source). Arithmetic on stated figures is allowed (rates, shares, multiples) and is labeled as computed. Anything marked Verify first, Internal only or Skip stays out.
2. **Anonymize clients** by industry, size and region. Never name an outside delivery vendor; vendors are "we" or "our team". A client works with LakeB2B or SPAN, never both. Do not name the client's target accounts either.
3. **Zero em dashes and en dashes** anywhere, including titles, chart labels, date ranges and the PDF text. Check: `grep -cP '\xe2\x80[\x93\x94]' file.html` prints 0, and `pdftotext file.pdf - | grep -c` on the same two characters prints 0.
4. **Full width.** Content runs to `--maxw:1600px` with a fluid gutter. No narrow centered column with dead space either side.
5. **Client-reported lines are labeled as client reported**, and a paraphrase says it is a paraphrase.
6. **Respect timing holds.** A case with a pending client decision carries a red HOLD pill in the nav and a HOLD suffix in its file names until the date passes.
7. **Look at the output.** Screenshots at 390 and 1440 are opened with the Read tool and critiqued before anything is called done.
8. **Real logos, no boxes.** Use the brand skill's transparent logo files, swapped full-colour on light grounds and reversed on dark grounds (carry both in a nav that changes ground on scroll). Never place a logo in a white pill, card or tile, and never draw a substitute mark. If only a boxed file exists, make or find a transparent one first.
9. **Derive the page's system from the mark when no brand system exists.** Most partners and prospects have no brand skill. Take the palette from the logo file itself (measure the dominant hexes), take one geometry cue (the corner treatment, the recurring dot or ring), and ship a third internal file that records the tokens and the asset's source URL, so the derivation is auditable and the next page in the set matches. Inventing a palette and calling it theirs is the failure this rule exists to prevent.
10. **No AI-tell ornaments.** No short horizontal rule or dash line before an eyebrow or label. The hero eyebrow is plain sentence-case text ("Champions Group and Onex, after our call on 7 October"), not spaced uppercase mono with dot separators. Keep mono uppercase only for small data labels inside panels, and use it sparingly. An eyebrow is a label for what follows, so a question or a hook above the headline reads backwards: put the headline first and let the eyebrow beneath it carry the framing. Superscript citation markers (`<sup>1</sup>`) next to claims are an AI tell as well, since no ad reader ever resolves them: fold the source into one muted line under the hero ("Industry figures: NAPEO, PEO Industry Footprint 2026") that links to the full sources section.
11. **Selected states read in both themes.** Tabs, toggles and segmented buttons take a dedicated token pair (light: ink fill, white text; dark: brand fill, ink text) plus an accent underline or ring. Check the selected state in the 390 dark screenshot.
12. **Build the interactive section as a semantic control, then prove its behaviour.** Filter pills, tabs and the rail are a `radiogroup` with roving focus, a live count of what is shown, and a selected fill that reads in both themes; a travelling reading line and a click lock on the rail. Behaviour rules and tested vanilla ports live in `frontend-design/reference/interior-rules.md`. Prove them with console probes, not screenshots: the selected fill's rect against the selected button's rect at every width, clicks in rapid succession, the copy failure path, and a reduced-motion pass.
13. **Spotlight cards are standard.** Every `.panel` (and any card you add with class `gc`) carries the pointer-following spotlight and lit hairline from `references/spotlight-card.md`; the kit already wires it. Stat cards (`.fcard`) keep their tilt instead, never both. Brand hue comes from the brand skill via `--gc-base`; touch and `?static=1` get the plain card.
14. **A `.timeline` inside a `data-reveal` panel never draws its line.** The kit animates the line and dots when the `.timeline` itself receives `.in`. Either put `data-reveal` on the timeline, or add `.motion [data-reveal].in .timeline:not(.in)::after, .motion [data-reveal].in .timeline:not(.in) .tstep::before{transform:none}`. Assert it in the browser pass by reading the pseudo-element transform, since the text renders fine without the line.
15. **Hide the fixed nav before element screenshots.** A fixed nav paints into every section capture and reads as clipped headings and overlapping panels in review. Inject `.nav,.progress{display:none}` for the section shots, and confirm any reported misalignment by measuring the DOM before changing CSS.
16. **An offline brief overrides the kit's Google Fonts link.** When the brief says "opens from disk", "no CDN" or "no network requests", inline the brand fonts as base64 woff2 `@font-face` (subset to the glyphs used) and remove the Google Fonts `<link>`. Prove it in the browser pass with zero entries in the network log. Reporting Google Fonts as "the only external request" fails that acceptance line; it is not a caveat.
17. **Every file the brief names gets built, under its name.** If you fold a named deliverable (a speaking script) into another page, that is a scope change: record it as a decision for Deep and keep the review request, rather than closing the card.
18. **The skill chain applies at every deadline.** A short fuse is a reason to run the chain in this lane instead of queueing a card, never a reason to skip it: this skill plus the brand skill plus 21st.dev sourcing plus `visual-verify`. Hand-written HTML that ignores the kit is a failure Deep names immediately, and it costs less to start from `kit/` than to rebuild from scratch after the complaint. Check the clock, decide in one line whether you build it here or route it, then build it by the skill either way.
19. **Fan-in and fan-out connectors anchor on distinct heights and run as cubic curves, never one shared midpoint.** Recipe, geometry and the post-build probe: `references/diagram-connectors.md`. A quadratic form with a single midpoint crosses when two links enter one node from opposite sides, ships looking fine, and gets reported as fact by a vision pass.

## Inbound enquiry pages

When the page's job is to turn curiosity into a contact (opportunity pages, process and FAQ explainers for a new offer), the hard rules above apply plus these:

1. **The page collects nothing.** The controls summarize broad, non-sensitive categories into a message the visitor reviews: no file input, no upload, no form POST, and the page says so on its face. Raw records, customer names and personal details must not fit into any prefilled text.

   When the page's job is ad landing conversions (Google/Meta traffic arriving to request a briefing), the marketing capture form follows different rules: name, work email, phone, and one qualifying select only, with any extra field cut unless it changes the reply; capture the domain from the email instead of asking for the company; reject free-mail addresses (gmail, outlook, yahoo, icloud, proton, zoho, yandex, gmx, mail.com, hotmail, aol, me.com, live, msn, inbox, fastmail, tutanota, hey, yandex.ru, 33mail, guerrillamail, tempmail, sharklasers and their TLD variants) on blur and on submit, never server-side-only; hide the "specific provider" text input until its option is chosen so a default submission cannot claim a provider nobody typed; and make every data row on the page a button that sets the select and reveals the matching input, because the visitor who just read the row knows exactly which competitor they mean. State the counts the form will unlock in its subhead.
2. **Prepare, hand off, never send.** Ship a mailto draft plus a copy action. Copy failure degrades to auto-selected text with a retry and a status line stating that nothing was sent. There is no "Send" button the page does not own.
3. **Answer legitimacy before you sell.** Permissions, ownership, onward use, deletion, fees, pricing and the no-match outcome each get a direct FAQ answer; a young market is labelled as developing, and no line promises a price, a buyer, anonymity, or removal from data a model was already trained on.
4. **Publish gate: three approvals, not one.** A purpose-specific privacy notice covering this enquiry (a marketing policy written before the offer existed does not cover it), a named owner and routing for inbound enquiries, and the fee policy. Until all three exist the files stay local and the handoff says so plainly.

## Step 1: Evidence and brand

- Gather the numbers and their sources into a short evidence table (figure, source file, allowed or not). Read the raw client files for per-row data the chart needs (per account, per market, per send).
- Brand: infer from the client or ask once ("which brand?"). Load that brand skill (`lakeb2b-brand-guidelines`, `span-brand-guidelines`, `ampliz-brand-guidelines`, `metricfox-brand-guidelines`, `champions-group-brand`) and lock its colours, fonts and logo files. When locking the palette, compute the accent's text-safe variant for small text on white in the same pass: brand accent fills typically measure near 3:1 and fail the 4.5:1 floor, so darken the accent until it clears (same luminance maths as the audit, e.g. Champions #F26722 becomes a text-safe #A8400C at 6.2:1) and route every small accent-coloured label through the dark variant, keeping the original for fills, bars and large display text. Data claims use LakeB2B figures (800M+ contacts, 25+ years, 189 countries). No brand named means the neutral theme in `references/templates.md`.

## Step 2: Pick the template

Propose one template from `references/templates.md` in a single AskUserQuestion, recommended first: Case Study, Campaign Report, Partner Pitch, Event Recap, Market or Data Snapshot, Decision Session for a meeting that must end with decisions locked (Executive One-Pager routes to its own skill). Skip the question when the request names the format. A page that follows a meeting with a partner uses Partner Pitch in check-in mode: what each side brings, decisions, the agreed plan with a cost calculator where prices were quoted, how success is judged, a tickable "before next call" list with owners on both sides, and the questions for the next call.

## Step 3: Source the components (21st.dev, then MicroKit)

1. List the 3 to 5 components the page depends on (see the catalog in `references/components.md`).
   Then pick the build path, because 21st.dev components are React and the two paths install differently:
   - **Static HTML (the default, kit-based):** the shadcn install path does not apply. Port the component to vanilla CSS and JS against the kit's tokens, credit the id in a CSS comment, and state in the report that a vanilla port was used. Full recipe: `frontend-design/references/21st-vanilla-port.md`.
   - **React app (when Deep says "use 21st native components", or when a Vite scaffold already exists):** keep the components as real React instead of porting them. `npx shadcn@latest add <url-or-slug>` and `npm install <slug>` in turn; when the registry rejects an install, add the component's own code file directly from its 21st.dev page, credit the id in a comment, and say in the report which route you used. Build gates and type pitfalls for this path are in `references/react-build.md`. The gate and the evidence rules are identical on both paths: every number still traces to the evidence table, and the page still goes through Step 6.
2. If the 21st.dev MCP is connected (tools `search`, `get_inspiration`, `get_component`, `search_logo`), run `search` for each with the catalog query. Pull code with `get_component` for the ones you will use (`get_usage` shows the live quota; there is no fixed cap). Port the React and Tailwind code into the kit's vanilla files and credit the id in a CSS comment.
3. Pick the micro-interactions from `references/micro-interactions.md` (MicroKit patterns, already ported in the kit): label swap and arrow slide-through on buttons, glow follow on the primary CTA, edge shine on the ghost button, spotlight rail on step lists, tilt and sheen on stat cards, animated row reorder on sortable tables. Then widen the set with the `scroll-journey-kit` skill (letter swap on nav links, magnetic primary button, sliding pill on any filter or tab row, spotlight cards, split headlines, section rail): at least six distinct effects per page, different on different elements.
4. If the MCP is not connected, say so in one line and continue with the kit. Never write an API key into a file, page, or the vault.

## Step 4: Write the copy, then gate it

- Headline states the result with its number ("8 of 10 leads delivered into US manufacturers."). Lead is one or two plain sentences: who, what they needed, what we did.
- **The fold is measured, not styled.** Deep's recurring complaint on ad landing pages is that the first screen is wordy and the type is small and undistinctive, so budget the hero in lines and pixels before writing it: headline at display size with `clamp()` topping out around 68px desktop and near 40px on mobile, lead capped near 14 words desktop and 22 mobile, at most three proof bullets, one callout. Then measure the fold before shipping: the hero's copy column bottom lands within a few percent of the first viewport's content box at 1440x900 and 390x844 (probe `getBoundingClientRect().bottom` against `innerHeight` with the form or CTA card in the same grid). The kit's `.hero h1` is `clamp(2.6rem,6.4vw,6.4rem)`, which renders 92px at 1440, so override it in the page CSS (`clamp(2.5rem,4.7vw,4.25rem)` lands at 68px) and read the computed `font-size` at 1440 in the browser pass. A size change moves every line break, so after the override, read the headline's words per line (one Range per word, grouped by top) at 1440 and 390, and bind any split phrase with `&nbsp;` (`a&nbsp;month`) so no line ends on an article or a preposition. Body copy is cut, never shrunk: a hero that fits only because the type got smaller is the complaint that started the revision. Keep grey paragraphs off the first screen entirely, and any source line above the fold is one muted link row, not a sentence of prose.
- Section headings are assertions. Step titles are verbs. Captions say what a mark means.
- The closing line is the most concrete fact on the page, not an aphorism; its final clause is greyed.
- Run `no-ai-slop` in Gate mode on every line (and `slop_lint.py` from the vault when mounted). No binary contrasts, colon reveals, fragments, kickers, puffery or banned words.

## Step 5: Build with the kit

Section order for a Case Study: sticky nav with the real logo on the page ground, case label, industry chip and primary button; scroll progress bar; atmospheric hero with staggered headline; three floating stat cards with count-up and comparator chips; client strip; split sticky challenge and approach; the main visual section (two or more panels on their own scales, a table where rows exist); Paddle stat band; closing line; CTA panel; footer.

- Charts follow `references/charts-tables.md`: unit charts for counts, two scales when units differ, values on the marks, computed rate columns, sortable tables.
- Motion follows `references/motion.md`: one load sequence, reveals on scroll, `prefers-reduced-motion`, `?static=1` export mode, final values in the HTML.
- Mobile at 390: one column, cards stack straight, 44px tap targets, no horizontal overflow, tables drop the inline bar column.
- Text tables (milestones, open items, they say and you say) take `class="data prose"` with plain `<th>` text and no `data-sortable`. Sorting is for tables of numbers: on a text table the sort arrow reads as stray punctuation, and the short first and last columns must stay on one line.
- A pair of text cards uses `grid-2 even`. The default 7 to 5 split is for a chart beside a note and leaves one card with a void. Put tags in a bare `<div class="tags">` so the kit pins them to the card bottom.
- The internal page for Deep is never a showcase case. His call script is the run-of-show page in `celsus-client-call-prep`; this kit is for pages the counterparty sees.
- **A title and its status label are both inline by default.** A mono uppercase label appended after a title span (RECOMMENDED, DEEP'S CALL, HOLD) concatenates into the title's last word with no visual break, so force `display:block` on both the title and the label with a margin between them whenever a row pairs a heading with a follow-up tag. Confirm with `getComputedStyle(...).display`, not by reading a low-resolution screenshot of the row.
- **A flow or relationship diagram needs a second rendering, not a scroll box.** An SVG with `min-width: 720px` inside `overflow-x: auto` keeps the labels legible but pushes the page sideways on a phone, and a vision pass reads the clipped right edge as broken layout. Render the same steps twice: the drawing above 720px, and a stacked list below it (numbered cards, the current step accent-bordered) toggled in a media query, both carrying identical content. A diagram a reader scrolls sideways to finish is a diagram half the readers never finish. The same treatment applies to any multi-column stage (input cards, a hub, output cards): measure it in JS against the container rect, hide it below the breakpoint, and show the list.
- **A tab or filter row that fits at 1440 wraps at 390, and a travelling indicator cannot follow it.** Put the sliding pill or underline in a media query that hides it, let the buttons flex to full width with `text-align:left`, and draw the selected state on the button itself (fill plus accent inset bar) so selection still reads on one row per option. Assert it with `getComputedStyle(tabInd).display === 'none'` and a screenshot of the tab group alone at 390, since the audit measures tap targets and does not notice an indicator parked under a button that moved.
- Scroll depth: use the `scroll-journey-kit` for the atmospheric hero (glow horizon, word-by-word headline) and give every page one interactive section (a filter or toggle that re-cuts a chart, a hover readout tied to a real row). Static exports (`?static=1`, PDF, PNG) skip pinning and show every end state.
- **A travelling slider must never animate `width` or `height`.** The audit flags it as a layout-per-frame failure and it stutters. Keep the thumb full-size over the control with the button copies inside it, and animate `clip-path: inset(top right bottom left)` computed from the selected button's `offsetLeft/offsetTop` plus its size against the root's inner box. The fill then lands pixel-exact at every breakpoint, including a wrapped two-row pill group, while only a paint property moves. The same clone layer gives you the selected label colour and accent for free. The audit also fails any small checkbox or radio on tap-target grounds: size it to 24px on pointer and 44px below 760px, with `font-size: 16px` so iOS Safari does not zoom on focus.
- **Evidence links live in a chip row, not in the prose.** A page that cites URLs (an audit, a teardown) fails the 390 tap-target audit once per inline link. Keep the sentence as plain text and end the card with one labelled row of link chips (`min-height:44px`, mono, `overflow-wrap:anywhere` so a long path breaks at a hyphen, never `word-break:break-all`, which strands one letter on its own line). Pin the row with `margin-top:auto` in a flex-column card.
- **The PDF is printed in print media with the grids unstacked.** `emulate_media('screen')` discards every `@media print` rule, and Chromium ignores `break-inside:avoid` on grid items, so cards get sliced at page edges. Leave print media on, set the card grids to `display:block` in `@media print`, add `break-inside:avoid` to cards, tables and the footer, then read a contact sheet of the pages for a sliced box or a near-empty last page.
- `python3 build.py <ids>` writes the standalone HTML and the Artifact fragment and fails on any dash.

## Step 6: Verify

0. The kit fingerprint gate from Start here passes. A page that fails it does not enter the checks below.
1. `python3 shoot.py <slug> --export` for each page: overflow 0 at 1440, 1280 and 390, `layout probes` none at every width (short cells that wrapped, stacked blocks that touch), no small tap targets, zero console errors.
1a. A downscaled full-page shot hides wrapped cells and collapsed gaps: Deep found both on a page that had passed a full-page vision check. Screenshot every table and card row at viewport size, 1280 to 1390 wide because his Chrome runs a sidebar, and read those shots before calling the page done.
2. Open the 1440 hero, the 1440 full page in two halves, and the 390 full page with the Read tool. Check: hero headline wraps in three lines or fewer, cards overlap the hero edge cleanly, no label collides on any chart, no orphaned single tile or dot row, table columns fit their panel.
3. Check one motion frame mid-scroll (bars and dots mid-animation, spy rail on the active step) and one hover state per micro-interaction.
4. Claim audit: every number on the page traces to the evidence table; computed numbers are right.
5. Basics audit: real logo with no box in both nav states, selected states visible in the dark screenshot, no rule line before any eyebrow, no spaced-mono hero eyebrow.
6. The Paddle bar. Would Paddle ship this? If a section is a box of text with a number in it, add the visual that proves it or cut the section.

## Step 7: Deliver

1. Publish each page with the Artifact tool (title is the page's 2 to 4 word name; one-sentence description; republish the same file path to keep the URL).
2. Unless the brief's do-not-touch list covers the vault (then skip this step and name the vault save as a decision for Deep in the handover, because a copy written against the brief goes stale on the first rework and can be sent by mistake), save to the vault beside the client or entity material (for LakeB2B: `Atlas/Context Docs/Lake B2B/Case Studies/v2/`; for meeting pages: `Calendar/Meetings/`): standalone HTML, one-page PDF, 2x PNG, plus an index note listing live links and status (ready, hold, do-not-send conditions). Copy from the audited build output and assert SHA-256 equality on the destination, so the path you hand over is provably the bytes the audit ran against. That assertion holds for the HTML and the 2x PNG, which are byte-stable, but not for the PDF: `shoot.py` embeds a creation timestamp, so every re-run of `--export` writes different bytes. Copy the PDF once and hash it after the final copy, or cite the HTML hash plus the PDF's content checks (required strings, leak and dash greps) instead. A PDF hash carried over from an earlier run does not match the delivered file, and a reviewer reading it as tampering on a correct deliverable costs a rework cycle.
3. The message to Deep is two lines: what shipped, and the one decision he needs to make.
4. **No internal id in the artifact.** A build or fix script must not stamp the task id, ticket id or branch name into the page, not even as a CSS or HTML comment: the HTML is the client-facing file, it gets forwarded and read at source, and the sweep for internal citations covers the source, not just the visible copy. Keep the reference in the sibling note or the handoff metadata.
5. **A rebuilt page supersedes every copy already handed over.** Re-run the full gate set on the rebuild and re-copy the new bytes to the file of record, then say in the reply which file to attach. An older copy sitting where Deep already grabbed it (his Downloads, a previous MEDIA: handoff) is the one he forwards, so name it as stale rather than leaving two live versions of one page; overwrite a copy outside your control only with his say, and never report the update as done until the rebuilt bytes are at the path you name.

## Deriving from a named reference build

When Deep says to base the page on a named reference (a brand's showcase, a previous meeting page), load that reference's file and lift its structure, not just its palette: section order, hero treatment, which sections carry the proof, and the card and chip patterns. Then rebuild it against the current job: the copy, the numbers, the brand logo files and the components still come from the evidence in this session, so a reference for a data-services page becomes a prospect page by keeping its skeleton and replacing every claim. State in the report which reference you built from and what you deliberately did not copy.

## References

`references/components.md`, `references/react-build.md`, `references/charts-tables.md`, `references/motion.md`, `references/micro-interactions.md`, `references/spotlight-card.md`, `references/templates.md`, `references/engine-extraction.md` (turning one delivered page into a reusable engine with a fictional sample client), `references/diagram-connectors.md` (connector geometry for hub-and-spoke and beam diagrams), and the kit README at `kit/README.md`. When they are not in the account copy, read them from the vault at `Other/Skills/showcase-page/`.

## UI libraries

<!-- ui-library-picker -->
Before step 3, run `ui-library-picker` for each React component. Static HTML builds port from the picked library's source and credit it in a comment; React builds install through the shadcn CLI. Landing-style set pieces (marquee, beams, bento, globe) come from the design layer, one accent per page.
