# Mailbox sender resolution (draft PR 225, t_73077d1f)

Option A of Deep's decision t_7aa8bc4d, unmerged: check `gh pr view 225 --json state` before describing sender selection as live.

- Pure `orderSenders(rows, refs, sentToday)` in `src/lib/mailbox/registry.ts`: reply, thread (contact's first `sent_emails.from_email` in the Task), draft (`email_drafts.mailbox_id`), Task (`campaigns.mailbox_id`), then rotation (fewest sends today, isDefault, newest; `config.rotation !== false`). Steps 1 to 4 return only their mailbox or nothing; the sender answers `sender_unavailable` or the guardrail code and never swaps.
- `pinned` is no longer written anywhere; `Make default` is a tiebreak. Old `pinned` keys stay for a rollback build.
- `GET /api/mailboxes/rotation` calls the same function, so "sends next" matches the send. It reports a never-checked InboxKit domain as `domain_unchecked` (the guardrail wording "has not been health-checked yet" is the match).
- Proof recipe: drive `sendStandaloneDraft` and `sendReplyDraft` on the local D1 with real guardrails; wrap `runSendGuardrails` with `lastSentFn: null`, cached health null, live health healthy, write no-op. Give each contact its own recipient domain (3 sends per domain per day cap). A mailbox `createdAt` of now is warm-up (cold cap 0, reply cap above 0). Pin `Date` with fake timers inside 08:00 to 18:00 UTC.
- A thread test is armed only if the thread mailbox is also the busiest today: otherwise rotation picks it anyway and the lookup can be deleted green. Seed uppercase `from_email` only next to lowercase filler sends, since the day count matches the address exactly.
- Eval harness (same file on main and the branch, JSON lines per send): attached to t_73077d1f; results in `docs/evals/2026-12-01-mailbox-sender-resolution.md`.
