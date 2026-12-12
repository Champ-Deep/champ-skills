---
name: one-way-doors
description: Use when code, an agent or an automation can send, delete, pay or publish.
tags: [proof-first, safety, approvals]
---

# One-way doors

Rule 4 of `proof-first`. A bad paragraph can be fixed; a sent email, a deleted record, a payment or a published page cannot be taken back. Those changes get a person or a hard block every time. Everything reversible goes to automatic checks.

## The four doors

| Door | Examples | Guard it needs | Deeper skill |
|---|---|---|---|
| Send | email, SMS, WhatsApp, Slack, voice calls, webhooks that reach people | an approval step for the exact message, an allowlist outside production, a dry run by default, a daily cap even behind approval | `permissioned-send-lane`, `outbound-send-verification` |
| Delete | `DELETE`, drops, purge jobs, file and bucket deletes | archive first; a hard delete only by a person, behind a confirm that shows the count | `risky-changes` |
| Pay | charges, refunds, payouts, orders, domain and mailbox buys | a confirm screen with the total, a per-day cap, an idempotency key | `auth-and-spend-caps` |
| Publish | deploys, public pages, posts, releases | a preview first, and a person who promotes it | `live-deployment-discovery` (to check what is live) |

## How the repos enforce it

- `proof.py doors` flags new send, delete, pay or publish lines in a pull request. The check stays red until a person, not a bot or an app, adds the `one-way-door-ok` label. A new push takes the label off, so the yes always covers the code as it stands.
- Edits to the checks themselves are a door too: `.proof/`, the proof-first, fresh-review and skill-tests workflows, and in champ-skills the kit, its tests and visual-verify's copy of the checker.
- Agents never add `one-way-door-ok` or `no-proof-needed`, and never edit `.proof/` to make a check pass.
- `python3 .proof/proof.py doors --all --audit` lists every door line already in a repo.

## Adding a guard to an existing door

1. Write the test first. It drives the door with the guard missing, and running it must fail (the email goes out, the row is gone).
2. Add the guard, and run the same test until it passes by showing the refusal (a 409, the approval queue entry, the confirm dialog).
3. Update the door's row in `FEATURE_MAP.md` with the guard and the test.
4. The PR's Proof section carries both runs.

## Open doors with no guard (drafted from code, 7 Dec 2026)

A snapshot. The current list is the door column of each repo's `FEATURE_MAP.md`.


- **Event Scout:** every successful card scan fires the "accepted" email webhook, with no approval step.
- **ChampHarbinger:** the warm-intro handoff email sends with no approval.
- **ChampHarbinger:** InboxKit domain and mailbox Place order has no confirm.
- **ChamPDF:** Send for signature goes out with no confirm step.
- **ChampOracle:** a committee account delete runs with no confirm step.

Each needs its own PR, built as above. Which comes first is Champ's call.

## For agents and automations

- A person approves the exact item before an agent sends, deletes, pays or publishes it. A yes to something similar last week does not carry over.
- Give agents archive instead of delete, drafts instead of send, preview instead of publish.
- A factory or scheduled agent about to act with nobody watching goes through `factory-decision-gate` first.
- Put a cap on every send path, even one behind approval, so one mistake reaches a few people, not a whole list.
