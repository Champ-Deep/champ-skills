# Board reset (Deep asks to clear a stale board)

A reset is the ruling pass (SKILL.md 1e) with the sensitive hold lifted for age. Use it when he says the board is stale and to finish or clear it.

1. Back up `kanban.db` with the sqlite backup API before the first write.
2. Start the archive run first, in the background, and build the report while it runs. The apply script takes about 12 s a card while lanes are busy, so 600 cards is two hours.
3. Archive shelved cards idle 15+ days. Archive a child only when every open parent is in the plan, and order the plan leaf first, or the child promotes to ready and spawns.
4. Never archive an OUTPUT REVIEW card, whatever its age: it is finished work he has not opened. Archive only its pointer cards and list every output in the report.
5. Leave fresh cards alone except moot, past date and duplicate ones. Nothing in a reset is decided for him.
6. Read the PR state before holding a merge card: `gh pr view N -R <repo> --json state,mergedAt`. MERGED or CLOSED is evidence, archive with the date. Nothing closes a merge card when the PR merges, so the shelf fills with questions already answered on GitHub. Replace the remaining per-PR cards with one main lane card that writes a verified merge sheet and blocks with a single DECISION.
7. Fold the archived security cards into one verification card (non-secret evidence only, one runbook, one decision) so a live exposure does not vanish with its card.
8. Release transient blocks by clearing a dead provider pin (`hermes kanban set-model <id> none`), comment, then unblock. Read `last_failure_error` first: the cause is usually one provider sign-in or one exhausted window, not the card.
9. After the archive and release runs, reconcile the apply log against a fresh read of every planned card ID. Count transitions applied, cards already in the target state, skips still open, and errors separately: a clean exit and one log line per ID do not prove every transition happened. For retained children of archived parents, check live dependency state and promotion history; distinguish release by archival from release by a different parent's completed review. Build the report from the readback, and label any pre-run decision and output counts as snapshots rather than current totals.
10. Say plainly how much agent-doable work the board held. Separate queued, admitted, running, review, and decision-gated work; a board of shelved questions cannot absorb a usage target. Verify the named provider's limiting window and reset time before promising a burn target, and report the burn cutoff separately from the provider reset.
