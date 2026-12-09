# Multi-email chat requests: one inbox card, all drafts

When Deep asks for several related emails in one message (a follow-up, an intro, a separate thread), the main lane has no mail tools, so the work splits into what the main lane researches and what the inbox lane verifies live.

1. **Vault-side research first, in the main lane.** `Atlas/Email Triage/<date>.md` for what is already staged or answered, the filed meeting note in `Calendar/Meetings/` for what was promised, and the relevant `Efforts/...` Meeting Log for the substance of any insight he wants forwarded. Findings become facts in the card with their source path; anything not found is written as "not found in the vault", never guessed.
2. **One inbox card carries every draft.** For each mail: full To/Cc/subject/body as written (voice per `deep-email-voice`), plus the source paths so the worker can verify before staging.
3. **Numbered pre-draft steps only a mail-enabled lane can run:** search Drafts and Sent for duplicates of each subject; read each recipient's latest inbound so no draft ignores mail already sent (reply on the live thread where one exists); corroborate each address against a recent message.
4. **`HARD CONSTRAINTS` block:** topics from the same meeting this batch must not mention, stated as literal exclusions. The worker sees only the card, so an unlisted exclusion cannot be inferred.
5. **Acceptance:** every draft staged `isDraft: true`, zero em or en dashes, read-back verified, then the card creates ONE child `needs_input` decision card naming each draft's subject, recipient and webLink, so one reply from Deep clears the whole batch.

Rule: what the main lane could not read live is an instruction to the worker, never a claim in the report.
