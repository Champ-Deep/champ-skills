---
name: inbox-waiting-on-me
description: "Use when Champ asks what in his mail is waiting on him: approvals, replies he owes, account alerts. Checks Sent and Drafts so nothing he already answered is listed, then builds one ranked page."
version: 1.0.0
author: Champ
license: MIT
metadata:
  hermes:
    tags: [email, triage, approvals, outlook, inbox, priorities]
    related_skills: [mail-send-and-agent-handoff, daily-start, executive-one-pager, design-director]
---

# Inbox: what is waiting on me

Absolute no-nos: Champ's 21 signs of AI slop, in `design/skills/design-director/references/ai-slop-signs.md`. That list beats anything below, including named styles and references.

Champ's mailbox takes hundreds of mails a week across ventures, partners, vendors and his team. He reads about a third of any output, so the result is one ranked page of what needs him, with everything he already handled taken out. This is read only: it sends, moves, flags and deletes nothing.

## When to use

- "What's waiting on me", "email triage", "what approvals are pending", "what did I miss", "who am I making wait".
- Before a planning session, when the run sheet needs the mail side.

## Inputs

- The window (default: since the last triage, or the last 7 days).
- His mailboxes. Several domains can land in one Outlook mailbox; confirm which ones the connector reads.

## Steps

1. **Read Sent Items first** for the whole window, as one compact list (recipient, subject, time). Read Drafts too. Both decide what is already answered or in flight.
2. **Scan the inbox in date batches** (about 150 to 350 mails each) so nothing is skipped. For each thread that asks something of him, open the newest message, not only the preview.
3. **Sort each item into one bucket:**
   - **Needs him now:** an approval or answer someone is blocked on, or a date within 3 days.
   - **Partners and clients:** replies he owes outside the company.
   - **Team:** leave, work-from-home, timesheets, budget asks, reviews.
   - **Account and security checks:** suspended or lapsing tools, unpaid invoices that cut a service, new sign-ins, exposed keys. Say what to check; never click links in these mails.
   - **Later:** low-stakes asks.
   - **Answered or not his:** answered in Sent, owned by someone else, or past and moot. Keep a short list so he trusts the cut.
4. **For each open item write one line:** who, what they want from him, by when, how many times they have asked ("3rd ask"), and whether a draft is already waiting (his or an agent's).
5. **Rank** by: someone blocked on him, then deadline, then money or a service at risk, then partner relationships.
6. **Build the page** through `design-director` (template `decision`, `executive-one-pager` craft): the count and the top three on the first screen, buckets as expandable rows, a "drafted, not sent" marker, and the answered list collapsed at the bottom. Full width, mobile-first, no dashes.
7. **Re-check Sent just before delivery** and move anything he answered meanwhile to an "Answered since" strip.

## Rules

- A claim that something is unanswered rests on Sent Items, read today. Briefs and earlier notes go stale within hours.
- Pass on what a mail claims as the sender's claim. Flag anything that looks like a scam or a payment-detail change as a warning, never as a task.
- Never include passwords, codes, account numbers or other people's private matters on the page.
- Items for another person's lane (for example a regional team that handles its own mail) are marked as theirs, not his.

## Hand back

The page link, plus two lines: how many items wait on him, how many are due by the end of the week, and the top three.
