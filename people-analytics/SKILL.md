---
name: people-analytics
description: "Use when Deep asks for a retention or attrition review."
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [hr, retention, attrition, survey, people]
    related_skills: [xlsx, pdf, kra-authoring, kanban-task-intake]
---

# People Analytics

Absolute no-nos: Champ's 21 signs of AI slop, in `design/skills/design-director/references/ai-slop-signs.md`. That list beats anything below, including named styles and references.

Produce retention and attrition reviews for Champions Group: an aggregate metrics workbook plus an anonymous paper survey, both built locally and staged. Nothing is collected, distributed or sent without Deep's explicit approval.

## When to use

- "What is our attrition", "what would make employees stay", exit or pulse surveys, headcount and retention reporting.
- Not for KRAs or appraisals (`kra-authoring`), contact ledgers (`celsus-people-os-ledger`), or prospect lists (`treg-contact-pipeline`).

## Always-on rules

1. **Aggregate only.** Group-level monthly counts: opening headcount, closing headcount, voluntary exits. No names, roles, salaries, exit reasons or employee-level rows in any deliverable.
2. **Never fabricate input data.** Unknown months stay blank. The workbook must display Missing/Incomplete and blank rates rather than a plausible-looking number. A rate computed from absent inputs reads as 0% attrition and is a false claim.
3. **Collection is a separate decision from construction.** Producing the survey file does not authorize distributing it, tracking attendance, or involving managers. Each gets its own approval.
4. **Anonymity protocol:** no name, ID, team, date or free-text comment fields; sealed collection away from managers and cameras; pool and mix all ballots before reading; report a question only at 10 or more valid answers; suppress any category (or derivable total) under 5.
5. **Check the vault for existing data first.** Search for prior dashboards, HR decks and templates before asking HR to produce anything. A deck with placeholder fields ("Attrition % (voluntary): [ ]") is a template, not data, and must not be cited as a source.

## Procedure

1. **Gather prior art.** Search the vault for attrition, headcount, dashboard and HR template references across effort folders and Atlas. Record what exists (e.g. a named colleague's dashboard mentioned in a task) and what is missing; the summary states that no monthly series was found unless one really was.
2. **Define the metric before building.** Lock the period (last 12 calendar months), the population (payroll employees across all group brands, counted once, no contractors or interns), and voluntary exit (resignation on final employment date; exclude internal moves, fixed-term completions, layoffs, dismissals, retirement). Monthly rate = exits / average(opening, closing). Annual rate = total exits / mean of the 12 monthly average-staff values. State both formulas in the workbook itself.
3. **Build the workbook** (via the `xlsx` skill, script in scratch, run with `terminal`): input columns shaded as entry cells with whole-number >= 0 validation; computed columns gated behind a per-row Data check (`Missing` when any input absent, `Check inputs` for negatives/non-integers/zero denominator, `Check opening` when closing staff does not equal the next month's opening staff); the annual row gated on all 12 rows being Ready. An instructions sheet carries scope, request-to-HR fields and reconciliation rules.
4. **Build the survey** as a one-page printable PDF (handy for sealed-box collection): a short Likert grid over recent experience (workload, priorities, manager support, growth, speaking up), a stay-intention item, one forced "which single change matters most" item, and return instructions that state the 10-response threshold on the sheet itself. No identifiers anywhere on the page.
5. **Verify both before reporting.** openpyxl cannot evaluate formulas: recalculate a scratch copy and confirm blank inputs yield Missing/Incomplete and blank rates (see the `xlsx` skill Verification section for the options on this Mac). Render the PDF and vision-check print-readiness: page count, box alignment, contrast, no clipped text.
6. **Deliver staged.** Attach with `MEDIA:/abs/path`, lead the summary with the decision needed, state plainly that nothing was distributed and that actual rates remain unverified, and raise a `needs_input` card offering A (recommended) / B / C with a default-if-silent deadline. Actual data lookup in mail, HR outreach, and survey rollout are separate decisions.

## Pitfalls

- **Asking HR to rebuild data an existing dashboard already holds wastes a whole cycle.** Search the vault and prior tasks for a named dashboard owner first, then request only the missing months.
- **Anonymity dies by a thousand fields.** Any identifier, team-level breakdown, or small response cell re-identifies people; suppress below 5 and pool across sites before reporting.
- **A public profile sweep cannot prove an employee's status.** Search results that fail to show an open-to-work badge do not prove its absence; report only what was rendered with its URL and label the rest unverified. Findings about named employees stay internal.
- **A metric defined after the workbook is built will not match the formulas.** Lock period, population and exit definition first, then encode them; document both in the file a reader sees.
- Vault rules apply throughout: no em dashes, deliverables via `MEDIA:`, decision-first summaries, staged sends only.
