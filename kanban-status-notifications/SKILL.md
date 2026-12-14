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

1. `kanban_show` the card first. Read `status`, `current_run_id`, the `runs` list with each run's `outcome`, and the newest comments. The live card is the source of truth; the notification body is not. Then check each factual claim against the artifact it names:
   - PR: `gh pr view`. Shipped change: `curl` the live URL. Suite claim: the test log.
   - Patch claim: re-derive `git format-patch --stdout <base>..<sha>` from the repo and compare it byte for byte with the proof file, then count em/en dashes in the diff. A mismatch means the proof file is stale, not that the commit is missing.
   - Screenshot claim: open the image itself, never the file listing.
   - Evidence location: run metadata `artifacts` are workspace filesystem paths, not card attachments, so an empty `kanban_attachments` means look under `<workspace>/proof/`, not that the proof is absent.

   A current card does not make its quoted summary true. If a handoff reports a red suite, require the verdict that follows it to say which assertions the run never reached.
2. Compare the notified verdict with the newest run. An older `changes_requested` next to a newer `completed` run with `review_outcome: approved` means the work was fixed and approved; a `done` card with `current_run_id: null` is already routed.
3. Check what home the work already has: children, parents, comment threads, successor cards. Create nothing until you can name a gap no existing card covers. Search the board by the defect's own words (hostname, selector, page title) before reporting a new problem: live defects are frequently already carded and merely paused in `scheduled`, so name the existing card id instead of creating a twin.
4. Reconcile on the card in one comment: what the notification claimed, what the live runs show, and what you deliberately did or did not do. Read the comment back before reporting it as written. Report state, never your own inaction: re-read the comment list and re-fetch the artifact (URL, branch, job, preview) in the same turn as the reply, because a parallel session can act on the card between your ruling and your report, and "nothing was deployed" written from memory becomes false two minutes later.
5. Report one line: routed already, or the single decision that needs Deep.

## Routing a card the notification got wrong

- **A handoff brief can name a base that no longer exists.** A brief written against a branch that has since merged sends the work into a dead end, and local `origin/main` can be stale when the fetch fails. Confirm the named branch still exists on the remote (`gh pr view`, `git ls-remote`) before the work is judged or committed. When the worker is already running, write the corrected route so the reviewer can act on it without reading your comment: an in-flight run may never see it.
- **A block or review notification naming an `archived` card is a stale escalation, not live work.** Read the archival comment: it names the successor cards that absorbed the work. Check those instead, then report the disposition in one line. Never unarchive, reopen, or re-dispatch a superseded card.
- **`kanban_request_review` only accepts a card in `running` or `ready`; it errors on `done` or `archived`.** Do not force a retro review onto a completed card. First check its `children`: if an integration or release child already ran the reviewer and approved the same artifact, the review exists downstream and the gap is closed. Only if no child covered it is there a real gap to report.
- **A parent that sat unclaimed can be decomposed after its work already exists.** The notified card may be perfectly routed while the drift sits on its parent: the decomposer rebuilds children from the card body, never from the parent's `runs[]`, so it emits ready children that rebuild surfaces an earlier reviewer round already approved. Diff each ready child's title against the parent's run history and approved commits before treating the children as the route, and surface the fold-in-or-rerun choice as a decision with a recommendation instead of letting a silent rebuild start.
- **A `capability` block claiming missing access gets two reads before it reaches Deep.** Access blocks park the card on his desk and invite a credential request nobody can answer, so verify instead of forwarding: (1) read the newest comments, which the notification payload omits, because a second main-lane session routinely answers the same alert and may already have ruled on the complaint; (2) read the tool the lane says it lacks, because the helper scripts usually carry a documented fallback the lane skipped (a local server standing in for a failed publish) and the alert never mentions it. Where the fallback exists, publishing is not blocked and the credential request disappears; a lane handed a `deploy` step in its brief should also be told in the brief which fallback to take when the publish fails, because blocked-on-access is the move it reaches for by default. Two main-lane sessions ruling the same block minutes apart, each confident, leave the card with opposite instructions: the comment read is what stops that. Unblock with the fallback named when one exists, and say in the comment which of the two the block really was.
- **A card sitting in `scheduled` with a `needs_input` run is a decision that never reached Deep** (the shelf paused it before dispatch). Surface the decision verbatim as a decision card in the report; do not re-block it, the block loop already fired.

## A repeat notification for the same card

Two notifications for one card in quick succession are usually one event delivered twice, not a new state change. Check the subscription in the board db (`kanban_notify_subs`, read-only): when `last_ping_event_id` equals the id of the last block/review event, the ping already fired for that event and no newer one exists. Confirm no new event landed after it, then answer with the same standing one-liner. Do not reconcile again, do not re-block (a second block on an unchanged card only bumps `block_recurrences` toward auto-escalation), and create nothing.

## Pitfalls

- **Acting on the stale half of a mixed notification returns approved work to the implementer.** The status line and the quoted review feedback can come from different runs. Diff them against `runs[]` before requesting changes or spawning a fix.
- **Never edit an artifact after approval to fix a stale fact.** Reviewer retros recompute the file's sha against the approval record, so a post-approval edit turns a clean hash match into an apparent mismatch or a tampering flag. Correct the fact on the current working copy, record the delta in a card comment, and send a changed file through a fresh review round. A dated snapshot label on an approved file is the honest state; leave it.
- **Approval of a document is not approval of what it describes.** An approved brief, page or handoff never implies a send, a payment, an acceptance or a booking happened. Say which one is still open.
- **A card body is mutable, and the notification may quote a body that has already changed.** An auto-decomposer can rewrite a body while the card sits in review, leaving items that read as specified in the parent card and point back at themselves. Recover the original contract from the creating session's records and the reviewer's evidence, write the lost wording onto the card, and never judge downstream work against the current body.
- **Review-verdict routing and evidence checks live in `sdlc-review`.** Load it when you are the reviewer rather than the notification recipient.
- **A fixed bottom nav or floating toast drawn over content in a screenshot is not proof of an unreachable control.** Fixed overlays render at their viewport position in every capture regardless of scroll, so scroll the control into view and read its bounding box against the overlay's top before reporting an overlap as a defect.
