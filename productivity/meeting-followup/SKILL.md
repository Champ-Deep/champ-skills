---
name: meeting-followup
description: >-
  Everything after a meeting, in one skill. Intake: file meeting notes, summaries, transcripts or recordings into structured vault knowledge and tasks. Follow-up: act on the meeting for Deep, building the commitment ledger, drafting every deliverable he owes, a prepared-plus extra and a logistics check. Send kit: assemble ready-to-send packages for external meetings (cleaned follow-up email, committed docs, one-pager) staged as drafts. MANDATORY TRIGGER for: pasted meeting notes, summaries or Zoom transcripts, "here are my notes from", "just got out of a call", uploaded meeting audio or video, a wall of text with names, decisions and next steps, "follow up on this", "help me follow up", "what do I owe from this meeting", "get me ready for the next call with [person]", "send kit", "grab the send kit", "documentation emails for my meetings", and the nightly Zoom sweep. Pasted content with no instruction: file it, then offer the follow-up. Replaces meeting-intake and send-kit.
---

## Absorbed modes

| Mode | Use when | Read |
|---|---|---|
| **meeting-intake** | Pasted or uploaded meeting content with no action asked: file it, extract tasks. Step 6 below also calls this | `modes/meeting-intake/MODE.md` |
| **send-kit** | External meeting needs a documentation package staged as drafts, or the weekly follow-up review asks for kits | `modes/send-kit/MODE.md` |

Where the text below says "run meeting-intake" or "file via meeting-intake", read `modes/meeting-intake/MODE.md`. Before appending any task to TASKS.md, dedupe it (vault-keeper, celsus-task-dedupe mode).

# Meeting Follow-up

## The Definition (what Deep means by "follow up on a discussion")

Following up on a discussion means, in priority order:

1. **Deep's commitments come first.** Anything Deep committed to in the meeting gets DONE or DRAFTED before
   the next touchpoint with those people. The failure mode this skill exists to prevent, in his words: being
   left with his pants down, unable to showcase something he promised in the previous meeting. If only one
   thing gets done, it is this.
2. **The prepared-plus extra.** One step beyond the literal commitments: an artifact, analysis, or prep item
   that was not promised but shows the other side we came prepared. One strong extra beats three weak ones.
3. **The chase list.** Commitments OTHERS made to Deep or the team, tracked with owner and due date, with
   drafted nudges ready when they slip.
4. **The logistics guard.** Any "we'll discuss Monday" or "let's reconnect next week" must exist as a real
   calendar event. A follow-up meeting that is not scheduled is a follow-up that will not happen.
5. **File and track.** The meeting lands in the vault and TASKS.md via the meeting-intake skill. Filing is
   necessary but never sufficient; a filed note with undone commitments is a failed follow-up.

## Pipeline

### Step 1: Source the meeting

- Pasted summary or notes: use as the primary source, but if the Zoom MCP is connected, find the matching
  meeting (search_meetings by keywords and date) and pull the transcript. Summaries hide who said "I will."
- Transcript source chain: Zoom first; when Zoom has no transcript for the meeting, search Wispr next
  (`search_meetings` by subject/participant/date, then `get_meeting` for the full transcript). Wispr records
  meetings Zoom never saw (in-person, phone, Meet) and mirrors calendar subjects; local recordings under
  Downloads/Zoom are the last resort. Always pass the server prefix: Zoom and Wispr both expose
  `search_meetings`, and an unqualified call resolves to the wrong one.
- A `notes.wisprflow.ai/shared/...` link is not a transcript source: it can serve an unrelated note or a
  login wall for any id. Before calling a call's wording "unrecoverable", use `get_meeting` with the Wispr
  meeting id, or grep the watcher's stored tool result for the register quote:
  `sqlite3 -readonly ~/.hermes/state.db "select id from messages where role='tool' and content like '%<quote>%'"`.
  A follow-through card that maps a promise to a tool must quote the transcript lines that name it.
  The same applies to softer wording: "detail beyond the summary line not seen" or "summary read only" is
  an unrecoverable claim too. `get_meeting` returns the summary and the transcript in one result, so read
  the transcript body (grep its `Speaker` lines for the topic's words) before writing that a role, duty or
  figure "was not said". One role-evidence readout said nothing past "for data selling" was said, while the
  stored result held the business line, the KRA basis and the multi-channel condition verbatim.
  Grep the claim's plain words (month, place, "booth"), not the proper noun: speech-to-text garbles event
  and product names (GITEX came back as "JITEX", "Arjatex" and "Architex" in one tape), so a search on the
  official name reads 0 hits. One readiness brief called a summary's "end of March booth in India" summary-only
  while Speaker 1 said "end of March is when we're looking to showcase in Arjatex India. It'll be a small booth".
  Quote garbled names as transcribed and put the reading in brackets.
- Sweep the mailbox for the same evening (Outlook `$search="keyword AND received>=YYYY-MM-DD"`): follow-ups
  get emailed after the call, and final pricing, attached decks, and internal decisions live in mail bodies
  and attachments. A ledger built from the transcript alone misses commitments that were sent rather than said.
- Scheduled sweep: recover the latest state-bearing response from the same watcher before pulling. A `[SILENT]` response has no state; look past quiet runs in the cron outputs and then the watcher's recorded assistant turns. In the session store, match `source='cron'` and the watcher title as well as any legacy job ID in `sessions.id`: newer cron runs use opaque session IDs. First-run fallback applies only when neither source has a watermark. Calculate the 48-hour overlap from that watermark, page through Wispr, and compare exact meeting IDs in code before fetching transcripts. Require a successful outer cron header and its actual response section before parsing state. A failed wrapper can contain an embedded `## Response` from the previous-output prompt, so a last-heading split alone is not a valid recovery check. If the newest non-silent response has a clipped or malformed processed line, carry forward the latest intact response line and add any missing intervening meeting IDs only after corroborating each exact ID against the source-linked task rows and board cards. Never infer a UUID from a clipped token. A malformed ID can coincide with valid-looking changes elsewhere in the same line. Keep the earlier intact ordering and validate genuinely new IDs against the current result or a source-linked recap; do not union all syntactically valid differences. For an intentional skip with no task or recap by design, corroborate the exact live ID, title and end time against the successful response that recorded the skip. Keep the prior watermark on quiet runs and honor the exact suppression token.
- A calendar-linked recording can have the full invite duration in `start` and `end` even when the transcript is only a few seconds and the guest declined. Open the transcript when the duration is suspect, treat a declined invite with no substantive discussion as processed without follow-up, and check for a separate rescheduled invite before acting. Do not attach the old capture or its action items to the new invite just because the titles match.
- **A thin external transcript is not proof of a no-show.** When a finalized external meeting comes back with a handful of fragment lines, or its external attendees are marked as never speaking, do not file it as skipped: a dead recording looks exactly like an empty room. Report one `MISSING TRANSCRIPT` line carrying the meeting title and the external attendees' addresses, so Deep can give the two-line outcome only he has; card it `needs_input` in the DECISION / A recommended / B / C shape (supply outcome and owner, light check-in, or hold); and build whatever pack the invite and related mail support meanwhile. Only an invite that actually shows a decline is a skip. Reconcile speaker-only aliases with calendar attendee rows before applying the spoke flag: the invite row can say `spoke: false` while a separate same-name speaker row carries the guest's full conversation. Check the transcript and attendee address together; do not flag a substantive guest conversation as missing.
- get_meeting_assets returns a huge payload; save to file and extract with jq (transcript_items, content_markdown), never read raw into context.
- For the scheduled meeting watcher, missing attribution or a missing team input is not a decision for Deep. Put the speaker assumption on the work card. If a promised update lacks its substance, give the inbox lane an explicit fallback: check existing mail, then draft a narrow internal ask to the verified functional owner for the existing input or who holds it. Do not stage a blank forward, invent the unnamed listener, or block on Deep to confirm ownership. Keep the original update open until the input arrives.
- Speaker resolution: "my notes" transcripts label people Speaker 1/2/etc. Identify Deep by voice: he is the
  one coaching, setting strategy, and saying "I'll send you the plan from my end." Verbal tics: "things like
  that", "you know", "incredibly important". If identity is genuinely ambiguous, ask once via AskUserQuestion.
  Normalize mangled names against known people (transcripts garble Indian names constantly).
- Treat named labels as unverified too: a real person's name can sit on another's lines, and one label can
  change identity mid-transcript when participants drop off or diarization drifts. Attribute each commitment
  by content (who would plausibly owe it: client side vs ours, which role), cross-check against invite
  attendees, and mark the attribution CONFIRM whenever it changes who owes what.
- A feature demo is not a commitment to grant access, connect an account, import data, or publish. If a parallel Zoom summary turns the demo into action items and the full transcript does not, annotate the source record and effort entry point with the narrower reading. Before drafting an internal announcement workflow, search by both policy and case-list terms for the existing private plan. A later open HR/title check holds the named announcement, not the reusable communications draft.
- If the full transcript is about a different meeting than the attached calendar title, retain the recording ID
  and share link, file under the recorded subject, and document the mismatch. Do not infer client attendance,
  commitments, recipients or invitees from the unrelated event. Corroborate internal names independently.

### Step 2: Build the commitment ledger

A table with: owner, commitment (verbatim where possible), due date (absolute, never relative; resolve
"Monday" against the meeting date), beneficiary, and status. Three sections:

- DEEP OWES: his commitments. Every "I'll", "I will", "let me", "from my end" spoken by Deep.
- OWED TO DEEP: others' commitments, the chase list.
- PENDING CONFIRMATION: facts or inputs someone must confirm before work can finish. Mark dependent
  deliverables as partially blocked, and finish every unblocked part anyway.

### Step 3: Draft every DEEP OWES deliverable

For each commitment, produce the actual artifact: the plan, the document, the reviewed script, the email.
Drafts by default. When Champ asks for the mails to go out, send them instead of leaving drafts: informational content only, never a decision made on his behalf, then follow `mail-send-and-agent-handoff` (format check, Sent Items check, tell Hermes so it deletes its matching draft). Ground every claim in the transcript or vault; mark assumptions
with CONFIRM flags rather than inventing specifics. Before relying on an artifact (deck, doc, spreadsheet)
pulled from mail or the vault, open it and confirm it is the current version: filenames and subjects get
reused across rounds, so an attachment that matches by name can be an earlier iteration. Verify by content
(dates, figures, named initiatives), not by filename, and name the version you verified when recommending
it for send. Apply standing rules: no em dashes ever, no section-number
tags, correct entity names, Lake B2B vs SPAN client separation where relevant, and the 360 mode the meeting revealed (`reach`, `modes/champions-growth-profiler/references/champions-360.md`) when it differs from the one it was booked under.

### Step 4: Add the prepared-plus extra

Ask: what will the next meeting need that nobody asked for? Typical winners: an acceptance-criteria table to
judge what the other side is presenting, a one-page recap that reframes the problem, a tracker or template the
team can adopt on the spot. Pick one, build it well.

### Step 5: Run the logistics guard

Check the calendar for every future touchpoint mentioned in the meeting. Missing: flag it at the top of the report (or draft the invite if calendar write access exists). Existing: confirm Deep is an attendee.
- Read `get_calendar_view` as UTC: Graph returns `start`/`end` with `timeZone: "UTC"` whatever zone the event was created in, so shift +5:30 for IST before calling a slot free or proposing a time (a meeting stored at 09:30 UTC is 15:00 IST). The view also still returns canceled occurrences (`isCancelled: true`) and invites Deep never answered; filter both, or a cancelled series reads as a booked slot.

Before creating an ideation booking card, check for an unbooked card for the same working session.
When a later recording adds scope or verifies an invitee, update that card and its prep note instead of
creating a second invite. Mark old invite payloads superseded, recheck availability and duplicates, and
keep private sources out of the invite.

### Step 6: File via meeting-intake

Run the meeting-intake pipeline: vault note in Calendar/Meetings/, tasks into TASKS.md, cross-links. Dedupe
against existing tasks.

### Step 7: Report, glanceably

Deep reads roughly a third of any output, so the report must land in 10 seconds:

```
FOLLOW-UP: [meeting] ([date])
READY: [n] deliverables drafted  -> [filenames]
YOU OWE (next touchpoint [date]): [item] DONE / [item] DRAFTED / [item] BLOCKED on [x]
CHASE: [person]: [item] (due [date])
CALENDAR: [call] scheduled Y/N
CONFIRM: [the one or two inputs needed to unblock]
```

Deliver files via SendUserFile as they are produced. If the desktop vault is reachable, also commit the
vault note.

## Edge cases

- Before calling any follow-up unsent, read Sent Items: Champ often sends the drafts himself, and his Hermes agent may already have drafted or sent the same follow-up. Read Drafts too and do not make a second copy.
- Multiple meetings in one day (sweep mode): sources for each meeting are the calendar, Zoom summaries, Wispr Flow notes, Sent Items and Drafts; one ledger per meeting, one consolidated report, commitments
  merged into a single YOU OWE list sorted by next-touchpoint date.
- A commitment already satisfied by an existing vault artifact: link it, do not rebuild it.
- Meeting with no commitments by Deep: run intake, produce the chase list, skip drafting.
- Sensitive or external-facing mails that commit Champ (offers, pricing, terms, anything he has not decided): always drafts, clearly labeled, never sent.
- A "call vs paper" comparison cites the counterparty's newest document per clause, not the first one read.
  List every dated written version first (proposal, draft agreement, MOU), then fill each "in writing"
  cell from the latest one that covers it. A schedule that quoted an 11 Nov "standard or expedited" offer
  as the written position missed that the vendor's own 16 Nov draft had already picked standard and dropped
  the premium, and that its "targets are not a payment condition" clause conflicts with milestone-gated
  advances.
- Superseding your own earlier artifact: in the same run, comment the new path and sha256 on every card
  that still points at the old one (grep open cards for the old filename). Otherwise the downstream lane
  attaches the superseded file.
- **One external meeting, one package.** An external intro, discovery, kickoff, demo or partnership call
  gets a single staged follow-up addressed to its attendees, not one mail per promise: the recap and next
  steps, every deck showcased or promised on the call, and the standard Mutual NDA when one was discussed.
  Resolve assets against `Atlas/Context Docs/` and `Atlas/Clients/<Company>/`, accept only `.pdf` / `.pptx`
  / `.docx` / `.html`, and put the verified absolute paths on the staging card so the attach step reads
  them; a `.md` note is a link, never an attachment, so it never substitutes for the deliverable. Chain the NDA as the parent of the package so the pack promotes when the
  sign-ready file lands, and report an asset that cannot be found as `MISSING DECK: <name>` while the rest
  of the pack still ships (the send-kit mode holds the pack mechanics). Whether such a pack may be tagged
  for auto-send instead of drafting is decided in `permissioned-send-lane`, see its
  `references/ms365-auto-send-rollout.md`; while any rollout gate is open, stage the draft.
