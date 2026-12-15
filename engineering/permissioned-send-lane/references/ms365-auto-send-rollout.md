# Flipping a draft-only Outlook lane to conditional auto-send

Approval exists in principle for Mail.Send only. Deep declined calendar write on 29 Oct (t_c46001ec, option B: "Mail only, invites stay staged"), so never name Calendars.ReadWrite or a create-event tool as the unblock for an ideation or booking card: the sanctioned path is an invite staged as an Outlook draft with its own send card, or Deep books it himself. Re-asking for calendar write needs a fresh decision card that cites that ruling. What does not exist for Mail.Send is the plumbing. Three gates, in order, each owned by someone outside the agent. While any gate is open the lane stages drafts and says so in its report.

## Gate 1: admin consent (external IT lead time)

Graph grants `Mail.Send` per app registration, so consent already granted to some other application's connector does not cover this one: each app registration needs its own admin consent. Request it as a staged Outlook draft to the internal helpdesk carrying the account, tenant id, the app's client id, and the exact delegated scope to add alongside the existing read scopes. Draft only; Deep sends it. Do not promise a date; consent sits in an IT queue.

## Gate 2: config patch (agent-runnable once Gate 1 lands)

`~/.hermes/scripts/ms365_enable_mail_send.py` patches a profile's `config.yaml`: it inserts `send-draft-message` into the tool allowlist regex and `Mail.Send` into the `--allowed-scopes` list. Before running it:

1. Pass the config of the profile that will actually send (the inbox profile's own `config.yaml`). The script defaults to the main `~/.hermes/config.yaml`, and patching that leaves the sending lane untouched.
2. Verify both exact-match assertions against the TARGET file by counting read-only: the old scope line (`User.Read Mail.Read Mail.ReadWrite Calendars.Read`) occurs exactly once, and the `|create-draft-email|` regex anchor occurs exactly once. Any earlier edit to that config (a lane widening its allowlist, a scope rename) breaks an exact match. The script asserts before it writes, so a mismatch fails safely, but only after you may already have told Deep the path is clear.
3. The script only edits text. The new scope is acquired at the next device login, which Deep runs on chat; until that login the server's token lacks the scope and sends fail at auth.

## Gate 3: the lane's instruction file

A draft-only profile's rule text still forbids sending, and its sanctioned exception must be written in. That file is a protected agent-instruction file: the write raises an approval prompt, and a timeout means nobody answered, not that the change may proceed. Never route the same edit through the terminal or a script to dodge the gate. Stage the exact old and new rule text for approval in chat or on a decision card naming the file and the rule; until it lands, the lane keeps staging drafts even though the send tool now exists.

## What may auto-send once all three gates land

Tag a card `SEND_MODE: auto-send-when-enabled` only when every condition holds:

- every recipient was on the originating meeting invite or is on an internal company domain, and To is resolved (no empty To, no guessed address);
- every promised attachment is verified on disk with its absolute path on the card, zero missing assets, zero `[CONFIRM:]` placeholders in the body;
- no pricing, discount, payment, custom legal redline, or other hard-hold term appears in the content.

After sending, prove it by read-back (`isDraft: false`, or the subject in Sent Items) before writing the dispatch-log row: the send call's own success is not proof. Untagged cards stay draft-only permanently.