---
name: implementation-plan
description: "Use when Deep hands a handoff and wants a rollout plan."
version: 1.0.0
author: Hermes Agent (Nous Research)
license: MIT
metadata:
  hermes:
    tags: [plan, rollout, ownership, accountability, handoff]
    related_skills: [kanban-task-intake, plan-and-prd-review, approval-pack]
---

# Implementation plan

## When to Use

**Trigger on:** "build on this and develop an implementation strategy", "implementation timeline, owners, accountability system", "roll this out to my teams", "turn this handoff into a plan", and any request that takes a supplied handoff, idea, audit or transcript and asks what would happen, when, and who owns it.

**Not for:** reviewing a plan that already exists (`plan-and-prd-review`), distilling a meeting into one decision page (`executive-one-pager`), or collecting an external stakeholder's sign-off (`approval-pack`).

Turn supplied material into a dated rollout he can rule on in one reply. The ask usually arrives as "build on this and give me an implementation strategy, timeline, owners and an accountability system". Four surfaces, always:

1. The plan note in the effort folder, `status: proposed`, delivered as `MEDIA:/abs/path`. For a same-day ask the surface is instead a dated overlay section inside the daily note, three columns (time | what to do | evidence to record), because a plan that expires at midnight has no effort folder worth opening; deliver it as `MEDIA:` the same way.
2. A receiver note appended to the handoff recording where you diverged from it and what its step 0 found.
3. A TASKS.md row carrying `[kanban:<id>]` (the card is the surface, the row is the record).
4. One blocked decision card per independent ruling, read back from the board before you report it; stack two rulings into one card only when they are genuinely one reply (step 10).

Nothing is sent, asked, built or scheduled until he rules.

## Procedure

**1. Read the handoff end to end, then every asset it points at.** Transcripts, kits, playbooks. Its own "step 0 duplicate check" list is a required step with findings to report, not flavor: he will ask only for the strategy in chat and still expect the check to have happened.

**2. A mistyped product or company name is read by context, not asked about.** Normalize silently, work on, and state the assumption in one line. Stopping for a name the surrounding text already resolves costs a round trip for nothing.

**3. Duplicate check before designing anything.** Three surfaces: the vault efforts the handoff names, the related `Atlas` playbooks, and the board (`kanban_list` per status, keyword regex over titles, first 200 of the large lists). Emit a coverage table: existing thing | where | how the plan uses it. A control that already exists is reused and named in that table, never rebuilt in a section of its own.

**4. Resolve the handoff's open unknowns from the vault before writing.** Client abbreviations live under `Atlas/Clients`, roles under `Atlas/People`, team structure in `_config/`. A plan that inherits the handoff's unresolved "?" lines ships the uncertainty forward as if it were analysis.

**5. Verify its claims about task state against the record, never its prose.** Sweeps and migrations archive rows as stale, so a row described as done may be archived and never actioned. TASKS.md and the board are the state; the handoff is a report of the state when it was written. Correct the claim in the receiver note instead of repeating it.

Deployment claims take the same treatment: read the identity actually served (version endpoint, served asset hash, migration set) and compare it with the candidate head before writing any phase that depends on that build. Equal heads mean there is no deploy step at all, so pilot the served build; differing heads mean a pilot of the served build cannot cover the candidate, so isolated staging becomes its own gated decision and every pilot row must name the build it exercised.

**6. Label what is not verified, high in the document.** Numbers lifted from meeting notes are CLAIMED, each with its source line. Arithmetic on claimed numbers is still claimed, and a ratio built from two claims inherits both. Resolve what you can (an abbreviation, a contract value) and mark the rest.

**7. Owners: propose, never assign.** One accountable owner per stage, sourced from who already does the work (`Atlas/People`, meeting notes, existing meeting cadence). A seat the vault cannot support stays visibly unowned with the reason written in the table. Every slate carries that nobody has been asked.

**8. Timeline: dated phases, each ending in a gate.** Working days, planned inside his window. Week 0 is measurement whenever the plan depends on a baseline nobody has. Each phase closes on a numeric condition or a published artifact, and the next phase is conditional on it, so the plan reads as a sequence of checks rather than a wish list.

**9. Accountability rides meetings that already exist.** New standing meetings are the first thing a team drops, so slot reviews into cadences named in the notes. Missing numbers render "not measured", never blank or estimated. Attach no pay, KRA, appraisal or attendance consequence to a metric: that link is a separate ruling, and adding one silently converts a measurement plan into a performance record.

**10. One decision card, stacked, with a default.** Two rulings that are genuinely one reply (the plan and its owner slate) stack as `1.` / `2.` in the decision-card shape with a single default-by line and `Reply with the numbers`. Give it an explicit priority at creation so the desk cap does not park it before its default fires, and tell him in the reply that it may be shelved and that answering in chat works too.

**11. Deliver, then verify with commands.** Run the vault link verifier on the note, sweep the file for em dashes and en dashes, confirm the play and metric counts you claim in the reply match a regex count over the file, and read the card back. Then one assertion pass over everything this session wrote: each card id occurs exactly once in the note and once as a `[kanban:<id>]` stamp in TASKS.md, the unchecked-row count equals the rows you added, the touched ranges are dash-free, and every card you created reads back `blocked` from `hermes kanban list --status blocked --json` (a create response is not board state).

## Pitfalls

- **Building what already exists.** A named duplicate check exists because prior efforts usually contain part of the answer; skip it and two owners end up chasing one job. Coverage table first, design second.
- **Counting one session as two channels' history.** Zoom history labels rows by meeting type, so a podcast interview can sit in TASKS.md as a "webinar live run". Before an asset appears under two options in an "exists today" row, match title, UTC start and UUID across the notes: one LakeB2B trial listed the 13 Nov Stephanie Dailey podcast recording as both the podcast asset and the only webinar run.
- **Calling a tape-versus-summary conflict without searching the tape for the summary's figure.** Grep the transcript for the summary's number in digits and in words before writing "X on tape, Y in the summary". An ASR echo ("Alright seventy two") is not the speaker's figure when the same speaker said "around 142" a line earlier.
- **Shipping a card's length or format bar as a "known deviation".** "One page" in the card is acceptance, not style. Measure it (about 800 body words for a one-page note with tables) and cut before handoff; a self-declared overrun is a return, not a caveat.
- **Letting a placeholder card id ship.** Write `t_PENDING` in the note, create the card, back-patch the real id, then count its occurrences in the file: an unpatched placeholder leaves him with a ruling he cannot answer by id.
- **Taking rep-reported revenue as a baseline.** Meeting-note figures are how a claim surfaced, not proof it holds. Quote them with source line and date, and make phase 0 re-derive them from the system of record.
- **Filling a seat he did not name.** A plausible person dropped into an unowned seat silently assigns work to a human. Leave it unowned in the table and put it in the decision options instead.
- **Shipping decisions as prose.** A plan ending in a list of decisions and no card goes unanswered until he rereads the document. Card them in the same pass as the note. A brief that allows "only read-only children" limits build and evidence cards, not this one: a blocked needs_input DECISION card is not executable, so create it unparented at desk floor+1. The TASKS.md row stamped with the plan card is ticked when the plan card closes, so it is never the holder.
- **A ruling that gates a later phase is due before that phase, not at its review.** Seats (testers, pause owner) a phase needs are decided before its start date; keep the promote ruling a separate decision.
- **Dash checks in child acceptance lines are Python.** Literal dashes in a card body break the house rule, and macOS grep has no `-P`. Write `python3 -c "import sys;t=open(sys.argv[1]).read();print(sum(t.count(c) for c in '\u2012\u2013\u2014\u2015'))" <file>` and run it once on a file with a dash before pasting it.
- **Reporting the duplicate check as done when only the vault was searched.** The board is a separate surface where the same work may already be carded; searching one of the two produces a plan that duplicates an open card.