# Draft outcome audit: drafted vs sent vs discarded

Answer "what did the bot draft that never went out, and why" by reconciling three sources that each hold a third of the answer. Read-only: never touch the mailbox, never rerun the bot.

| Source | Holds |
|---|---|
| `~/.hermes/profiles/inbox/inbox-bot/state.json` | every `DRAFT` action: imid, conversationId, ts, subject, from/to/cc, model. **No draft text.** |
| Outlook `drafts` + `sentitems` | what is still unsent, what actually went out |
| `Celsus/Atlas/Email Triage/<date>.md`, section `### Drafts created` | intent: P, Why, Notes including the `[CONFIRM]` list the bot knew it needed |

## Procedure

1. **Extract the DRAFT actions** from `state.json` (filter `action == 'DRAFT'`). These are the bot's claims; anything else in Drafts is Deep's own mail, so list it separately instead of counting it as a draft outcome.
2. **Pull Drafts and Sent Items with a script that writes its own result to a file.** Spawn the stdio ms365 server the way the bot does (`inbox_bot.McpMail`, `account=None`, `env -u PYTHONPATH -u PYTHONHOME`, plus `NODE_OPTIONS=--network-family-autoselection-attempt-timeout=2000` when fetches fail), page `list-mail-folder-messages` on both folders (each call returns one message with `has_more: true`), and write a JSON file in scratch. Do not parse the script's stdout: the server interleaves JSONL audit lines with your own prints, so stdout is not your data.
3. **Join on `conversationId`, never on subject.** A draft and its sent copy live in the same conversation; subjects mutate under `Re:`/`FW:` prefixes and the triage report truncates them. Match triage-report rows to messages on sender address plus the first ~60 subject characters.
4. **Classify each original inbound message:**
   - draft exists + a sent message in the same conversation dated after it -> replied (Deep used the thread)
   - draft exists, nothing sent -> pending (list these: unsent work)
   - draft gone, nothing sent -> discarded (Deep rejected it). To say "he deleted it" rather than "it never existed" you must also read `deleteditems` for the same id or subject; without that read, name the bucket "no reply, draft not present".
   - original message id unresolvable -> count it separately and say so
5. **Grep every SENT body for leaked markers** before reporting the lane healthy: split the body at `________________________________` (the reply divider) and look for `[CONFIRM` and for em/en dashes. Inline `[CONFIRM: ...]` tags are the bot's missing-fact syntax, so one that survives into Sent Items is a placeholder shipped to a real recipient. A pass that only reads Drafts cannot see this. Do not stop at a named-tag list (CONFIRM, AMOUNT, NAME): also sweep the authored part with `\[[A-Z][A-Za-z0-9 /&'_-]{1,60}(:[^\]]*)?\]`, drop known-good tags (ticket ids, `[EXTERNAL]`, `[sreedeep.s]`), and read every remaining hit. A named-tag regex missed a sent mail carrying `[LIST TO BE ADDED]`, `[BOOKING PAGE LINK TO BE ADDED]` and `[VENDOR NAMES TO BE ADDED]`; stage cues like `[Click]` surface the same way and are reported as leads, not leaks.
   Timing for the replied bucket: list every Sent message in the conversation (`top=50`, then sort), never `top=1`. Graph returns the oldest first, so `top=1` reported sends from weeks before the bot draft as its outcome (one sample: 15 "sent", of which 2 had no send after the draft). Record the first send after the draft ts, and count "earlier send only" as its own bucket.
   Numeric grounding: never ground a token by its bare digits. `16 December` reduces to `16`, which appears in almost any thread, so a digit-presence check marked 32 of 32 short tokens grounded and checked nothing. Match the number with its unit or month (`16 Dec`, `INR 4,000`, `42%`), and hand-verify the amounts and rates with evidence tails.
6. **Explain the discards by pattern, not one by one.** Bucket the discarded set by why no reply was warranted: Deep not on To (alias forwards, cc-only), trade-inquiry scams, machine senders (Zoom, Intercom, noreply), HR approvals and status reports, quick scheduling pings, mail owned by another person. Map each bucket to a concrete `no_draft_rules` entry so the output is actionable.
7. **Deliver to `Celsus/Atlas/Email Triage/Audits/<date> <topic>.md`** with the raw rows JSON beside it: counts table first, leaked markers with recipients and send times next, then the discard-pattern table with suggested rules, the pending drafts, and any lane gaps (mailbox not signed in, messages over the processing cap). Copy any script you relied on beside the note so the audit is rerunnable after scratch prunes it.

## Pitfalls

- Claiming to measure how much Deep edited a draft: `state.json` stores no draft text, so an outcome audit can report disposition (replied / pending / discarded) only. State that limit in the note rather than implying an edit analysis.
- Calling a discarded draft "rejected" because it is absent from Drafts: Graph moves an item rather than deleting it, so absence proves only that you did not find it in the folder you listed.
- Counting a sent message as "the bot's draft went out" because it shares a thread: threads also get answered by Deep directly in Outlook. Compare the sent body against the thread's facts before attributing it.
- Reading discard as failure: a discarded draft on a thread Deep answered elsewhere is a correct no-draft outcome, so cross-check Sent before blaming a rule.
- Matching triage rows on the full subject: the report truncates and prefixes shift, so an exact match silently drops rows and the pattern table comes out short.
