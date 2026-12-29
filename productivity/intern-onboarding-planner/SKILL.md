---
name: intern-onboarding-planner
description: "Build or update any plan for an intern or junior team member (onboarding, monthly, quarterly, KRA, or a mid-month update) as a plain-language live page with ? bubbles for detail and progress that syncs to Champ."
---

# Intern and Team Plan Builder

Absolute no-nos: Champ's 21 signs of AI slop, in `design/skills/design-director/references/ai-slop-signs.md`. That list beats anything below, including named styles and references.

Covers every plan for an intern or junior team member, not only onboarding: first-month onboarding plans, monthly plans ("October plan for Prudhvi"), quarterly and KRA plans, re-plans after a check-in, and updates when a new project lands mid-month. Onboarding is one plan type; the language, layout and hosting rules below apply to all of them.

## Plan types

| Type | Trigger | What changes |
|---|---|---|
| Onboarding | new joiner, resume plus role | Ramp, Week 1 immersion, resume-to-role mapping (Steps 1 to 2 below) |
| Monthly or quarterly | "October plan", "Q4 plan", KRA, new month | No ramp. Start from last month's review, the KRA areas with weights, week-by-week deliverables, what Champ owes them |
| Update | a meeting, a new project, a message to the intern | Edit the person's existing plan data and republish to the SAME link. Never start a new page for an update |

## Space utilization is a hard rule

A page where most of the content sits collapsed behind accordions the reader will never open reads as blank with a few headings. This is the most common way a dense dashboard fails, and it is never acceptable here.

Rules:
1. Collapsed by default is only allowed when the collapsed state is still worth looking at: it must carry a real one-line summary the reader can act on.
2. Measure it, do not eyeball it. Hidden content behind collapsed sections must stay under about a third of the page. Print the ratio at verification.
3. If hiding most of the content, show it instead. A taller page costs far less than an empty-looking one.
4. Never build 20+ identical collapsed rows. That exact failure shipped before (see below) and it looked like a blank page.
5. When a section must collapse for length, put it at the bottom, and put dense visible content above it.

Plan content follows tried and tested practice: light immersion first, real ownership by Week 3, fully productive by Week 4, and no new joiner ever aimless when their manager is busy.

## Language (mandatory, every plan type)

Interns told Champ the old plans were too complicated and read like AI wrote them. Write for a smart adult colleague who is new to our internal names. Never patronizing, never childish.

1. Main text is short and plain: one idea per line, 6 to 14 words per task, verb first ("Fix the Railway build, or retire Railway and write down why").
2. Detail goes behind a "?" bubble: reasons, specs, acceptance tests, file names, env vars, long lists. 1 to 3 plain sentences. Leave the bubble out when the line says it all.
3. Keep every fact (dates, numbers, owners). Never drop a task to make it shorter.
4. Internal names (Gate A, KRA, Jev, Sonar, Harbinger, golden set) stay in the text but each gets a one-line entry in a "Words we use" glossary on the page.
5. Second person, direct, friendly. No cheerleading ("You've got this"), no hand-holding ("Don't worry"), no buzzwords, no em or en dashes. Run no-ai-slop as the final gate.
6. Same rule for the email or message that sends the plan: short and plain, the page carries the detail.

Two readers, two jobs. The **intern** opens the page every morning and needs, in five seconds: what do I do today, where am I in the month, what is due Friday, who do I ask. The **sponsor** (usually Deep) opens it once a week and needs, in ten seconds: is this person on track. The page is a map with today pinned, not a list of collapsed rows.

Plan content follows tried and tested practice: light immersion first, real ownership by Week 3, fully productive by Week 4, and no new joiner ever aimless when their manager is busy.

## What went wrong before (do not repeat)

Previous dashboards were 6,500 to 9,500px tall: a hero, then 22 identical collapsed day rows, then four wide tables. "Today" sat 5,000px down the page. There was no view of the month as a whole. The Skills and Glossary tables clipped their second column on a phone. A 0% progress ring greeted the intern on day one. The October 2026 plans were also written in dense, jargon-heavy language the interns found hard to follow. The layout contract and language rules here replace both; the plan content rules are kept.

## Inputs (gather before writing anything)

For monthly plans and updates, the inputs are last month's plan and review, the KRA, and the meeting notes or message that changed things. For onboarding, required:
1. **Resume** (file or pasted text).
2. **Role or JD**: what they were hired to do.

Strongly recommended (ask via AskUserQuestion in ONE round if missing):
3. **Month 1 project context**: the concrete project(s) with any source documents.
4. **Duration** (30, 60, or 90 days), **start date**, **sponsor and buddy names**. Verify every name against a source Deep confirmed directly (vault person notes, `_config/people.md`, saved memory), never against a transcript. A phantom name from a Zoom transcript once reached a live onboarding deliverable.
5. **Company or entity** for branding, wikilinks, and file placement.

Defaults: start date missing means the next working day. Mid-week start means a two-day Ramp block, then full weeks. Duration missing means 60 days, with Month 1 in full detail.

## Step 1: Resume-to-role mapping (onboarding)

Produce a `You bring -> We use it for` list of at most eight rows. Every relevant skill maps to a concrete need in the role or the Month 1 project. Unmapped skills are named as growth areas. This list opens the Markdown plan and sits behind a collapsed "Your background" toggle on the page; it is for the sponsor's confidence and the intern's orientation, not for daily use.

## Step 2: Plan architecture

**Ramp (Days 1 to 2, or folded into Week 1 for a Monday start)**
- Day 1: environment setup with proof commands, access checklist, kickoff with sponsor, buddy introduction (agree the channel, the pairing slot, and what "urgent" means), read the glossary. Deliverable: working environment proof plus five questions from day one.
- Day 2: orientation docs, first look at project materials, set up standup and ship-note templates. Deliverable: a mini report (Learned / Surprised / Need).

**Week 1: Immerse, audit, map (deliberately light)**
- Stack and team tour day (deliverable: a stack map).
- One or two days of an audit exercise IN THEIR HIRED SPECIALTY on our real surface, with the sponsor's written approval of targets. Deliverable: findings report.
- Deep dive into the Month 1 project domain (deliverable: an inventory or comparison).
- Friday: Week 1 report plus a PROPOSAL for the project approach. Week 1 ends with them proposing, not just absorbing.

**Weeks 2 to 3: Build v0 with progressive ownership**
- Daily shippable increments: one focus, two to four tasks, one named deliverable per day.
- End of Week 2: first end-to-end demo, however rough.
- Week 3 has a convergence day where their hired specialty meets the project (security-test their own build, design-review their own UI).
- Any evaluation or bake-off the sponsor asked for gets its own day and a written recommendation memo.

**Week 4: Automate, scale, document, review**
- Automation day, scale-up day, polish day, documentation and runbook day, Month 1 review day (demo, retro, Month 2 proposal with a recommendation, not a menu).

**Month arc:** one row per month, theme plus outcome. Month 2 productises or extends and returns partial time to the hired role. Month 3 (90-day plans) hardens and hands off.

For monthly and quarterly plans, skip the Ramp and Week 1 immersion: use KRA areas with weights, a weekly target per week, two to four tasks per working day, one deliverable per week, and "What Champ owes you".

## Step 3: Per-task guidance (mandatory)

Every task that needs it carries a **help payload** rendered as a "?" bubble beside the line (a `<details>` with a round "?" summary), never as text in the main line. Write it like a senior colleague leaning over the shoulder: the concrete first move (the exact command, tool, message template, or question), the judgment call where one exists (what to skip, the trap, what "done enough" means for a v0). One to three sentences plus at most one code snippet. No lectures.

Every deliverable carries a **"What good looks like"** bubble: the acceptance test in plain words, phrased so someone else can apply it ("could another new joiner orient from your diagram in ten minutes?", "run it twice: it must not duplicate data").

Safety rules to embed where relevant: never scan targets without written sponsor approval, never commit data to git, auth-gate stores from day one.

## Step 4: Operating rhythm (verbatim in every plan)

1. Start of day: three-line standup (yesterday shipped / today target / blockers) to sponsor and buddy.
2. End of day: ship note linking the day's deliverable, or the daily update Champ asked for (for example "Done / Next / Blocked on whom" by 6 PM IST). A deliverable may span two days, never silently; say so with the new ETA.
3. Friday: one-page weekly report (shipped, learned, blocked, next week) plus a 15-minute demo.
4. Blocked? Pull from the Fallback Backlog. Never idle. Stuck more than two hours on one thing: ask. Asking early is a strength signal.

## Step 5: Orientation content

1. **Glossary ("Words we use")**: 10 to 15 terms they will hear (entities, product names, project jargon), one plain line each. Source from the vault glossary (`_config/glossary.md`) when working in Celsus. A term missing there is defined in the sense the sponsor used it on the source call (read the transcript lines around it) or from its `Atlas/` note, never from general knowledge, and a product the call did not name stays off the list. One plan defined "decision model" as a hand-written scoring rule while Deep meant a small, cheap model that returns a yes/no at a fraction of an LLM call's cost (`Atlas/Decisions/Local Decision Model Evaluation.md`), and gave Champ IQ an architecture no source states.
2. **Who to ask**: at most six people, each with role, "go to them for", and channel.

## Step 6: Fallback backlog (mandatory for onboarding)

Six to eight useful self-serve tasks specific to this person and project. This is the "no aimless interns" guarantee.

## Step 7: Success criteria

Four to six measurable outcomes the sponsor can verify in minutes ("X answers query Y in under 30 seconds", "zero high-severity findings").

## Step 8: Guardrails

- Personal data in the project (PANs, DOBs, health data, consumer PII)? Add a Data Handling panel: sensitive fields excluded by default, no data in git, auth-gating from day one.
- No em dashes or en dashes anywhere, including date ranges ("Aug 13 to Sep 11").
- Never name a delivery vendor in anything the intern will forward outside the company.

## Output 1: the live page (primary)

Self-contained HTML page built through `frontend-design` with the company brand skill's tokens (Champions Group: orange #F26722 on white, Soft Peach #FFF4EC tints, Ink #1A1A1A, Inter plus JetBrains Mono for code; other entities per their brand skill), light and dark themes. Plan data is one JSON per person (weeks -> days -> tasks {text, more} plus deliverable, checkpoint, areas, owes, who, glossary), rendered by one shared template.

### Layout contract (desktop; phone stacks in the same order)

```
+-------------------------------------------------------------------------+
| Brand · {Name} · role          Day 6 of 19 · 12 of 44 done · Synced     |
| One-line headline for the month (?)                                      |
+------------------------+----------------------+-------------------------+
| TODAY  Tue 6 Oct       | THIS WEEK            | WHAT CHAMP OWES YOU     |
|  [ ] task 1       (?)  |  Mon: tasks          |  item (?)               |
|  [ ] task 2       (?)  |  Tue: tasks (today)  | WHO TO ASK (cards)      |
|  Deliverable (?)       |  ...                 |                         |
+------------------------+----------------------+-------------------------+
| Week 1 | Week 2 | Week 3 | Week 4 | Week 5   (five columns, full width)  |
|  bar, deliverable, days with ticks, Friday note box per week            |
+-------------------------------------------------------------------------+
| Every day · Where your time goes · Month is done when · Weekly targets  |
| Handoffs · Words we use · Next three months   (auto-fit cards)          |
+-------------------------------------------------------------------------+
```

### Required features

1. **Today panel, first thing on screen.** Picks the day from the real date in India time: before the start it shows Day 1 with a "starts {date}" note; on a weekend or holiday it shows the next working day; after the plan it shows the last day. Shows the day's tasks with checkboxes and "?" bubbles, the week's deliverable and checkpoint. The page accepts `#d-MM-DD` in the link (artifacts drop query strings) so the resolver can be tested without changing the system clock.
2. **Month view.** All weeks as columns with a progress bar each, today highlighted, past days muted.
3. **Progress that does not discourage.** The primary number is "Day X of N"; tasks done is secondary. No lone 0% ring in the hero.
4. **Friday note box per week** (shipped, next, blocked), saved with the ticks.
5. **Who to ask as cards**, not a table: name and what to ask them for. At most six.
6. **What Champ owes you**, always visible near the top.
7. **Daily update template** with a copy button when the person has a daily update (for example the 6 PM "Done / Next / Blocked on whom").
8. **No wide tables on the page.** Glossary and handoffs render as two-column definition lists that stack below 480px. Any table wider than two columns is a build error.
9. **Persistence.** Ticks and Friday notes sync to Champ through the Artifact `db` capability (one doc, `progress/main`, with `tasks` and `notes` maps, merged with `update`), with localStorage as the fallback when the viewer is signed out or has view-only access. A status chip says which: "Synced with Champ", "Saving on this device only", or "View only: ask Champ for edit access". Champ reads progress with ArtifactData `list` on `progress`.
10. **Responsive discipline.** Auto-fit grids, breakpoints around 1100px and 700px, 20px checkboxes with comfortable spacing, `prefers-reduced-motion` support. Phone shows today, this week, owes and who to ask before the month.
11. **Hosting.** Publish each person's page as its own Claude artifact (declare `capabilities: {db: {}}`) so it is a live site Champ can update at the same link. Keep the plan as data (one JSON per person) plus one template and a `build.js`, saved in the vault next to the plan, so any update is: edit the JSON, rebuild, republish to the same URL. Keep task order stable so saved ticks line up. Remind Champ to share each link with the intern with Contributor access. Reference implementation: `Efforts/Active/Accelerator Team October 2026/sites/` (README lists the live links).
12. **Full width.** Use the whole screen on desktop. No narrow centered column with dead space either side.

## Output 2: Markdown narrative plan (vault)

Save both files to `Efforts/Active/{Name} Onboarding/` (onboarding) or the team's month folder such as `Efforts/Active/Accelerator Team October 2026/` (monthly plans) with frontmatter (type: effort, status, company, person, owner, start-date, tags), real calendar dates, five-day weeks, and `[[wikilinks]]` that pass `_config/link-policy.md`. Link from the person's `Atlas/People/` note. The Markdown plan holds the full skills mapping, the month arc, and the success criteria in prose; the page holds the daily surface.

## Verify (mandatory before delivery)

Run the `visual-verify` gate at 390 and 1440, open the screenshots with the Read tool, and add these checks specific to this skill:

1. **First-screen test.** In the 1440px top screenshot, the Today panel and This week are both visible without scrolling. In the 390px screenshot, the Today panel is complete within the first viewport.
2. **Today test.** Load the page with `#d-MM-DD` set to a mid-plan date, a weekend or holiday, and a post-plan date; confirm the Today panel resolves correctly for each.
3. **Five-second test.** From the top screenshot alone, write what the person should do today and when the next demo is. If you cannot, the layout failed.
4. **Plain-language test.** Average task line under 12 words; every internal name on the page is in "Words we use"; no line reads like a spec.
5. **Completeness count.** Every working day has two to four tasks, every week a deliverable, and a "?" hint wherever the line needs one. Print the counts, and for updates confirm no task or date from the previous version was lost.
6. **No clipped content.** At 390px, no element has a scrollWidth larger than the viewport.
7. **Names.** Every person named on the page appears in a Deep-confirmed source.
8. `node --check` on the extracted script; zero console errors; zero em or en dashes in the output.
9. **Sync pass.** After the first publish, one probe write to `progress/main` at `as_level: interact`, one `list`, then delete the probe.

Zero FAILs before delivery. If no browser is available, say so and label the output unverified.

## Delivery note

Two lines: the live link (or the links table for a team), where the files are, and the verification numbers. Remind Champ to share each link with the person. The sponsor reads about a third of any message; lead with those.

## Reference implementations

Language, layout, sync and hosting: `Efforts/Active/Accelerator Team October 2026/sites/` (nine live pages; `BRIEF.md` is the writing standard). Content depth and hint granularity for onboarding: `Efforts/Active/Prudhvi Onboarding/` (68 task hints, 22 deliverable hints). Do not copy its layout or its wording style; both predate this version.
