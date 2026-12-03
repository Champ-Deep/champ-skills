---
name: kanban-status-notifications
description: Use when a task-status notification needs a verdict.
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [kanban, notifications, review, routing]
    related_skills: [sdlc-review, kanban-task-intake]
---

# Kanban status notifications

An automatic task-status notification (completed, blocked, review feedback) is assembled from card history, not from current state. It can arrive quoting a verdict that a later run already superseded. Reconcile before you act.

## When to Use

- An automatic kanban task-status notification lands (completed, blocked, or review feedback) and you must decide the next step: leave it, reconcile it, or surface a decision.
- You are the notification recipient in the main lane. The reviewer lane uses `sdlc-review` for verdicts and evidence checks.

## Procedure

1. `kanban_show` the card first. Read `status`, `current_run_id`, the `runs` list with each run's `outcome`, and the newest comments. The live card is the source of truth; the notification body is not.
2. Compare the notified verdict with the newest run. An older `changes_requested` next to a newer `completed` run with `review_outcome: approved` means the work was fixed and approved; a `done` card with `current_run_id: null` is already routed.
3. Check what home the work already has: children, comment threads, successor cards. Create nothing until you can name a gap no existing card covers.
4. Reconcile on the card in one comment: what the notification claimed, what the live runs show, and what you deliberately did or did not do. Read the comment back before reporting it as written.
5. Report one line: routed already, or the single decision that needs Deep.

## Routing a card the notification got wrong

- **A block or review notification naming an `archived` card is a stale escalation, not live work.** Read the archival comment: it names the successor cards that absorbed the work. Check those instead, then report the disposition in one line. Never unarchive, reopen, or re-dispatch a superseded card.
- **`kanban_request_review` only accepts a card in `running` or `ready`; it errors on `done` or `archived`.** Do not force a retro review onto a completed card. First check its `children`: if an integration or release child already ran the reviewer and approved the same artifact, the review exists downstream and the gap is closed. Only if no child covered it is there a real gap to report.
- **A card sitting in `scheduled` with a `needs_input` run is a decision that never reached Deep** (the shelf paused it before dispatch). Surface the decision verbatim as a decision card in the report; do not re-block it, the block loop already fired.

## A repeat notification for the same card

Two notifications for one card in quick succession are usually one event delivered twice, not a new state change. Check the subscription in the board db (`kanban_notify_subs`, read-only): when `last_ping_event_id` equals the id of the last block/review event, the ping already fired for that event and no newer one exists. Confirm no new event landed after it, then answer with the same standing one-liner. Do not reconcile again, do not re-block (a second block on an unchanged card only bumps `block_recurrences` toward auto-escalation), and create nothing.

## Pitfalls

- **Acting on the stale half of a mixed notification returns approved work to the implementer.** The status line and the quoted review feedback can come from different runs. Diff them against `runs[]` before requesting changes or spawning a fix.
- **Never edit an artifact after approval to fix a stale fact.** Reviewer retros recompute the file's sha against the approval record, so a post-approval edit turns a clean hash match into an apparent mismatch or a tampering flag. Correct the fact on the current working copy, record the delta in a card comment, and send a changed file through a fresh review round. A dated snapshot label on an approved file is the honest state; leave it.
- **Approval of a document is not approval of what it describes.** An approved brief, page or handoff never implies a send, a payment, an acceptance or a booking happened. Say which one is still open.
- **Review-verdict routing and evidence checks live in `sdlc-review`.** Load it when you are the reviewer rather than the notification recipient.
