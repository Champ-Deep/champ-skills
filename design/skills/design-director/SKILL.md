---
name: design-director
description: "Start here for any design or visual work for Champ or his teams: pages, one-pagers, meeting preps, showcases, readouts, slide decks, dashboards, landing pages, microsites, ads, charts, logos or UI. Picks the right design skills to load, applies Champ's standing design rules, starts from the Champions template library (21st.dev heroes and cards), and ends every delivery with a feedback step that logs what the user wants changed so the design skills keep improving. Use it even when another design skill is named, so the house rules and the feedback log still apply."
---

# Design director

One entry point for every design job. This skill does not replace the craft skills. It decides which ones to load, holds the rules that apply to all of them, and closes the loop with feedback so the next page is better than the last.

## The four steps

1. **Route.** Name the job, the reader and the format. Load the skills in the route table below.
2. **Start from a template.** Begin from the template library, never a blank file, when a template fits.
3. **Build and check.** Apply the house rules, then run the gates.
4. **Deliver and ask.** Hand over the link and the file, then run the feedback step.

## Step 1: Route

Pick the row that matches the job. Load the "first" skill, then the layers. When two rows fit, the one closer to the reader's job wins. Say in one line which route you took.

| Job | Load first | Then layer |
|---|---|---|
| Any page built from notes, research, transcripts or a meeting | `research-to-visual` (it picks one-pager, report or showcase) | the format skill it names |
| Decision page, leadership summary, chairman or Chief brief | `executive-one-pager` | template `decision` |
| Meeting prep the other side will see | `meeting-prep` or `client-call-prep` | `showcase-page`, template `prep` |
| CLF or leadership forum prep | `clf-meeting-prep` | template `prep` |
| Proving a result: case study, campaign win, QBR, client readout | `showcase-page` | `case-study-builder` or `campaign-visualization`, template `results` |
| B2B growth story for a prospect | `b2b-growth-showcase` | `meeting-growth-visuals` mode, `viz-kit` |
| Partner, reseller or affiliate pitch | `showcase-page` | `frontend-design-pro`, template `partner` |
| Team showcase or summit session (teams prefer slides) | `power-design` | template `decks` (visual deck), `deck-doctor` for review |
| Report people will study | `visual-report-builder` | `viz-kit` |
| Landing page or microsite | `landing-page` or the `microsite-refresh` plugin (`refresh-site`) | `frontend-design-pro`, `scroll-journey-kit`, `signature-hero` |
| Refresh of an existing page | `page-refresh` | `ui-polish`, `ten-out-of-ten` to score before and after |
| Product UI, dashboard, internal tool | `frontend-design` | `impeccable`, `dembrandt-ux`, `ui-library-picker`, `apple-design` for motion |
| Charts and data visuals | `viz-kit` | `dataviz` where available |
| Ads, carousels, creative | `viz-kit` | `prospect-creative-campaign-builder`, `nostalgia-angle-ads` |
| Logo, identity, brand sheet | `identity-kit` | the brand guideline skill |
| Personal site, deependhq | `deependhq-design-system` | `editorial-web-direction` |
| Leaderboard, quiz, intern plan | `leaderboard`, `interactive-quiz`, `intern-onboarding-planner` | template kit for cards and charts |
| PDF to web page | `pdf-to-html` | |
| Backend to frontend | `frontend-handoff` | `frontend-design` |
| Structure first, no visuals yet | `wireframe` | |

**Brand.** Always load the brand skill for the brand on the page: `champions-group-brand`, `lakeb2b-brand-guidelines`, `span-brand-guidelines`, `ampliz-brand-guidelines`, `metricfox-brand-guidelines`, `ab7-brand-guidelines`, or `champions-ranch-docs`. Ampliz pages are maroon and white.

**Copy.** Load `vinh-copywriting` for any script or speaker notes. Run `no-ai-slop` on every line a person will read, as the last copy step.

**Generic look.** If the page starts to look like every other AI page, load `genjutsu` and `impeccable`.

## Step 2: Start from the template library

The library holds tested pages with a shared kit of heroes, cards, charts and slides. Gallery: the Template library artifact. Source: `design/template-library/` in champ-skills (kit.css, kit.js, pages, build.py) once the template branch merges.

| Template | Use for | Default hero |
|---|---|---|
| `prep` | Counterparty meeting prep | Beam |
| `results` | Client results readout, QBR | Lift |
| `partner` | Partner and reseller pitch | Radar or Confluence |
| `decision` | Decision one-pager | Confluence |
| `decks` | Team showcase slides (visual deck) | slide cover with Orbit |

**Heroes and what each one says**

| Hero | What it shows | Best when |
|---|---|---|
| Beam | Grid, light cone and running beams | The page should feel alive before anyone scrolls |
| Lift | Beam's light, with cards that rise and spread on scroll | Results and proof pages |
| Radar | A sweep that finds accounts or signals one by one; each is an icon that pops a small card when found | Prospecting, intent data, partner pitches |
| Confluence | Many tagged streams merging into one | Decisions, data pipelines, many sources into one result |
| Stack | Light hero with fanned cards | Light pages and print friendly reads |
| Dusk, Aurora | Atmospheric colour | Calm openers |
| Orbit | Icons on tilted orbits around one figure that keep moving; hover an icon to stop it and open its card | Showing parts around a centre, deck covers |

Each hero reads its labels from the page's data (`data-orbit`, `data-radar`, `data-flow`), so the visual always carries the page's own story. Orbit and Radar items take an `i` icon key (mail, phone, net, coin, cart, db, clock, cal, shield, check, users, userplus, pin, swap, tag, home, heart, layers, trend, zap, target, flag, help, screen, leaf); keep labels on icons short, since text sits in cards, never on the orbit itself. When no template fits, search 21st.dev (`find`) for one section per query, take structure and motion, keep our tokens, and link the source in the page notes.

## Step 3: House rules (apply to every route)

These come from Champ's own corrections. They override any craft skill that says otherwise.

- Full width. No narrow centered column with dead space either side.
- Never use em dashes, en dashes or the section sign anywhere, including titles, labels, tables and date ranges.
- No short horizontal rule before an eyebrow or label.
- Logos sit on the page with no white box. Use transparent logo files.
- CTA buttons are rectangular, text not bold. Vary button animations across roles; never one magnetic effect on every button.
- Pages move: scroll reveals, charts and tables, MicroKit style micro-interactions, components from 21st.dev.
- Cards flip or expand most of the time. A clean opening is fine; inner sections and slides are rich and easy to digest, never stuffed.
- Content a team will present or consume becomes interactive slides. A scroll page is the reference copy.
- Present two or three options when the direction is open, ask what to keep from each, then combine the picks.
- Meeting preps are pages the other side can see, never internal notes.

**Gates before delivery:** `visual-verify` (or `responsive-viewport-qa`) at phone, tablet and laptop sizes, both themes where the page has them. A dash and section sign scan over the final file. `no-ai-slop` over the copy. If no browser is available, say plainly that the look was not checked.

## Step 4: Deliver, then ask for feedback

**Deliver** the published page link to view, plus the `.html` file as a download. Never put raw `.html` in Drive as the viewing copy; a readable Google Doc goes in Drive if the page belongs in shared context. When the user corrects a page, update the same page and keep its link.

**Feedback step.** After every delivery, end with one short question, for example: "Anything you'd change on this page, or on the template it came from?" Then:

1. Log every piece of feedback, from Champ or anyone else using the skill, as one row in `design/feedback/LOG.md` in champ-skills (or the copy in the Celsus vault at `Design/feedback-log.md` when the repo is not writable from where you are). Columns: date, who, page or deliverable, template and hero, skills used, the feedback in the person's own words, and status (open, applied, declined).
2. Apply what you can to the page now.
3. If the feedback is about how pages should look in general, mark it `rule?` in the log. It becomes a house rule only when Champ confirms it, or says "always" or "going forward". Feedback from other people becomes a rule only after Champ agrees.
4. When a rule is confirmed, update this skill's house rules and the craft skill it touches, in the same change.

**Weekly upgrade.** Once a week, read the open rows in the log, group repeats, and open one draft pull request in champ-skills that applies them to the affected skills and templates, plus one new template or hero from 21st.dev. Nothing merges without Champ's yes.

## What this skill never does

- It never sends, posts or publishes a page outside the user's own account without their yes.
- It never invents figures to fill a template. Sample numbers are labelled as sample content.
- It never turns feedback into a house rule on its own.
