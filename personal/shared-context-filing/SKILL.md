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

1. **Find the folder and the current record.** Search Drive for `Shared context` and read its current `index.md`. For learning from a link, locate the Drive `Link-drop routine for all agents` and follow its filing route. Check the index for the canonical source URL or stable source ID before extracting or filing again. Reuse the existing learning entry when found; update it if there is new evidence or a new application.
2. **Upload a readable copy.**
   - HTML pages: upload as a Google Doc by sending the HTML as `text/html` with conversion on, so it opens as a readable document. Never put a raw `.html` file in Drive as the viewing copy (Drive shows it as code). The rendered page link (Artifact or Cloudflare URL) goes in the Doc's first line.
   - Decks: the deck link plus a Doc with the slide text and the script.
   - Data: a Google Sheet, or the CSV or XLSX with a one-line description.
   - Markdown notes: upload as a Google Doc.
   - Link-drop learning: for a YouTube link, ingest with `~/.local/bin/yt2agent fetch <url> --out <scratch>/corpus` (youtube-to-agent skill, installed 22 Dec 2026; transcript with timestamps, cite as `[S1 0:12]`) instead of ad hoc yt-dlp plus Whisper. File one readable analysis with the source URL, the usable takeaway, evidence limits, links to the actual changes, and a handoff row per affected agent (change, owner, status). Point each agent to that entry instead of asking them to analyze the source again. If the Drive routine calls for a Celsus intake digest, file a short pointer to the same entry, not a second analysis.
   - Notion mirror (Champ's standing rule since 22 Dec 2026: every link he sends is saved to Drive AND Notion, unasked). Create a Notion page with the same title and body via `POST /v1/pages` with `markdown`, under the parent page Champ shares for this, and put the Notion URL in the Drive entry and its index line. Run `POST /v1/search` first: on 22 Dec 2026 the local `NOTION_API_KEY` bot ("Hermes agent MacBook Pro M1", workspace B&B X LakeB2B) had zero pages shared and no Notion MCP was connected. With no shared parent, report Notion as pending and ask once for the page; the Drive entries are the source for a later backfill.
3. **Name it** `<What it is>, <counterparty or team>, <d Mon yyyy>`. No dashes.
4. **Update the existing index by Drive ID.** Drive can display several files named `index.md` under the same parent. Identify the canonical one by its existing index links, current contents and metadata, not by filename or mount path. If uncertain, leave the handoff at its verified link and flag the index update as pending. Preserve every prior line and the canonical file ID. Compare a fresh read with the staged base and check the revision or modified time before replacing content; if the index changed, re-read and merge instead of overwriting. Never rename and recreate the working index.
   - Follow the current index's format and insert into the intended section, not after the last table row. For a plain list, use `- <file name> | <subfolder> | <one line on what it is and why it matters> | <Drive link> | <date>`.
5. **Read back** the canonical index ID and each uploaded file ID, including any intake digest. Verify the parent, permissions, content and links; the newly added index line must occur exactly once. A verified index does not prove the linked document or digest is readable, and a verified digest does not prove Celsus ingested it. Report each separately.
6. **Hand off without duplicating work.** Name the owning agent and the exact action in the indexed entry. Route any outbound draft to the inbox lane with instructions to check for a sent message or existing draft before creating another. A Slack notice is separate from filing: resolve the intended agents' channel before any approved post, never substitute a DM, and leave the notice staged if approval or the channel is missing.

## Tools and fallbacks

- Use the Drive connector for discovery, conversion and readback. If HTML conversion is unavailable, keep the original as source and file a readable text copy, then tell readers which one to open.
- For the index, use only an operation that updates content on the existing file ID (`gog drive upload <file> --replace <fileId>` does this; verified 22 Dec 2026). If the available tool only uploads new files or renames existing ones, leave the verified entry link and mark indexing pending; a replacement with the same name leaves links pinned to the old ID.
- If the Shared context folder cannot be found, do not create a second one; ask Champ where it moved.

## Hand back

Report the canonical entry link and verified index update. State separately whether an agent was notified or acknowledged the handoff; a discoverable Drive entry is not evidence either happened.
