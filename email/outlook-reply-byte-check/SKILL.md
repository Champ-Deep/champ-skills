---
name: outlook-reply-byte-check
description: "Use when an Outlook reply needs verified attachment bytes."
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [Outlook, Drafts, Attachments, Verification]
    related_skills: [ms365-email]
---

# Verify Outlook reply draft attachments

## When to Use

Use this when a staged Outlook reply must carry approved files byte-for-byte.

## Procedure

Use the existing draft-only connector and confirm that its reply schema already accepts `Message.attachments`. For approved small files, pass the complete `#microsoft.graph.fileAttachment` objects with generated `contentBytes` in the same reply draft creation call. Use the configured MCP stdio path for large JSON arguments without changing its tool or scope allowlist. Never retry a create when a read-back fails: verify the existing draft ID or search Drafts first.

Use a metadata-only `list-mail-attachments` call to establish the exact inventory. On that known draft, use an unprojected attachment list to read the bytes or download each exact attachment via `/$value`. Do not put `contentBytes` in the collection `$select`: Graph rejects it because `contentBytes` is on the derived `fileAttachment` type. Decode, compare SHA-256 and count the decoded bytes. Graph's metadata size can include overhead; do not treat it as a byte-level match. Verify HTML and the exact To, Cc, Bcc, subject, draft state and conversation separately before handoff.
