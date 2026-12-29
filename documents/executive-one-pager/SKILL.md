---
name: executive-one-pager
description: "Distills meetings, transcripts, documents, decks, or a week of workstreams into ONE decision page: verdict and asks on screen one, evidence as visuals, built beautiful on the showcase kit with live signature blocks, hard length budget, mobile-first, light and dark, brand colours locked, published as an Artifact. Trigger on one-pager, exec one-pager, executive summary page, condense this into a page, follow-up one-pager, leave-behind, turn this into HTML, talking points, slide-by-slide, prep someone for this deck, weekly readout, walk Chief through my work, status page for the chairman, make the one-pager premium, it looks basic."
---

# Executive One-Pager

Absolute no-nos: Champ's 21 signs of AI slop, in `design/skills/design-director/references/ai-slop-signs.md`. That list beats anything below, including named styles and references.

**Design references (Champ).** Before you pick a hero, effect, component, library or style, open the Design Reference Library in Notion (search for that title, it sits under Mission Control). Read its house rules, query its "Design references" database by product, type and Champ's verdict, and check "Code reuse" before you copy anything. If you cannot open it, use the `design-director` house rules and say the library was not checked.

Entry point: `research-to-visual` picks the format and writes the verdict brief; load this skill after it for the one-pager craft (length budget, fold test, Artifact publish). Siblings: `visual-report-builder` (Report), `showcase-page` (Showcase).

A decision-maker opens this on a phone, between meetings, and gives it ninety seconds. In that time they learn three things: what the answer is, what the numbers say, and what you want them to do. Everything else is evidence they can open if they choose.

One test judges the page: **cover everything below the first screen. Can the reader still act?** If not, the page failed, however good the rest looks. A second test sits beside it: **is it beautiful?** People do not read pages that are not.

A page that must explain HOW a physical mechanism works (rate limiter, pipeline, verification gate) can carry an `anatomy` isometric figure: read `references/mechanism-figure.md` before building one.

Before briefing and at final review, use `references/visual-benchmark.md` to compare a playable Claude or Champions reference with the opening, first interaction and next section. Include the checks in the frontend brief.

## What went wrong before (do not repeat)

**A format conversion is still a design task.** When Deep asks for HTML from a run sheet or Markdown note, distill it into visual evidence, ownership and decision structures before styling. A polished contents rail plus verbatim paragraphs is not a visual executive brief, even if it uses a real 21st.dev component and passes accessibility checks. Read and render a relevant prior branded showcase, borrow its hierarchy and section rhythm, and put exhaustive source detail in closed disclosures. Choose 21st.dev components for the information interaction, not just the navigation. Prove the first-screen answer and ask, default-rest height, source-preserving detail, and honest unknown states.

- **Too long.** Early outputs ran 6,000 to 9,500px on desktop and up to 17,000px on a phone: ten to twenty screens of editorial prose under a one-pager's name.
- **Generic look.** The September 2026 readout for Chief shipped as an orange-gradient hero, a four-up stat grid, and eight white rounded cards with a pill in the corner. That is the default every generator produces. It happened because the skill said "pick a style from another skill", and under time pressure the builder picked nothing and fell back to the template.
- **Plain and bland, again (7 Oct 2026).** The Corporate Marketing Weekly run sheet shipped as hand-rolled CSS: system-feel fonts, flat bordered boxes, a 12px rail, no hero, no motion. No design skill was loaded before writing it. Deep: "this looks so boring... very plain, very bland." The rebuild on the showcase kit (hero in brand orange, floating tilted stat cards, ask cards with rails, drawn charts, waffle of 309 sites, sortable tables) is the bar now, with its hero redrawn in flat colour: the original sky used fades, clouds and stars, which are now banned. Worked example: `Other/Skills/executive-one-pager/examples/marketing-weekly-showcase-build.py`.
- **Numbers with no comparator.** "9 active workstreams" and "5 open P0s" told the reader nothing.
- **The headline over-counted.** It said three items needed a call; the third item said it needed nothing back.
- **Topic labels for headings** ("LakeB2B client campaigns"), text cards with one progress bar between eight of them, and no ask with an owner.

The rules and the house kit below exist to stop each of those.

## Three modes

- **Summary** (default): one distilled decision page from a meeting, document, or thread.
- **Presenter**: the source is a deck and the reader must deliver or sit through it. One-screen verdict, then a slide-by-slide walkthrough. Trigger on "talking points", "script for each slide", "slide-by-slide", "prep [someone] for this deck".
- **Readout**: a status walkthrough across several workstreams for a boss, chairman, or board ("walk Chief through my week", "weekly readout", "status page"). The verdict is what needs the reader; the body is a status board, the next seven days, and what was settled.

## Hard rules (non-negotiable)

Rules 1, 3, 5, 6, 13 and 17 protect the reader's decision. When the budget forces a trade they win, and the craft rules give way first.

1. **Verdict on screen one.** At 390 by 844 the first viewport holds the headline (the answer, not the topic), up to three numbers with comparators, and the first ask. A number earns the verdict only if a different value would change what the reader does; progress that needs nothing from them belongs in its section. Summary and Presenter carry one ask; Readout carries at most three.
2. **Length budget.** Summary and Readout: at most five sections after the verdict, at most 3,000px tall at 1440px, at most 6,500px at 390px. Presenter: the runway before the slide cards is one desktop screen; each slide card is at most 260px tall collapsed. A request for "all the details" (a forwardable brief, a checklist the recipient sends to a third party) is the one stated exception: a bilingual line list cannot fit the budget without gutting what was asked for, so ship the detail and report the measured heights with the rule you relaxed. The deviation is a decision, not a licence: the budget still governs every page nobody asked to be exhaustive, and the fold test still governs all of them.
3. **Assertion headlines.** Every section heading is a full-sentence conclusion the reader could repeat in a meeting ("Three of nine are blocked, and each one has a known unblock."), never a topic label. Headlines end with a period.
4. **Visual first, text second.** Every section leads with a visual derived from the content (status mix bar, aging bar, tick strip, rail, split, tree, before/after bars) and carries at most three lines of text. Removal test: if deleting the visual loses no meaning, it is decoration.
5. **Numbers carry comparators.** Every figure sits beside a target, a deadline, a prior period, or a share of the whole ("2 of 30, 19 days left"). Simple arithmetic on stated figures is allowed (28 to go, about 1.5 a day); extrapolation is not. A caveat that changes how a number reads sits beside it ("2 of 30 delivered, neither has a confirmed time"), never behind a disclosure.
6. **Claim audit.** Every count in the headline or lead equals what the page renders: asks, blocked items, workstreams. An FYI item never sits in an asks list; it gets its own "FYI, no reply needed" line. The words match the work as well as the count: a handoff ("send the deck") is not a decision, so one decision and one handoff are named as two actions, never headlined as "two decisions".
7. **The accent means the reader.** The brand colour marks only what the reader must act on: the ask panel, the headline phrase that names their decision, the "on you" status. Progress bars, charts and decoration use ink and neutrals.
8. **Status is shape plus colour.** Blocked is a square, on the reader is a diamond, moving is a half-filled ring, on track is a dot, done is a check. Colour confirms; shape carries.
9. **Progressive disclosure.** Detail (quotes, per-account paragraphs, objection answers) sits behind native `<details>` toggles that default closed. A disclosure that is not itself a data row is named for the question it answers ("How was the delay calculated?"), so each click is a choice to learn one thing. The page is fully readable at rest: no content parked at `opacity:0` waiting on a scroll observer.
10. **Mobile-first, both themes.** Base CSS targets 390px (single column, 16 to 17px body, 44px tap targets, no horizontal overflow); `min-width:860px` adds columns. Light palette on bare `:root`, dark tokens under `@media (prefers-color-scheme: dark)` guarded by `:root:not([data-theme="light"])`, repeated under `:root[data-theme="dark"]`. `body` paints its own background.
11. **No em dashes, no en dashes**, anywhere, including headings, labels and date ranges. Use commas, periods, colons, "to", or a slash in mono labels.
12. **Never name a delivery vendor to a client.** Vendors are "we" or "our team" in client-facing pages. A client works with Lake B2B or SPAN, never both; strip the other. Internal readouts for Chief may name vendors.
13. **No invented specifics.** No dates, durations, effort estimates or causes that the source does not state. "Restore this week" never becomes "by Fri 18 Sep"; "small task" never becomes "a few minutes".
14. **Full width, never a narrow column.** The page container runs to 1440px with a fluid gutter (`clamp(16px,4vw,64px)`). Deep dislikes pages that sit in a narrow centered column with dead space either side.
15. **Interaction carries meaning first, polish second.** Before any hover work the page has the interactions that change what the reader knows or does: a reply control on every ask (rule 17), each verdict number one tap from its source line, an option choice that rewrites the consequence line from stated figures, a status mix bar that filters its rows. Then every interactive element gets a hover and focus response from the shared micro-interaction set, and the evidence visuals animate to their values once (transform only, see rule 9). All of it degrades to a readable page at rest and in `?static=1`. A flat page with boxes of numbers fails the "would Paddle ship this?" bar in Phase 6.
16. **Spotlight cards are standard.** Every card-type block (settled, option, risk, quote and slide cards, boxed number cells) carries `.gc`: the stretch of its border next to the pointer turns solid ink, from `references/spotlight-card.md`. Neutral only, since the accent belongs to the reader (rule 7). The ask panel, hairline rows and the verdict band do not take it.
17. **The reader can answer from the page.** Every ask carries the exact action as a verb phrase, reply controls with the answer already written (one per real option), and a default line saying what happens with no reply. Where the source states them, add the cost of waiting and the strongest objection with its answer. The default and the cost come from the source or from Deep, never from the builder (rule 13). Urgency argues for deciding, never for one answer: "42 days overdue" is a reason to decide, not a reason to say yes. No invented deadlines, scarcity or social proof. The page ends on the ask (a sticky ask bar on phones), not on a footer of caveats. A sticky bar that covers the reply controls fails the same rule it serves: hide it whenever the ask panel itself is in view (an IntersectionObserver on the ask block), so screen one shows the ask heading and every reply button unobstructed, and bring it back only once the reader has scrolled past the panel. Contract, snippets and the mechanism table: `references/persuasion-and-response.md`.
18. **Beautiful by default.** Run the Beauty bar below on every page, every mode, before writing any CSS. A page built without the showcase kit and the design passes does not ship, whatever its content.
19. **Considered, not static.** Every interactive element has a hover and focus response from the shared micro-interaction set, and the evidence visuals animate to their values once (transform only, see rule 9). A flat page with boxes of numbers fails the "would Paddle ship this?" bar in Phase 6.

## Beauty bar: standard procedure for every one-pager

Load these skills, in this order, before writing a line of CSS. Say in one line which ones ran.

1. **Brand skill** for the reader's entity (`champions-group-brand`, `lakeb2b-brand-guidelines`, `span-brand-guidelines`, `ampliz-brand-guidelines`, `metricfox-brand-guidelines`). Colours, fonts and logo are locked.
2. **`showcase-page`**: copy its kit from this repo (`design/skills/showcase-page/kit/`: `core.css`, `core.js`, and the `field()` and `horizon()` pieces in `build.py`) and build on it. A vault copy that still has `stars()` and `clouds()` is out of date. Never hand-roll a bare stylesheet. Retune the kit's tokens, horizon colours and shadows to the brand (Champions Group recipe below).
3. **`frontend-design-pro`**: run its shared steps (21st.dev components when connected, MicroKit micro-interactions), then the `ui-polish` pass on the built page.
4. **`design-trends`**: diagnose, at most two trends (executive and internal: hyper-bold type dominant, restrained depth supporting), name a two-behaviour motion signature (default: hero words rise, chart lines draw), logo-cover test.
5. **`visual-verify`** or the Phase 6 script as the closing gate.

Every page carries these components unless the content truly lacks the material:

| Component | From | Notes |
|---|---|---|
| Sticky nav with wordmark, occasion chip and a colour-fill button | kit `.nav`, `.mk-glow`, `swap()`, `ARR` | wordmark swaps for light once past the hero |
| Flat-field hero with a solid horizon in brand colours | kit `.hero` with `field()` and `horizon()` | headline words pre-split into `.w` spans (put highlight classes on the spans; do not use `data-words` with inner HTML) |
| Three floating tilted stat cards bridging hero and page | kit `.floaters .fcard` | count-up ends on the stated value; comparator chip; a mini bar or segment bar from stated numbers |
| Ask cards (the verdict asks) | `.ask-card` in the worked example | diamond glyph, owner and due line, top rail grows on hover |
| Sticky split with a spotlight step rail for any sequence | kit `.split`, `.steps` | run of show, process, timeline |
| One real chart per evidence section | drawn SVG with `pathLength` line draw, flat area fill, a still ringed endpoint with its value beside it, values on marks | two scales when units differ |
| Unit or waffle chart for counts of things | kit `.waffle` or `.sites` in the worked example | one dot per item |
| Sortable hairline tables with inline bars | kit `table.data[data-sortable]`, `.ibar` | status as shape glyph plus label |
| One dark callout band | kit `.callout` | the items on the reader, with aging bars |
| Closing line and CTA panel | kit `.closing`, `.cta` | the most concrete fact; CTA is the real next action (join link, reply) |

**Live signature blocks (Systra, ported).** Every one-pager uses at least two of these where the content has the material. They are ported from Systra Tools to plain HTML, CSS and vanilla JS (no React, no framer-motion). Markup, CSS, JS and rules: `references/systra-blocks.md` (worked example: the GBG kick-off one-pager, 14 Dec 2026). Never load Systra's images or link systra.tools.

| Block | Use it for | Leave it out when |
|---|---|---|
| Animated highlight text | One summary paragraph near the top: 3 or 4 key phrases (the target, the rule, the ask with its date, the go-live). Each phrase draws its icon on hover or focus and shows a one-line fact; Enter or click jumps to the section that proves it. One paragraph per page, 4 highlights at most, each 28 characters or fewer. | A phrase has no fact or section behind it. |
| Floating cluster stat | The page's one headline number. Big number in the centre, claim line under it, source in small type, four photo and card clusters that spread and drift on scroll. Cards show real state: tick only for done, hollow ring for next, the word "Waiting" with the name for waiting on someone. | No sourced number deserves a whole section, or the only number is a projection. Never flip a card's state on a timer. |
| Photo metric cards | Three numbers that each have a shape over time. Number and unit top left, tag top right, a self-drawing curve, one plain sentence at the foot. | A metric has no series. A plan curve is fine when the sentence says it is the plan. |

Rules for these blocks:
- Every number has a source you can name (deck slide, work order, dated mail, CRM). Simple arithmetic on stated figures is fine; extrapolation is not. No real figure, no card.
- Client-facing pages: no vendor names, no internal issues, no figures the counterparty has not already seen.
- Images: the counterparty's own photos only when cleared; otherwise generated images in brand style (quote credits, get Champ's yes first) or drawn SVG in brand colours. Inline everything; Artifacts block remote images.
- Content reads at rest. Motion classes go on the root only when JS runs, motion is allowed and `?static=1` is absent. Count-ups end on the value already in the HTML. The cluster stage moves only at `(min-width:1024px) and (pointer:fine)`; below that it is a still two-column grid. `prefers-reduced-motion` puts everything at its end state.
- Highlights work without JS: `<span class="hl" tabindex="0" aria-describedby>` with a `role="tooltip"` shown by `:hover`, `:focus-visible` and `.on`.
- `@media print` forces end states, opens every `<details>`, hides tooltips and prints the highlight facts as a numbered list.

Hero headline at 1440 wraps in three lines or fewer; at 390 in five or fewer. Reveals are transform only (override the kit: `.motion [data-reveal]{opacity:1;transform:translateY(18px)}`) so the page reads at rest.

**Champions Group retune of the kit** (copy into the override block after `core.css`):

```css
:root{--paper:#FFFFFF;--sand:#F4F4F5;--ink:#1A1A1A;--ink-2:#3B3632;--mute:#6E655E;--line:rgba(40,24,12,.13);--line-2:rgba(40,24,12,.07);
 --night:#140A05;--purple:#B8420A;--magenta:#F26722;--red:#B91C1C;--gold:#FFB36B;--orange:#F26722;
 --brand-fill:#F26722;--tint:#FFE8D6;--hz-a:#F26722;--hz-b:#FFB36B;--hz-c:#FF8544;
 --f-display:"Inter Tight","Inter",sans-serif;--f-body:"Inter",sans-serif;--f-mono:"JetBrains Mono",monospace}
.panel,.gc{--gc-sat:0%;--gc-l:30%}
.cta{background:#F26722;color:#1A1A1A}.cta h2{color:#1A1A1A}.cta p{color:#1A1A1A}.cta::before{display:none}.cta .btn-ghost{background:transparent;color:#1A1A1A;border-color:#1A1A1A}.cta .mk-shine::after{background:#1A1A1A}
.hero h1{font-weight:800;letter-spacing:-.035em;line-height:.98}
```
The hero is the flat `--night` ground with a solid orange horizon, a peach line and a lighter orange half disc; the kit draws all three from `--hz-a`, `--hz-b` and `--hz-c`. Replace every purple rgba in kit shadows, tags and hover tints with the orange family, and use `--purple` (#B8420A) for small orange text on white. Display weight 800, never 900 (letters collide at tight tracking).

**Length.** Pages for an outside reader keep the Hard rule 2 budget. A run sheet for Deep's own internal meeting may run longer when the brief asks for many sections, but the verdict, three numbers and asks still sit on screen one, and each section still leads with its visual.

## Phase 1: Ingest and distill into a verdict brief

Sources: meeting summaries or transcripts (Zoom, Otter, Wispr, pasted notes), documents (md, docx, pdf), decks (pptx via the pptx skill; for a pdf export, page order is slide order), email threads. If the source is a meeting the user attended, check the connected meeting tools and vault triage notes before asking for notes. For Readout mode, pull from the vault when mounted: `TASKS.md`, `dashboard.html`, the relevant `/areas/` and Efforts notes, this week's daily notes and meeting notes. Judge freshness by the date a file asserts, never its mtime.

For long sources, delegate extraction to a subagent so raw text stays out of context. It returns a **verdict brief**, not a summary:

| Field | What it holds |
|---|---|
| Reader | Who opens it and who decides. Write for the decider. Presenter mode: the presenter. |
| Answer | One sentence. Becomes the headline. |
| Numbers (up to three) | The figures that would change what the reader does, each with comparator, source line, and any caveat that changes how it reads. |
| Asks | Summary and Presenter: one action, owner, date. Readout: up to three, each with owner, date (or "no date set"), and what it is paired with. For every ask, when the source states them: what happens with no reply, the cost of waiting, the strongest objection and its answer. |
| FYIs | Things moving that the reader should know about but not answer. |
| Evidence | Three to five points, each tagged with the visual that proves it. |
| Workstreams (Readout) | Per workstream: name, entity, status (blocked, on you, moving, on track, done), one-line state, key date, the unblock. |
| Settled (Readout) | Decisions closed this period, each with the before/after or structure it created. |
| What they said | Two to four verbatim quotes for the detail layer. |
| Options | For an open decision: two or three options with cost and risk, the recommended one marked. |
| Commitments | Next steps from each side with owners and dates. |
| Concerns | Objections raised; these become a risk visual, never an omission. |
| Per-slide content (Presenter) | Every slide: headline, copy, numbers and sources, the job the slide does. Skip nothing. |

**Verify before building.** Product, company and people's names get checked against public sites and sources Deep confirmed. Transcript-sourced names are suspect by default. In Presenter mode, cross-check deck numbers against any master or fact-verification doc; flag illustrative figures.

**Recover the prior version before rebuilding it.** When the request points at an earlier artifact (an old checklist, the last run's brief), search the vault, connected tools and session history before writing a line: a rebuild from memory cannot match what the reader already holds. When recovery fails, say so in one line in the report and label the page a rebuild, never the original.

**Source integrity, in this order.** A page that reports other people's numbers inherits their errors, so audit the source before the copy:

| Check | Rule |
|---|---|
| Deck arithmetic | Add the tables up before quoting the headline (channel splits, landing-page rows, per-market lines). A total that does not equal its own breakdown is a defect in the source; state both figures on the page rather than silently picking one. |
| Comparison period | If the deck never says what period its percentages compare against, label the figures "vs an unstated prior period" on the page. Never infer the window from a filename. |
| Cause claims | A metric that moved the same week as a change (nav, layout, form) is correlation. The page says "same week", never "because". |
| Outbound claims | Before writing "sent to N people" or "attached", re-read the actual record (sent item, draft, recipient list). Draft and sent look identical from memory, and recipient counts get overcounted. |
| "No record in the vault" | An absence line on the page ("no separate record found", "stated, not verified") needs a vault-wide grep for the subject in both word orders first (`grep -rn -i -E "ampliz.{0,80}video" Atlas Efforts Calendar TASKS.md`, then the same with `video.{0,80}ampliz`). Cite the hits or print the grep that came back empty. One prep brief called Deep's Ampliz video support uncorroborated while 49 lines recorded the asks and the work. |
| Relayed words | A line a coordinator reports ("she's comfortable with 10:30") is second hand. Label it "relayed by", never "her own words". Dates of a recording go in IST, once, in one form across the page. |
| Figures not re-measured | If the underlying system (analytics, SEO tool, CRM) was never queried, the footer says so. "As reported, not independently re-measured" is the minimum. |
| Targets and readiness | A figure the source states as a target, a plan or a readiness check keeps that label on the page ("working target", "start date agreed separately"). A real number that reads as a commitment or a launch trigger is an over-claim, the same defect as an invented one. |

**Finding the source.** To locate who sent a report, do not combine `$search` with `$orderby` (Graph rejects it) and do not filter on `from/emailAddress` when the sender is an internal display name. Filter on a receivedDateTime window instead, take `id, subject, toRecipients, isDraft, receivedDateTime`, and page with the returned `@odata.nextLink`. Attachments then come back as their Graph ids for download.

## Phase 2: Clarify (one round at most)

If brand, reader, or the ask is unknown, ask via AskUserQuestion in ONE round. Otherwise default: a meeting follow-up takes the brand that ran the meeting, the attendees as readers, the agreed next step as the ask. In Presenter mode, default the briefed person to the user or the most senior person on the invite who did not author the deck. Readout for Chief defaults to Champions Group brand, Docket treatment, internal.

**Brand step.** Infer the brand from the source or ask "which brand?" in the same round. Load that brand skill (`lakeb2b-brand-guidelines`, `span-brand-guidelines`, `ampliz-brand-guidelines`, `metricfox-brand-guidelines`, `champions-group-brand`) and lock its colours, fonts and logo before choosing a treatment. No brand named means the neutral theme in `references/templates.md`.

**Template step.** When the reader would be better served by a scroll page than a one-pager (a client case study, an event recap, a partner pitch), say so in the same round and offer the matching template from `references/templates.md`; those route to the `showcase-page` or `frontend-design-pro` skills.

## Phase 3: Choose the treatment, then the sections

**Treatment.** Showcase Brief is the default. Pick another house treatment only when Deep names it or the job clearly needs it (Cue Card for Presenter mode; Docket when Deep asks for a plain document look). Record the choice and the reason in one HTML comment at the top of the `<style>` block. Brand colours from the brand skill are locked and override treatment colours; if the brand skill names a typeface, headings and body stay in that family (a display cut of the same family is fine).

| Treatment | Job | Ground and structure | Type (Google Fonts) | The one bold move |
|---|---|---|---|---|
| **Showcase Brief** (default) | every one-pager unless Deep names another: readouts, meeting prep, follow-ups | the showcase kit: flat dark hero with a solid brand horizon, floating stat cards, white and light grey sections, white panels on hairlines | brand family; Inter Tight 800 display for Champions Group | the solid horizon and the three floating cards |
| **Docket** | internal readouts, chairman and board updates, internal review prep | near-white ground, 1px hairlines, 3 to 4px radii, a mono docket line over a 2px ink rule, rows instead of cards | Inter Tight 800 display, Inter body, JetBrains Mono labels | the ask panel as a solid brand-colour block with ink text |
| **Deal Room** | client follow-ups, leave-behinds, partnership pitches | white surfaces on a faint brand-tinted ground; one full-bleed verdict band in the brand's deepest colour | Schibsted Grotesk display, Source Sans 3 body, IBM Plex Mono labels (or the brand family) | the verdict numbers set huge inside the verdict band |
| **Cue Card** | Presenter mode | white ground; slide cards in deck order grouped by act, sticky slide-jump index | Newsreader for spoken scripts (upright, larger than the body), Inter body, JetBrains Mono slide numbers | script blocks as tinted cue cards the presenter can read aloud |

Spend boldness in one place and keep the rest plain. If the source deck has a locked brand system in the workspace, match it so the brief looks like the deck it serves. Do not reuse the previous one-pager's treatment and layout for the next one unless the two are a matched series. If none fits, run `frontend-design` style selection for real and write why.

**Looks to avoid:** the 21 signs, always. Also, unless Deep asks for one by name: a brand-gradient hero with a four-up stat grid; the same white rounded card with a corner pill repeated down the page; flat bordered boxes on a plain ground with no hero (the 7 Oct failure); cream paper with a serif display and a terracotta or teal accent (the old Warm Editorial default); purple gradients; stars, clouds, particles or glow; emoji markers; 01/02/03 numbering on things that are not a sequence; coloured side-stripe borders on cards.

**Source the components before building (21st.dev, then MicroKit).** List the 3 to 5 components the page depends on (verdict block, status board, the main evidence visual, the ask panel, a table). If the 21st.dev MCP is connected (`search`, `get_inspiration`, `get_component`), search each with the query in `references/components.md`, read the previews, and pull code for at most the ones you will use (`get_usage` shows the live quota; no fixed cap). Port to the house kit's vanilla CSS and credit the id in a comment. Take hover and focus details from `references/micro-interactions.md` (MicroKit patterns). If the MCP is not connected, say so in one line and build from the house kit. Never write an API key into a file or page.

**Brand accents.** Champions Group: fill `#F26722`; accent text `#B8420A` on light and `#FF9A62` on dark; ink `#1A1A1A` text on the orange fill (white on `#F26722` is about 3:1 and fails). Lake B2B: `#6D08BE`. Ampliz, SPAN, Ranch: per their brand skills. Semantic colours (red blocked, green on track) are separate from the accent.

**Sections.** At most five after the verdict (internal run sheets excepted, see Length under the Beauty bar). Each row names the visual that carries it; a section without its visual does not ship.

| Section | Use when | The visual that carries it |
|---|---|---|
| Verdict (always, first) | every page | Headline, up to three number cells with comparators, the ask panel with owner, date, reply controls and the default line |
| Status board (Readout) | several workstreams | Segmented mix bar (one cell per workstream, coloured by status) plus a legend with counts; grouped rows: shape glyph, name, entity tag, one-line state, key date right, `<details>` for the paragraph |
| Decision aging | a decision is overdue | Horizontal bar from opened to today, deadline tick, overrun hatched; labels at open, deadline, today |
| Pace | a target with a deadline | Tick strip of N cells with delivered cells in ink, plus "X to go in Y days" |
| Next 7 days (Readout) | dated items ahead | Rail with filled dots for fixed times and open dots for soft ones; horizontal on desktop, vertical on phone |
| Settled (Readout) | decisions closed | One card per decision with a micro-visual of its result: split (who owns what), tree (brand order), chips (focus areas) |
| Where we are | a process or deal in flight | Stepper with a today marker; done filled, blocked flagged |
| What changed | a before and after | Paired bars or delta cells from stated numbers |
| The decision | a choice is open | Two or three option cards side by side with cost, time, risk chips; the recommended one marked |
| Risks and objections | concerns raised | Ranked rows with severity glyph and a one-line answer each; a 2x2 when there are four or more |
| What they said | the source is a meeting | Two to four quote cards, each with a micro-visual of the reality it describes |
| Proof | results exist to cite | Before/after bars, delta pill, dot grid for a rate; stated numbers only |
| Next steps (Summary, last) | every summary page | Two columns, "On us" and "Over to you", rows with status glyph, owner, date |
| Slide walkthrough (Presenter) | briefing a presenter | One card per slide: mono slide number, headline, the slide's job in one line, two to four talking points, a cue-card script block; grouped into acts; sticky jump index |

Verdict layout (Showcase Brief): hero with docket eyebrow, assertion headline and two-line lead; three floating stat cards overlapping the hero edge; then the ask cards in a row (stacked on a phone, in this order: headline, numbers, asks).

Docket and Deal Room verdict layout (desktop; on a phone the same pieces stack in this order: headline, numbers, asks):

```
+-------------------------------------------+------------------------------+
| DOCKET LINE: brand / occasion / date / to |                              |
| HEADLINE. The answer, one sentence.       | ON YOUR DESK            2    |
| Lead: two or three lines, who and why now.| ◆ Ask as a verb phrase.      |
|                                           |    one line of context       |
| NUM 1        | NUM 2        | NUM 3       |    [micro-visual]            |
| comparator   | comparator   | comparator  |    OWNER x   DUE y           |
|                                           |    [Reply A]  [Reply B]      |
|                                           |    No reply: what happens    |
|                                           | ◆ ...                        |
|                                           | FYI, no reply needed: ...    |
+-------------------------------------------+------------------------------+
```

## Phase 4: Copy

Short sentences, plain words, active voice. Headlines are assertions and end with a period. Asks start with a verb ("Give the Ranch go/no-go."). Address the reader by name in the lead for follow-ups and presenter briefs. Key dates in rows are a bold time plus a few mono words ("**Tonight** review needs a call"). Highlight at most two value phrases per section, never connective prose. Quotes go in the detail layer unless one quote is itself the evidence.

**Headline chain.** Read the h1 and the section headlines alone, top to bottom. They must make the argument without the body: the answer, why, what is blocked, what happens next. The gate prints them for this read.

Run `no-ai-slop` in Gate mode on every line of copy before building: no binary contrasts, throat-clearing, colon reveals, dramatic fragments, kickers, puffery, or banned words.

**Presenter scripts.** Load `vinh-copywriting` for every script block: complexity level 1, speech rhythm, a line break for a natural pause (never the word "pause"), one concrete image per script where the source supports it, and always a bridge to the next slide. Run the Vinh rewrite checklist on every script; scripts sound like a person talking, not bullets read aloud.

**Conditional scripts.** When the room's decision has not been made yet, never blend the possible outcomes into one hedged script. Structure it as ask, listen, then exactly one branch: one branch per likely outcome (including each platform or option they might name), a fallback branch for when they commit to none, and a private do-not-say block kept in a separately named internal file. The shareable page states the tradeoffs neutrally; the branches and the do-not-say material live only in the presenter's own file.

## Phase 5: Build

<!-- ui-library-picker -->
**Component libraries.** Before sourcing or hand-building any component, load the `ui-library-picker` skill and follow its `references/component-adoption.md`: reuse the host's existing kit, run `scripts/pick.py "<task>" --all` from that skill's directory, search 21st.dev for the structural regions, write the chosen libraries and component ids into the brief, and prove mounted use in a browser. Read `get_usage` live: there is no fixed code-pull cap.

One self-contained HTML fragment for the Artifact tool (no doctype, html, head or body tags; `<title>` first, then the fonts `<link>`, then `<style>`). Inline CSS and JS; Google Fonts is the only external request. Icons are inline stroke SVG, never emoji or icon fonts.

Build order that keeps the budget honest:

1. Verdict first. Put `data-fold` on the headline, each verdict number, and the first ask's heading. Put `data-ask` on each ask block and `data-reply` on each of its reply controls: the gate fails an ask with no reply. Measure it at 390 before adding anything else.
2. Add sections one at a time, visual first. Stop when the budget is reached; move the rest into `<details>` or cut it.
3. Bars and strips are `display:block` elements with widths from stated numbers; values sit on or beside the mark. Ink for "ours" and "done", neutral line colour for "missing" or "to go", the accent only for the reader's items.
4. Interaction stays small and deliberate (see `references/micro-interactions.md` and `references/motion.md`):
   - Meaning first: reply controls, number-to-source disclosures, option choice and the status filter, from `references/persuasion-and-response.md`.
   - Buttons and reply controls: label swap on hover and focus, arrow slide-through.
   - Rows and status board: hover tint plus a brand accent bar on the first cell; chevron rotation on `<details>`.
   - Evidence visuals: bars grow, tick strips fill, steppers draw once when they enter view, using transform only so the content is readable at rest (rule 9). Count-ups end on the exact stated value, which is also the value in the HTML.
   - Visible `:focus-visible` outlines, `prefers-reduced-motion` honoured, a `?static=1` mode for PDF and PNG exports.
   - Cards: paste the CSS and JS from `references/spotlight-card.md` once and add `class="gc"` to each card. Touch devices and `?static=1` get the plain card.
   - Showcase Brief uses the kit's ruled grid, solid horizon and tilt cards. Docket and Deal Room have no tilt. No treatment has particles, auroras, stars or glow.

**House kit (Docket tokens and core components, only when Docket is chosen; Showcase Brief builds on the showcase kit).** Copy, then swap the brand values:

```css
:root{
  --ground:#FFFFFF; --surface:#FFFFFF; --sunk:#F4F4F5;
  --ink:#1A1A1A; --ink-2:#3B3632; --muted:#6B645E;
  --line:rgba(40,28,18,.12); --line-2:rgba(40,28,18,.07);
  --accent:#F26722; --accent-ink:#B8420A; --on-accent:#1A1A1A; --accent-soft:#FFF4EC;
  --red:#B91C1C; --red-soft:#FCEBEA; --green:#15803D; --green-soft:#E6F3EB; --prog:#5A534D;
  --display:'Inter Tight','Inter',-apple-system,'Segoe UI',Arial,sans-serif;
  --sans:'Inter',-apple-system,BlinkMacSystemFont,'Segoe UI',Arial,sans-serif;
  --mono:'JetBrains Mono',ui-monospace,'SF Mono',Menlo,monospace;
}
/* dark: same token names under the media query and [data-theme="dark"] */
/* --ground:#12100E --surface:#1A1714 --sunk:#221E1A --ink:#F4EFEA --ink-2:#D8D0C8 --muted:#A59C93
   --line:rgba(255,236,218,.13) --accent-ink:#FF9A62 --accent-soft:#2A1B12 --red:#F2877F --green:#6CCB8C --prog:#CFC6BD */
body{margin:0;background:var(--ground);color:var(--ink);font:16px/1.55 var(--sans);padding-inline:16px}
.page{max-width:1440px;margin:0 auto;padding-block:18px 64px;padding-inline:clamp(0px,3vw,48px)}
.mono{font-family:var(--mono);font-size:11px;letter-spacing:.1em;text-transform:uppercase}
.docket{display:flex;flex-wrap:wrap;justify-content:space-between;gap:6px 18px;padding-bottom:12px;border-bottom:2px solid var(--ink);color:var(--muted)}
h1{font:800 clamp(30px,6.4vw,50px)/1.04 var(--display);letter-spacing:-.032em;max-width:16ch;text-wrap:balance}
h1 .you{color:var(--accent-ink)}
.nums{display:grid;grid-template-columns:repeat(3,1fr);border-top:1px solid var(--line)}
.nums>div+div{padding-left:12px;border-left:1px solid var(--line)}
.n{font:800 clamp(26px,5.6vw,40px)/1 var(--display);letter-spacing:-.03em;font-variant-numeric:tabular-nums}
.desk{background:var(--accent);color:var(--on-accent);border-radius:4px;padding:18px}
/* aging bar: deadline at (deadline_day / days_open * 100)% */
.age-track{position:relative;height:12px;background:rgba(26,26,26,.16)}
.age-over{position:absolute;inset:0 0 0 var(--dl);background:repeating-linear-gradient(135deg,#1A1A1A 0 3px,rgba(26,26,26,.55) 3px 6px)}
.age-tick{position:absolute;left:var(--dl);top:-4px;bottom:-4px;width:2px;background:#1A1A1A}
/* status glyphs */
.g{display:block;width:11px;height:11px}
.g-b{background:var(--red)}                                   /* blocked: square */
.g-y{background:var(--accent);transform:rotate(45deg) scale(.86)} /* on the reader: diamond */
.g-m{border-radius:50%;background:conic-gradient(var(--prog) 0 50%,transparent 0);box-shadow:inset 0 0 0 1.5px var(--prog)} /* moving */
.g-t{border-radius:50%;background:var(--green)}               /* on track: dot */
details.row{border-bottom:1px solid var(--line)}
details.row>summary{list-style:none;cursor:pointer;display:grid;grid-template-columns:14px minmax(0,1fr) auto 18px;gap:4px 12px;padding:13px 4px;min-height:44px}
details.row>summary:hover{background:var(--sunk)}
.ticks{display:grid;grid-template-columns:repeat(var(--n),1fr);gap:2px;max-width:260px}
.ticks i{display:block;height:12px;background:var(--line)} .ticks i.on{background:var(--ink)}
@media (min-width:860px){
  .verdict{display:grid;grid-template-columns:minmax(0,1.35fr) minmax(0,1fr);gap:40px}
  details.row>summary{grid-template-columns:14px minmax(0,1fr) 230px 18px;align-items:center}
}
@media (prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}}
```

A summary row that ships a metadata cell (owner or due tag) needs a track for it at every breakpoint: a template with fewer tracks than children drops the extras into the narrow chevron track or an implicit row, and a `white-space:nowrap` chip landing in a fixed track pushes the page past 390 while `min-width:0` on the text track does nothing. Declare one track per child in the base CSS (glyph, text, metadata `auto`, chevron), not only under `min-width:860px`.

Worked example for Showcase Brief: `Other/Skills/executive-one-pager/examples/marketing-weekly-showcase-build.py` in the Celsus vault (Champions Group, the current bar). A full worked example (Readout, Docket, both themes) lives at `Other/Skills/executive-one-pager/docket-readout.html` in the Celsus vault and is published as the "Deep's Work, Walked Through" artifact. Start from it when the vault is mounted; match its quality when it is not. It contains internal names, so it stays in the vault and never enters this public repo.

## Phase 6: Verify

Run the gate: `python3 scripts/measure.py <file.html> [--shots]` from this skill's folder. It wraps an Artifact fragment the way the publisher does, checks three renders (390 light, 1440 light, 390 dark), fails any `[data-ask]` that has no `[data-reply]`, prints the headline chain, and exits 1 on a failed check. Heights are printed, not judged: compare them with the budget for the mode.

Pass conditions: zero dashes; no overflow; nothing missing from the fold at 390; height within budget; zero page errors; every ask has a reply control. A failed Google Fonts request inside a sandbox is expected and not a page error. If Playwright's bundled browser is not installed while Chrome is, launch the gate with `channel="chrome"` and keep going: the gate is about the page, not the browser install.

**When a render is over budget, measure before you trim.** Evaluate every top-level block's bounding box height in the same session, cut the tallest one, re-run, and repeat. Trimming by feel wastes renders, because the section that looks wordy is often shorter than the one with a three-line assertion headline. Cheap levers first: widen an assertion headline's `max-width` from about 36ch to 44ch (three lines become two at 1440, and mobile does not move because the container is already narrower), cut a sub-line to under about 82 characters, give a three-item card list three columns instead of two, then row padding and section margins. Leave at least 100px of slack at both viewports: the reader's font metrics differ from the sandbox's, and a page that measures exactly at budget overflows for them.

**Measure contrast; never eyeball it.** For every text class you ship, walk the element's ancestors to the first opaque background, blend the stack, and compare against the threshold for that size and weight (4.5:1, or 3:1 for large). Two traps: `getComputedStyle().color` returns the declared colour and drops the element's own `opacity`, so secondary text set to recede on the accent panel can pass the check while rendering under 4.5:1; and inside a solid accent block with ink text, tinting the inset with ink *lowers* contrast for the dark text on it, while a white tint raises it. Both audit snippets are in `references/verification-gates.md`.

**Re-run the claim audit after every content edit, not once at the end.** Moving a question, folding a card into `<details>`, or rewriting a headline changes the rendered count behind the headline and lead.

**A page that leaves the room gets a term scan.** Before a page is shown or handed to anyone outside Deep's team, take its rendered text and check it against a list built from the source: people, amounts, internal lanes, vendors and tools that counterpart was never told about (rules 12 and 13). Build the list from what that counterpart actually knows, never from a fixed token list, fail on any hit, and rewrite the line rather than deleting the fact wholesale.

Then look once: open the 390 light, 390 dark, and 1440 full screenshots with the Read tool and check seven things.

1. **Cold read.** Start from the 390px first screen, without clicking. Give only that screen's text to a reader who has not seen the brief (a fresh subagent when no person is free; prompt in `references/persuasion-and-response.md`) and ask four things: what is the answer, what is waiting on whom, by when, and what happens if nobody replies. For an FYI page: what changed, and is a reply needed? Compare their words with the source, not with your headline. If only the author checked the page, report a self-check, not a reader pass.
2. **Visual ratio.** Every section's visual survives the removal test.
3. **Claim audit.** Counts in the headline and lead match what renders (rule 6).
4. **Crowding.** Labels on bars do not collide at 390; key-date text does not wrap awkwardly at 1440. On a date rail with tick labels, probe it rather than eyeball it: give alternating labels a class so they sit on two rows (the .up/.dn pattern), anchor the first label flush left and the last flush right so a centered label does not hang outside the container, then compare label rects pairwise across widths (including the narrowest desktop width where the two grid columns collapse) and reject any pair sharing a row whose boxes intersect. The rail is the one visual whose labels sit at arbitrary x positions, so it is the only place an overlap probe finds what the eye misses.
5. **The showcase bar.** Put the 1440 hero beside a page from the template library (`design/template-library/examples/`). If this page looks plainer, it fails: go back to the Beauty bar. The older LakeB2B v2 case study shots are still a fair bar for structure and charts, but their glowing sky is banned, so do not match it.
6. **The Paddle bar.** Would Paddle ship this? Numbers sit on hairlines with mono labels, every section has a real visual, every button and row responds to hover and focus. If a section is a text box with a number in it, add its visual or cut it.
7. **Width.** At 1440 the content spans the page with a gutter, not a narrow column.
8. **Headline chain.** The h1 and h2s the gate printed read as one argument (Phase 4).

Run Deep's design corrections as a check on the final file: `visual-verify`'s `scripts/proof.py check <file>` must print 0 findings (dashes, section signs, pill or bold CTAs, logos on white boxes, a narrow page, a short line before an eyebrow, magnetic on every button, slop words). The cold read in item 1 keeps its own first-screen prompt; for a separate full-page review, use the `fresh-review` skill. Make one pass of fixes, re-run the script, and publish. In Presenter mode, count slide cards against source slides and confirm no script block is truncated. For client-facing pages, also run `visual-verify` (`audit.py` at 390 and 1440) for contrast and tap targets. If no browser is available, say so and label the page unverified.

## Phase 7: Deliver

1. Publish with the Artifact tool. The `<title>` is a short name specific to the subject (the reader and occasion), stable across redeploys; a one-sentence `description`; a favicon on first publish. Updating an existing page: pass its URL so the link stays the same.
1a. **When the deliverable is a file rather than a published page** (Deep asked for "a quick page on X", or there is no Artifact publisher in this session), build a self-contained HTML file and hand it over as a `MEDIA:/absolute/path` card. Two build rules make that path work: no external requests at all, so system fonts in the stack instead of a fonts `<link>` (offline_check then proves the file opens from disk), and any brand logo with light and dark variants carried as base64 data URIs toggled by the dark-mode media query rather than as relative file paths, which break the moment the file moves. Report the same measured heights as for a published page.

   Build the file and verify the exact bytes that ship. Keep a source with `__LOGO_L__` / `__LOGO_D__` placeholders, then in one Python pass `base64.b64encode` each resized logo (`sips -Z 300` keeps a 720px asset around 30KB) into the placeholders and write the final file; run the Phase 6 gate on that final file, never on the source. One level up, when a build script or kit produces the deliverable, patch the source and rebuild: a hand edit to a generated file is lost on the next build, and the gate then measures bytes nobody owns. A gate run against a pre-injection source measures a page without its logos and reports fold positions and heights that the shipped file does not have. The same pass is the cheap place for the dash count: assert `re.findall(r'[\u2013\u2014]', html) == []` before writing, so a dash cannot survive into the deliverable unnoticed.
1b. **A PDF that leaves the room is exported, not screenshot.** Render with headless Chrome: `"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --no-pdf-header-footer --virtual-time-budget=4000 --print-to-pdf=out.pdf "file://$PWD/page.html?print=1"`. Four traps, each caught on the PDF itself, because both viewport probes can pass while the PDF fails:
   - **The print viewport is narrower than the 860px breakpoint**, so every `min-width:860px` column layout collapses to the phone stack inside the PDF. Any visual that must read horizontally (timeline, date rail, side-by-side option cards) needs an `@media print` block that restores its desktop structure and its connector rules: a timeline built from `li::before` connectors otherwise gets the phone layout's vertical divider drawn straight through every dot.
   - **Fitting one page is a measurement.** Set `@media print{body{zoom:.N}}` only after that print block restores the layout (otherwise you fit a broken one), render, assert the file opens in pymupdf with exactly one page, and re-render until it holds.
   - **Print column widths are narrower than both viewport probes**, so labels that survived the 390 and 1440 collision probes can touch in the PDF. Render the page at 130 to 140dpi and look at it, or probe text spans, before calling it done. A page-margin bounds check does not cover this: a `white-space:nowrap` label in a fixed grid track (`33mm 1fr 1fr 1fr`) overflows into the gap and touches the next cell's divider, which a 140dpi look misses. In the build gate, compare every span's `bbox` x1 from pymupdf `get_text('dict')` with every thin vertical rule from `page.get_drawings()` that shares its y range, and fail under 3pt of clearance.
   - **A one-page print piece is read for widows and balance, not only clipping.** Look for single-word last lines in table cells and paragraphs and for unused space at the foot. Fix a widow through the column ratio or measure, never by editing approved copy, and spread leftover height into section spacing so the page ends near its bottom margin: a page that stops three quarters down reads as unfinished even when nothing is clipped.
   Run the render and the pymupdf page check in `terminal()` with the system `python3`, which is where those modules live, and hand the rendered PNG to a vision pass for clipping, collisions and legibility before reporting the PDF as good. Keep every render artifact (shots, print PDF, page PNGs, measurement output) in a `.verify/` folder beside the file, so the folder Deep opens holds deliverables only.
2. Save a copy in the vault beside the counterpart's materials: `Atlas/Clients/{name}/` for a client, `Atlas/Context Docs/{entity}/` for a partnership, `Atlas/Meetings/{date} {topic}/` for internal prep, `Calendar/Meetings/` for readouts. File name carries the date and the reader. Presenter pages are marked internal in the name and are not for the external counterpart. If the recipient has had deliverability trouble with the sender, recommend the hosted link or a chat app over an email attachment.
2a. **A page that will be attached or forwarded to anyone but Deep ships as two files.** The ON YOUR DESK panel, an `ASSUMED:` speaker line, "For Deep, then X", evidence-gap notes about how the page was researched, and pointers to internal briefs are Deep's copy only. Build a second send copy from the same data without them (rephrase each gap as a plain question to the reader), and in the build assert the send copy's tag-stripped text has no `ASSUMED|Speaker [0-9]|On your desk|Outlook|your Send|not confirmed|brief|payment` hit. Hand the send copy's path and sha256 to the mail card, never the Deep copy. That list is a floor, not the gate: also grep the send text for internal-document pointers and agent vocabulary (`\blane\b|recap|\bnotes?\b|Oct review|\bcard\b|reviewer|vault`) and rewrite each hit as a plain dated fact, since a second 100X round shipped "privacy sits with the main lane" and "the 24 Oct review and 27 Oct recap notes" (an internal boardroom session) past the token list. One 100X inventory was queued to go to the vendor with Deep's desk panel, a "Speaker 1 is taken as Jrenoth, not confirmed" line and a payment FYI still in it.
2b. **How it reaches Champ.** The published page link to view, plus the `.html` as a download. Never put raw `.html` in Google Drive as the viewing copy (Drive shows it as code): when the page belongs in shared context, add a readable Google Doc copy (upload as text/html with conversion on). Files go to Google Drive, never OneDrive. A page that must be public is deployed on Cloudflare, never Higgsfield. When Champ corrects the page, update the same page and keep its link.
3. The delivery message is two lines: what the page asks of the reader, and the measured heights at 1440 and 390 with the fold result. Deep reads about a third of any output.

## References

| File | Read when |
|---|---|
| `references/persuasion-and-response.md` | any ask, reply control, number source, option choice, or the cold-read gate: mechanisms, guards, snippets |
| `references/mechanism-figure.md` | the page needs a how-it-works figure (isometric, exploded view, cutaway) |
| `references/components.md` | choosing and sourcing components (21st.dev queries, kit fallbacks) |
| `references/charts-tables.md` | any chart or table: which chart fits the data, labels on marks, two scales, computed columns |
| `references/motion.md` | reveal timings, easing, reduced motion, static export mode |
| `references/micro-interactions.md` | hover, focus and touch responses (MicroKit patterns, ported) |
| `references/systra-blocks.md` | highlight text, floating cluster stat, photo metric cards: when to use, markup, CSS, JS, print |
| `references/spotlight-card.md` | any card-type block (CSS, JS, where it goes) |
| `references/verification-gates.md` | over budget, contrast audit code, trim levers, badge and marker rules |
| `references/templates.md` | proposing a page template and locking a brand |
| `references/bilingual.md` | the page ships in two languages: toggle contract, per-language copy payloads, probe order |
| `references/design-language.md` | the Editorial language (white ground, serif headlines), only when it is the right call |

When these files are not in the account copy of the skill, read them from the Celsus vault at `Other/Skills/executive-one-pager/references/`, or from the public champ-skills repo on GitHub (`Champ-Deep/champ-skills`, folder `documents/executive-one-pager/references/`, where `systra-blocks.md` lives). The showcase kit lives at `design/skills/showcase-page/kit/` in the same repo.

## After delivery

Run the `design-director` feedback step: ask for one critique, log it in `design/feedback/LOG.md`, and fold a confirmed rule into "What went wrong before" plus the rule or component that prevents it.
