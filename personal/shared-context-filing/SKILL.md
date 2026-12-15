---
name: shared-context-filing
description: "Use after any deliverable or source doc is made for Champ: file it in his Google Drive Shared context folder with a readable copy and a line in index.md, so every agent can find it."
version: 1.0.0
author: Champ
license: MIT
metadata:
  hermes:
    tags: [google-drive, shared-context, filing, index, celsus, handoff]
    related_skills: [vault-keeper, design-director, mail-send-and-agent-handoff]
---

# Shared context filing

Champ wants context to flow both ways between all his agents. Anything an agent reads or makes for him should end up in shared context, not stuck in one chat. Two shared layers exist: his Celsus Obsidian vault (on his Mac, synced to GitHub and Drive) and the **Shared context** folder in his own Google Drive. Agents without the vault file to Drive; agents on his Mac also save to the vault (`vault-keeper`).

## When to use

- A page, deck, one-pager, plan, recap, script or spreadsheet was delivered to Champ.
- A source document (a contract, a deck someone sent, meeting notes) was read and will matter again.
- A decision was made that other agents should follow.
- Not for: secrets, passwords, card or bank numbers, sign-in codes, or other people's private matters. Those never get filed.

## Layout in Drive

- `Shared context/` at the top of his own My Drive (his personal Google account, not the work tenant).
- `index.md` at the folder root: one line per file.
- Subfolders by area, created when first needed (for example a venture or team name, `Decisions`, `Finance`). Reuse an existing subfolder before making a new one.
- Google Drive only. Never OneDrive.

## Steps

1. **Find the folder.** Search Drive for the `Shared context` folder and read the current `index.md`. Pick the subfolder that fits.
2. **Upload a readable copy.**
   - HTML pages: upload as a Google Doc by sending the HTML as `text/html` with conversion on, so it opens as a readable document. Never put a raw `.html` file in Drive as the viewing copy (Drive shows it as code). The rendered page link (Artifact or Cloudflare URL) goes in the Doc's first line.
   - Decks: the deck link plus a Doc with the slide text and the script.
   - Data: a Google Sheet, or the CSV or XLSX with a one-line description.
   - Markdown notes: upload as a Google Doc.
3. **Name it** `<What it is>, <counterparty or team>, <d Mon yyyy>`. No dashes.
4. **Update the index without losing history.** Drive has no partial edit for a plain `.md` file, so:
   - rename the current file to `index (superseded <d Mon yyyy h:mm AM/PM>).md`;
   - upload a new `index.md` with every old line kept plus the new ones.
   - Each line: `- <file name> | <subfolder> | <one line on what it is and why it matters> | <Drive link> | <date>`.
5. **Read back** the new index and the uploaded file once (titles, links open, conversion worked).
6. **Tell the other agents** in the agents' Slack channel (`#hermes-tasks` today) what was filed and where, so it reaches the Celsus vault. Ask there for any Celsus context that bears on the next step.

## Tools and fallbacks

- Google Drive connector (search, create with conversion, rename, read). If conversion is not available, upload the HTML and also a plain-text Doc version, and say which one to open.
- If the Shared context folder cannot be found, do not create a second one; ask Champ where it moved.

## Hand back

One line: what was filed, the subfolder, and that `index.md` was updated (with the superseded copy kept).
