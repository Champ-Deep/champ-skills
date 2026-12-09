# Triaging a batch of automatic board alerts

Section 1a of SKILL.md holds the rules (read the record, not the headline; never re-verify work that already shipped). This file is the mechanics for when several alerts land in one turn, which is how dispatcher completions arrive after a long run.

## One read-only pass over the board

N `kanban_show` calls re-run the same joins and burn a call per card. Open the board database read-only and take every id at once:

```python
import sqlite3, os, time
con = sqlite3.connect('file:' + os.path.expanduser('~/.hermes/kanban.db') + '?mode=ro', uri=True)
for i in ids:
    print(i, con.execute('select status,assignee,priority from tasks where id=?', (i,)).fetchone())
    for kind, payload, ts in con.execute(
        "select kind,payload,created_at from task_events where task_id=? "
        "and kind not in ('heartbeat','linked') order by created_at desc limit 4", (i,)):
        print(time.strftime('%m-%d %H:%M', time.localtime(ts)), kind, (payload or '')[:3000])
    for author, body, ts in con.execute(
        'select author,body,created_at from task_comments where task_id=? order by created_at desc limit 2', (i,)):
        print('comment', time.strftime('%m-%d %H:%M', time.localtime(ts)), author, '|', body[:600])
```

Tables and what they carry:

- `tasks` - `id`, `status`, `assignee`, `priority`, `title`.
- `task_events` - newest first; `kind` of `worker_result` (payload has the run summary), `blocked` (payload `reason`, the DECISION text), `scheduled` (payload `reason`, e.g. a WIP shelf), `comment`. Ordered ascending, so `desc limit N` is the recent history.
- `task_comments` - `author`, `body`, `created_at`.

`?mode=ro` is the whole point: the read cannot mutate the board. Reads may go through SQL; every write stays on the `hermes kanban` CLI or the kanban tools, because those are what record the events and notifications the dispatcher and dashboard read.

## What the timestamps decide

Compare each alert's `created_at` with the work already reported in this session:

- Older than the report you already gave: stale. One line saying so, plus what is still open. Do not re-run the verification.
- Newer than anything you have reported: real, treat it as a fresh alert.
- A `worker_result` on a card whose status now reads `done` or `scheduled`: the run finished and something later moved it (a review, a WIP shelf). Read the newest run, not the alert's headline label.

## Routing a defect you find in triage

Stale alerts are still where you read the code. When that reading turns up a genuine defect, the destination is the open card that will do the work: comment it there with the evidence and the exact requirement, then tell Deep in chat which card now carries it. Never re-open the finished card to record it, and never leave it only in chat, because the next worker reads the card and a chat-only correction dies with the turn.

When the defect is instead a finished commit that no open card will carry (the card that made it closed with no children and no PR), the destination is a link, not a comment: `hermes kanban link <commit-card> <shipping-card>` plus one pointer comment on the shipping card with the branch, head sha and what it fixes. Creating a new card for it duplicates the release work and puts a second owner on one commit.

Before quoting any claim from a `Result:` line, settle it with a read (see "Verify the artifact claim" in SKILL.md section 1a): `git ls-remote` for push and branch claims, the newest run's `profile` and `outcome` for approval claims, and `gh pr view <n> --repo <owner>/<repo> --json headRefOid,headRefName,isDraft,state` for the head an alert's `@<sha>` quotes. The alert text never changes once composed, so a pushed fix makes the alert stale in one direction only: report which sha you read, not the sha the alert carried.

A review verdict arrives with side questions the reviewer raised but deliberately declined to block on. Answer those on the card that owns the later step, not on the implementation card: the verdict goes back to the implementer as the whole scope of the next round ("these two items, nothing else"), while a question about release ordering, merge sequencing or product policy is ruled on the release or gate card by a comment naming the ruling and that it applies when that step runs. Both readings also go in the chat reply, because the alert turns are the only place he sees them.
