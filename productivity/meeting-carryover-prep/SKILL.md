---
name: meeting-carryover-prep
description: "Use before a recurring team or venture meeting: build the carry-over list so nothing from earlier meetings, strategy sessions or mails is dropped, with each item's owner, status and source."
version: 1.0.0
author: Champ
license: MIT
metadata:
  hermes:
    tags: [meetings, follow-up, carry-over, action-items, weekly, team]
    related_skills: [meeting-prep, meeting-followup, weekly-team-showcase, mail-send-and-agent-handoff, shared-context-filing]
---

# Meeting carry-over prep

Absolute no-nos: Champ's 21 signs of AI slop, in `design/skills/design-director/references/ai-slop-signs.md`. That list beats anything below, including named styles and references.

Recurring meetings (a venture's weekly, a club or team review, a leadership forum) lose items between sessions: an ask in a mail nobody answered, a commitment from a strategy session, a deadline someone mentioned in passing. Champ's ask for these preps is plain: **nothing dropped from earlier meetings and strategy sessions.**

## When to use

- "Prep me for the <team> meeting", "what's open from last time", "make sure nothing is dropped".
- The day before or the morning of a recurring meeting.

## Inputs

- The meeting name and its last two or three dates (from the calendar).
- The attendees and the team mailbox or group, if any.

## Steps

1. **Collect every earlier source** since the last meeting, and the one before it:
   - recaps and action mails sent after each meeting (Sent Items, and replies to them);
   - Zoom summaries and Wispr Flow notes for those meetings, plus any strategy session that touched the same team;
   - the team's own mails to Champ since then;
   - task lists, decision pages and the shared context index for that team.
2. **List every ask and commitment** found, one row each: what, who owns it, the due date as the source states it, the source (meeting and date, or mail and date).
3. **Check each row at its source today.** Search mail and chat for later news on it, sent mail included. Mark it:
   - **Done** (with where you saw it),
   - **Moving** (progress seen, not finished),
   - **No reply** (asked, nothing since; say how long),
   - **At risk** (a date passes before the meeting or within a week),
   - **Changed** (a later message moved the date, owner or scope; give the later version and say so).
   Where two people disagree and nothing later settles it, leave the item open and note both versions.
4. **Add what is new** since the last meeting that the team must decide.
5. **Order the list:** at risk, then no reply, then decisions to take in the room, then moving, then done (collapsed).
6. **Deliver** as a short carry-over list in the chat, and as a page or slides when Champ presents it (`weekly-team-showcase`, built through `design-director`). Name owners as the team knows them.
7. **After the meeting**, run `meeting-followup`; if Champ asks for the open items to go to the team, send them with `mail-send-and-agent-handoff` and file the list with `shared-context-filing`.

## Rules

- A row without a source does not go on the list. A row with an unclear owner says "owner not named".
- Employment, pay and performance items never go on a shared list; they go to Champ alone.
- Dates are shown as the source gave them, never estimated.
- Keep it short: one line per item, detail behind an expandable row.

## Hand back

The count of open items and how many are at risk, then the list. Say which sources were not readable (for example a call with no notes).
