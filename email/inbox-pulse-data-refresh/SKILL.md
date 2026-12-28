---
name: inbox-pulse-data-refresh
description: "Use when refreshing Inbox Pulse. Preserve its renderer."
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [Email, Outlook, Triage, Verification]
    related_skills: [email-inbox-triage, ms365-email]
---

## When to Use

Use on a scheduled, data-only Inbox Pulse refresh. Do not use it for changes to the renderer or for staging mail.

## Checks

Follow the scheduled job spec for windows, classification and notifications. Keep these checks on data-only refreshes:

- For a spilled MCP list result, decode the leading JSON value with `json.JSONDecoder(strict=False).raw_decode(...)`. The metadata footer is outside that value. Check unique IDs and compare the parsed `value` length to `@odata.count` and the metadata count. A large spill can be valid JSON and still omit rows even when `result_has_more` is false. If counts disagree, recover only that window as smaller nonoverlapping half-open slices and verify their combined unique count against the original count.
- Cross-check a carried decision against the exact thread when a fresh message conflicts with it. Match by topic and read the sent body, not just the recipient or subject. Replace a superseded decision with the live one, not a second card.
- The afternoon run can overlap the midnight delta. Before appending a priority row, match on the exact received instant and HTML-decoded subject if the snapshot has no message ID. Keep the carryover unbadged; count it once in the delta, not twice on the dashboard. The priority totals must match the displayed arrays, while the notification reports the window's counts.
- Encode mailbox-derived text for HTML before inserting it into renderer data fields that are written with `innerHTML`. Do not add rendered HTML sourced from mail.
- Replace the two named JSON values in one patch. Compare the bytes outside those values before and after; this protects the independent Outbox and preserves layout and logic. Parse JSON metadata scripts as JSON and check only executable scripts with Node. A small DOM stub can exercise counts and card creation without opening live mailbox links.
- Count true due-today cards using the `today` tag alone in the brief. If the unchanged renderer also counts `chief`, report the known badge difference instead of changing layout or scripts in a data-only run. Filter expired carryovers in the snapshot if the renderer itself does not expire them.
