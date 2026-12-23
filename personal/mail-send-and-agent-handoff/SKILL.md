---
name: mail-send-and-agent-handoff
description: "Use when Champ asks for mails to go out: check what is already sent or drafted, format and send, then tell his other agents so they delete their matching drafts."
version: 1.0.0
author: Champ
license: MIT
metadata:
  hermes:
    tags: [email, outlook, send, drafts, handoff, agents]
    related_skills: [ms365-email, deep-email-voice, meeting-followup, no-ai-slop]
---

# Mail send and agent handoff

Champ runs several agents (Claude, Hermes and others) on one Outlook mailbox. More than one of them may draft the same follow-up, and he often sends drafts himself. His rule (Dec 2026): when he asks for mails to go out, they are **sent, not left as drafts**, formatted cleanly, and **never make a decision on his behalf**. After each send, the sending agent tells the other agents so the matching draft is deleted and nobody sends a second copy.

## When to use

- Champ says "send the mails", "send this out", "send out the mails on this", or a standing rule of his covers the mail.
- A meeting follow-up, recap or information mail is ready and he asked for it to go.
- Not for: a mail that commits him (pricing, terms, offers, approvals, money, legal, hiring or HR decisions, anything he has not decided). That stays a draft for his review, with one line saying what he must decide.

## Inputs

- The ask, in his words, and what the mail must carry.
- The recipients he named, or the sender of the mail being answered. Use only addresses he typed, the connected mail or directory shows for that person, or the thread's own From, To and Cc lines.
- The source material (meeting notes, the thread, the page or file to link).

## Steps

1. **Look before writing.** Search Sent Items and Drafts for the same subject, the recipients' addresses and the topic, newest first, and open the newest matches.
   - Already sent (by him or another agent): send nothing. Report the sent subject, time and recipients.
   - A draft already exists (his or another agent's): reuse or replace it; never leave two drafts for one mail.
   - Read the newest inbound mail on the thread. If something changed (a new date, a request to wait, a new person, bad news), hold the send and tell Champ what changed.
2. **Write it in his voice.** Load `deep-email-voice` where available. Short and plain: "Hi" and the first name on its own line, the point in the first sentence, two to five sentences, his first name to sign off. No apologies or excuses in client mail, no jargon, no report formatting in the body; depth goes in an attachment or a linked page. Zero em or en dashes. Run `no-ai-slop`.
3. **Check the format.** Plain text or clean HTML paragraphs, no stray Markdown, no `[CONFIRM]` tags, no placeholder text, real links that open, every attachment named in the body actually attached (read back the attachment list).
4. **Check it decides nothing.** Remove any line that agrees to a price, a date, terms or an approval he has not given. If the mail cannot go without such a line, keep it as a draft and ask him.
5. **Send** to exactly the recipients allowed in Inputs, To, Cc and Bcc as reviewed. Reply on the thread (reply or reply-all) rather than starting a fresh mail when there is a thread.
6. **Read back.** Confirm it is in Sent Items with the right recipients, subject and attachments.
7. **Tell the other agents.** Post one message in the agents' coordination channel in Slack (`#hermes-tasks` today) naming each mail sent: subject, recipients, sent time, and "delete your matching draft". Ask in the same post for any context they hold that changes the next step. If the post is blocked, say so to Champ.
8. **Tell Champ** in one line per mail: who it went to and what it said, and that the other agents were told.

## Tools and fallbacks

- Outlook through the Microsoft 365 connector (search, reply, send, read back). If the connector can draft but not send in this tenant, stage the draft, give Champ the exact text and recipients, and say the admin has to allow sending.
- Slack connector for the agent post. Without Slack, put the list of sent mails in the report so Champ or the coordinator can pass it on.
- An agent with no verified send path (for example Hermes before it gets send rights) drafts only and says so.

## Hand back

- Sent: subject, recipients, time, one line of content, per mail.
- Held as draft: subject and the one decision Champ needs to make.
- Agent post: done or blocked.
