---
name: campus-alumni-mapping
description: "Use when Deep asks where group staff studied."
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [alumni, campus, outreach, research, partnerships]
    related_skills: [xlsx, grounded-citations, target-list-segmentation]
---

# Campus Alumni Mapping

Find the institutions where a group's people actually studied, tier every match by evidence strength, verify each placement contact on its live page, and deliver an evidence-linked workbook. Outreach is staged, never sent.

## When to use

- "Which universities do we have alumni from in <city>" for internships, partnerships, hiring or guest lectures.
- The unit of the answer is an institution, the asset is the alumni evidence. For prospect/company contact lists see `treg-contact-pipeline`; for bucketing a raw company list see `target-list-segmentation`.

## Procedure

1. **Scope in one line.** Read `_config/org-map.md` for the full brand list (12 companies plus vehicles: SPAN, LakeB2B, Champion Infratech, InfoMetrics, Champbeam, Cirrologix, Champions Club, Yacht Club, Champ.fit, Ampliz, recruitChamp, Champions Ranch). State the city and goal as an assumption in the summary; do not block on it.
2. **Brand inventory by fan-out.** Dispatch `delegate_task` subagents per brand cluster, each asked for brands, operating vehicles, and where staff or education records live. Merge and dedupe before research starts; a brand list built inline misses half the group.
3. **Vault-first alumni pass.** Search `Atlas/People/*.md`, `Inbox/Email Triage/` for the relevant period, and the People OS contact log. Record person, institution, degree, year, brand, and the exact file+line as evidence. Internal hits are the only rows that reach the top tier.
4. **Public-profile pass.** `web_search` per institution x brand and per staff name plus education, then `web_extract` the profile URL. A search snippet supports only what it literally says, so snippet-only rows never reach the internal tier.
5. **Tier every row before writing prose:**
   | Tier | Meaning | Action |
   |---|---|---|
   | Internal | Vault file shows person + institution | Ready to reference (internally only) |
   | Verify | Public profile shows degree or past role | Confirm with HR before mentioning a name |
   | Hold | Conflicting or overlapping entries | Resolve first, no outreach |
   | Historical | Past employment or closed institution | Context only, excluded from outreach |
   Count **institutions, not people**: several alumni at one college is one row; dedupe people within a row.
6. **Verify placement routes on the live page.** Open the institution's official placement page in the browser and read the rendered text: university pages hide mailto behind JS or an anti-scrape "email protected" placeholder, so a static fetch returns nothing usable. Record only an address you saw rendered, note the role (placement head, corporate relations, general office), and keep general-office and principal addresses labelled as such.
7. **Keep near-name institutions apart.** A deemed university and its affiliated college, a VV Puram college and its university, SJU and SJIM, two schools sharing an acronym: separate rows until confirmed, and never route a mail to a different campus's inbox.
8. **Deliver as an XLSX** (use the `xlsx` skill, build via a scratch script run with `terminal`): sheets for `Campus contacts` (institution, tier, brand connection, published route, source link, suggested next step), `Alumni evidence` (person, brand, qualification, status, source), `How to use`, and `Not counted` (excluded institutions and why). Hyperlink every source cell to the ledger URL. Register sources with `grounded-citations` and run its `verify` after `render --cited-in` so the workbook's prose claims are cited.
9. **Report and stage.** Summary leads with counts by tier plus the top two or three targets and their contacts. Attach with `MEDIA:/abs/path`. Outreach drafts go to a kanban `needs_input` card or the inbox lane as a brief; nothing is sent, and the summary says so explicitly.

## Pitfalls

- **A scraped "email protected" is not an address.** The anti-scrape placeholder looks like data; confirm the mailto on the rendered page or leave the route marked unverified rather than guessing a firstname.lastname pattern.
- **Snippet evidence outruns itself.** A profile excerpt that names a degree and an employer at different times does not prove either is current; split current from past before tiering, and route current-employment claims to HR.
- **Merging near-name institutions silently misroutes.** Affiliated colleges, joint programmes and shared acronyms collapse into one row only if you dedupe by name string; dedupe on the institution's own domain and campus instead.
- **Naming a current employee in an external artifact is an HR call.** Mark internal workbooks internal-only and keep the name out of anything a campus sees until HR confirms.
- **A medical or clinical campus is not an internship target by default.** Propose only a non-clinical project (research, ops, marketing) and say so in the row.
- **Coverage gaps get stated, not smoothed.** If some brands yield no alumni match, name them in the summary: an alphabetised list with no gaps reads as a complete census when it is a researched shortlist.
- Vault rules apply throughout: no em dashes, deliverables via `MEDIA:`, decision-first summaries, staged sends only.
