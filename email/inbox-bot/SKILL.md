---
name: inbox-bot
description: "Use when changing or testing Deep's inbox_bot.py."
version: 0.1.0
author: Hermes Agent
license: MIT
platforms: [macos]
metadata:
  hermes:
    tags: [Email, Inbox, Outlook, Bot, Python, Tests]
    related_skills: [email-inbox-triage, ms365-email, deep-email-voice, model-routing]
---

# Inbox bot (Deep's automated reply drafter)

The inbox agent is one fixed Python workflow at `~/.hermes/profiles/inbox/inbox-bot/inbox_bot.py` (plus `test_inbox_bot.py` beside it). It drafts and never sends. This skill covers changing and testing that code.

## When to Use

- A rendering or formatting complaint about a bot-drafted reply ("format them like this, not like that").
- Adding or changing a draft action, guard, or formatting rule in `inbox_bot.py`.
- Running or extending the inbox bot's test suite, or debugging a draft the bot produced.
- Reconciling what the bot drafted against what Deep actually sent or threw away (outcome counts, discarded-draft patterns, sent bodies carrying `[CONFIRM]` tags): `references/draft-outcome-audit.md`.

Don't use for: routing which lane runs the bot or firing it ad hoc (`model-routing`), triage and reply policy (`email-inbox-triage`), what the reply says (`deep-email-voice`), provider commands for hand-made drafts (`ms365-email`). Which lane it runs in and how to fire it ad hoc: `model-routing`. What a reply should say: `deep-email-voice`. Provider commands for hand-made drafts: `ms365-email`.

## Always-on rules

- Draft-only by construction: `TOOLS_ALLOWED` never grows a send tool, whatever the task asks for. Verifying a send path belongs to a human-approved flow outside this script.
- Formatting is judged by how the draft renders in Outlook, not by a tool call returning success: paragraphs separated, divider present, quoted history styled.
- `build_clean_reply_html` inside `inbox_bot.py` is the one canonical reply formatter. Copies in scratch probe scripts are throwaway and never become the place a fix lands.
- The test suite gates every change, but it runs against fakes: green proves behavior, not delivery. A formatting change additionally needs a read-back of a real draft.
- A class of mail that must not be drafted gets a `no_draft_rules` entry, even when `playbook.md` already says so: prose reaches the classifier as advice, a rule is deterministic, and an owner named in the playbook (APAC mail belonging to Rupak) does not mute a single sender.
- A draft with any `confirm_items` or ungrounded fact is never staged: the run turns it into a BRIEF ("unconfirmed facts, resolve before drafting") so an agent resolves the facts first. Deep only receives drafts he can send as-is; he rejected drafts that asked him to confirm the legal entity, an IT contact or a meeting slot. Do not reintroduce the old `[BOT: verify before sending]` banner path.
- No-reply senders (`NOREPLY_RE` on the address) are labelled, never drafted. matchmaker.fm mail is a `brief` rule routed to Kethan (kethank@championsmail.com), and AWS (ijallen@amazon.com) is a hold rule until Deep says otherwise.
- `[CONFIRM: ...]` markers in older drafts are body text and can ship: whenever drafts are being reviewed or audited, grep SENT bodies for `[CONFIRM` as well as the Drafts folder, and never report the lane healthy without that pass.

## The reply draft pipeline

`create_reply_draft` (and the reply-all path) produces the approved look in five steps:

1. Create with `create-reply-draft` / `create-reply-all-draft`, passing the reply text as `Comment`. The comment arrives as one run-on block: Graph stores it as a string and the quoted history lands underneath unstyled.
2. Read the draft back (`get-mail-message`, `select=id,isDraft,body`) and take the body for what it is: Graph returns `body` as either a `{contentType, content}` object or a raw string, so branch on `isinstance` before calling `.get()`.
3. Format with `build_clean_reply_html(reply_text, raw_body, raw_type)`. Feed it plain paragraphs separated by a blank line (it splits on `\n\n`). It emits reply paragraphs as 11pt Aptos `<p>` blocks, a thin divider, then the quoted history carried over from the read-back body as a bold From/Sent/To/Cc header block over grey 10pt paragraphs.
4. Patch the body: `update-mail-message` with the message body `{'contentType': 'html', 'content': formatted}`.
5. Read back again and assert three things: `isDraft` is still true, the reply text is present in the body, and the first quoted paragraph under the header block starts with the first line of the original message's `uniqueBody` (usually `Hi Deep,`). The update call's own success proves none of these. The third catches a formatter that slices the quote at the wrong offset: one version leaked the subject's last two characters (`t!`) as a stray paragraph above the counterparty's greeting, once per pass, so a re-patched draft carried two.

Never rebuild the body from the reply text alone: the quoted history read in step 2 must be re-embedded by the formatter, or the draft ships with no thread.

## The formatting standard

Deep approves drafts by eye against his own Outlook-composed replies. Clean means one `<p>` per paragraph at 11pt Aptos with 1.4 line height, a thin divider above the quoted history, and the quoted history rendered as a bold From/Sent/To/Cc header block over grey 10pt paragraphs. Shabby means the raw quote dumped as one block, run-on paragraphs with no line breaks, or unstyled `<div>` text prepended over the original body. When a formatting change lands, look at the rendered draft (or its screenshot) before reporting done.

## The no-draft policy (`playbook.json` → `no_draft_rules`)

The one place to stop the bot drafting for a sender or a class of mail. Each entry is `{why, action, <match keys>}`: `action` is `label` (label only, stay silent) or `brief` (surface to Deep, still no draft). Match keys are ANDed: `sender_contains` (substring of the from address or the display name), `intent` (the classifier intent), `subject_contains`, `scheduling_only` (classifier intent is scheduling, or the subject or the new body text reads as a calendar or slot mail). First match wins. A rule with no match key is ignored by design, and `selftest` fails a rule that would match every message or carry an action other than label or brief.

Two guards in `decide`: a `label` rule never fires for a P0 or a VIP (that mail keeps its normal handling), and the check sits before the confidence check so muted mail cannot reach Deep as a brief.

Temporary holds (a thread Deep answers himself once the work behind it lands) live in the same list; clear one by deleting its entry. Two kinds of entry exist today: silent mutes (spam, team-owned scheduling, a booked calendar invite) and holds that brief Deep (a parked thread).

## Proving a policy change on real mail

A dry run only re-decides mail the state file has not already recorded, so it cannot show a rule firing on yesterday's thread. Prove it directly instead: import `inbox_bot` in a scratch script with `STATE`, `LEDGER`, `LOCK`, `REPORT_DIR` and `CONTACTS` repointed into the scratch dir, fetch the real message by `list-mail-messages(search='"from:<sender>"')`, run `classify_prompt` + `complete_json` + `decide` on it, and print the action. That is read-only and shows the before (the triage report's action) and after (the printed action) side by side.

## Running the tests

```bash
cd ~/.hermes/profiles/inbox/inbox-bot
env -u PYTHONPATH -u PYTHONHOME ~/.hermes/hermes-agent/venv/bin/python -m unittest -v test_inbox_bot
```

Strip `PYTHONPATH`/`PYTHONHOME` exactly as an ad hoc run of the script does (`model-routing`): the gateway exports them and they pull the wrong modules into the interpreter.

## Pitfalls

- Chaining `.get()` on a Graph field whose shape varies: `((got.get("body") or {}).get("content"))` type-errors the moment `body` comes back as a string. Narrow with `isinstance` and give every branch a default.
- Reporting a body patch from the update call's success. The draft renders what Graph stored, so assert the text on a fresh read-back.
- Letting a scratch probe script grow its own copy of `build_clean_reply_html`: the next fix lands in the copy and production keeps the old look.
- Fixing only the reply text and dropping the quoted history: the create response still looks right and the mail ships as a threadless new approach to someone already answered.
- Cutting the quoted body at `len(header_text)` when the header match does not start at index 0: the `________________________________` split leaves a leading `\r\n`, so the body starts two characters early. Slice at the match's `end(1)` instead.
- Deleting an existing `no_draft_rules` entry, or a test assertion, because a new narrower rule now covers part of it. The rest of that entry's mail silently changes handling: removing the SPAN and BlueOshan `scheduling_only` label rules for an invite and reschedule skip sent a BlueOshan "does 4pm work for the call?" from LABEL to DRAFT and a SPAN slot question from LABEL to BRIEF, while the suite stayed green because the asserting lines were deleted with it. Add the new rule beside the old ones (a skip that runs first wins on its own subset), keep every prior assertion, and run the old fixtures against the new code before handoff. `playbook.json` is untracked in git, so a deleted entry has no history to restore from.
- Treating a green unittest run as proof the rendered draft is fixed: the fakes accept any body, so the real proof is the Outlook rendering plus the content assertion in step 5.
- Reading `MailError: list-mail-folder-messages: {"error":"fetch failed"}` (and the cron's `get-current-user: fetch failed`, 5 failures in a row) as "not signed in". Network and login are fine (graph.microsoft.com answers 401, the gateway ms365 calendar tool returns 200); the node MCP server is timing out on IPv6. Fix the environment, not the auth: `env -u PYTHONPATH -u PYTHONHOME NODE_OPTIONS="--network-family-autoselection-attempt-timeout=2000" ~/.hermes/hermes-agent/venv/bin/python <script>`. The cron wrapper `~/.hermes/scripts/inbox_bot_cron.sh` strips only PYTHONPATH/PYTHONHOME, so add NODE_OPTIONS there too if the bot keeps failing after a network change.
- Judging a draft's HTML from a default read. The softeria server returns `body` as plain text (`contentType: text`, tables flattened to tab-separated lines) unless the process starts with `MS365_MCP_BODY_FORMAT=html`. A scratch check that counts `<table>` or `<li>` on the default read reports zero for a correctly formatted draft, so set that variable on any read that asserts markup.
- Pulling attachments or other reads outside `TOOLS_ALLOWED` from a scratch subclass of `McpMail`: start the server with `TOOLS_ALLOWED + [extra read tools such as list-mail-attachments]` and the bot's `SCOPES`, and gate your own `call` to read-only names. A narrower `--enabled-tools` set changes the scopes the server requests, and every call fails with "Failed to acquire token ... re-login" even though the bot's own preflight works. `list-mail-attachments` returns `contentBytes` inline for file attachments, so no separate get tool is needed.
- Reaching for the ms365 MCP tools in a profile that only has the 13 calendar ones: `list-mail-folder-messages` lives in the softeria server the bot spawns itself, so a scratch script that imports `McpMail`, calls `open()` and then `call("list-mail-folder-messages", None, ...)` is the read path. `accounts()` is not usable (the server exposes no `list-accounts` tool), so pass `account=None`.
