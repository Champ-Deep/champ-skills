---
name: "champions-nda"
description: "Draft, review, or assess any NDA or confidentiality agreement for Champions Group entities: Mutual NDAs, Data/Database NDAs, Real Estate NDAs (InfraTech/SPV/lagoon projects: investors, contractors, JV/land partners), and the Luxury Club NDA system (Champions Club/Aventura/Ranch/Beach Cities: tour NDAs, investor NDAs, staff NDAs). MANDATORY TRIGGER for: \"draft an NDA\", \"review this NDA\", \"assess this NDA\", \"NDA for [client]\", \"confidentiality agreement\", \"mutual NDA\", \"data NDA\", \"real estate NDA\", \"site visit NDA\", \"tour NDA\", \"club NDA\", \"is this NDA safe to sign\", or any uploaded NDA document. Routes everything through the master-template system instead of ad-hoc drafting."
---

# Champions NDA System v2: Drafter & Reviewer

Draft and review NDAs for Champions Group using the master-template system. Core rule: **never draft an NDA from scratch. Anything not on a master goes back to the master.** Covers four families: Mutual, Database/Data, Real Estate, and Luxury Club.

**This is commercial drafting support, not legal advice. Every output carries a counsel-review disclaimer and every draft is a DRAFT until counsel signs off.**

## Canonical assets (Celsus vault)

| File | Location |
|---|---|
| Mutual NDA Master Template v1 | `Atlas/Context Docs/Legal/Champions_Group_Mutual_NDA_MASTER_TEMPLATE_v1.docx` |
| Database NDA Master Template v1 | `Atlas/Context Docs/Legal/Champions_Group_Database_NDA_MASTER_TEMPLATE_v1.docx` |
| NDA Playbook (rationale + July corpus review) | `Atlas/Context Docs/Legal/NDA Playbook and Assessment 2026-07-29.md` |
| Full corpus assessment + M6/M7 spec | `Atlas/Context Docs/Legal/NDA Corpus Assessment 2026-08-06.md` |
| Data Security control set (staff NDA base) | `Atlas/Context Docs/Legal/Data_Security_NDA_Marketing_Pilot.docx` |
| Best-drafted clause sources | EGS Health + Gorisco NDAs in the same Legal folder |
| Prior/executed NDAs | `Atlas/Clients/{client}/` folders and `Other/Archive/Legal Docs/` |

Always read the playbook, the corpus assessment, and the relevant master before producing anything. If the vault is not mounted, ask for it first.

## KNOWN BUGS in the v1 masters: fix in any document you generate

1. Mutual master Clause 12.3 survival list cites "14 (Remedies)" but 14 is Publicity and 16 is Remedies. Correct survival list: Clauses 5, 6, 9, 10, 11, 13, 14, 16.
2. Database master has NO exclusions clause and no Affiliate definition. Import both from the Mutual master (4-part exclusions + no-residuals).
3. Both masters' Affiliate lists omit the real estate and club brands. Add: InfraTech, Aventura, Champions Ranch, Beach Cities, Champions Club, and "any special purpose vehicle promoted or controlled by" the contracting entity.
4. Never leave internal-only text inside a sendable .docx: pre-execution checklists, how-to blocks, "Note N" guidance, master-version footers, and Annexure "Use when/Use where ... Examples: <client names>" lines. The Examples lines name other clients, so a third party receiving them learns who we work with, which breaches those clients' own confidence. Strip every one; that guidance lives in the playbook and vault notes only. Module names and their on/off state stay.
5. Give every Schedule 1 row a stated default so an unfilled row never leaves forum or modules undetermined.

## Workflow

### Step 0: Intake (one AskUserQuestion round max; skip what context answers)
Determine: counterparty legal entity + jurisdiction, purpose (pull the client note in `Atlas/Clients/` first), whether records/data move and in which direction, which Champions companies and properties are involved, whether physical site access happens, dates/terms already agreed.
When only a recording of the NDA exists (no file), run the full Step 5 list against the heard text, clause by clause. Before writing that no other meeting places an NDA, grep that week's `Calendar/Meetings/` and `Atlas/Clients/*/` notes for `NDA`, then list each hit as an unconfirmed candidate with its path. Naming a candidate is not naming the counterparty. One assessment said "nothing places any NDA" in that day's meetings, while a meeting two hours earlier recorded "Rahul will send his signed NDA".
Identify the counterparty by searching first (`Atlas/Clients/`, Outlook, Wispr, Notion), not by asking: if no source names the entity, draft anyway on `[CONFIRM: ...]` placeholders and hand the user a numbered confirm list. An unknown counterparty stalls nothing, and is never guessed.

### Step 1: Pick the document(s)

| Situation | Document |
|---|---|
| Post-discovery services exploration, no data moving | Mutual NDA |
| Sample file to prove coverage | Mutual NDA (Clause 6 covers samples) |
| Client buying records; delivery imminent | Mutual NDA **and** Database NDA |
| Pure data transaction | Database NDA alone |
| Client sending US their data (suppression file, CRM export, fleet/tanker data, lookalike seed) | Database NDA with Schedule 5 |
| Investor, fundraise, prospectus, capital intro | Mutual NDA + M2 |
| Agency, reseller, channel partner | Mutual NDA + M3 (+ Database NDA if records move) |
| Healthcare counterparty | Mutual NDA + M1, BAA before any PHI |
| RE investor / family office reviewing SPVs or fund models | Mutual NDA + M2 + M6-INV |
| Architect, contractor, lagoon tech consultant | Mutual NDA + M6-CON |
| JV or land partner (title docs, deal terms) | Mutual NDA + M6-JV |
| Any counterparty physically visiting a site or property | Add the Site Visit & Premises Rider |
| Club partner/investor reviewing membership economics | Mutual NDA + M7 |
| Prospective member/buyer touring a club property | **Tour NDA short form** (1 page) |
| Club staff, vendors, photographers, caterers | Staff & Experience NDA |
| M&A / acquisition target diligence | Mutual NDA + M2, NC mandatory, trade-secret carve-out mandatory |

### Step 2: Module system (Annexure A, toggled in Schedule 1; unused modules stay visible but off)

| Module | Switch on for | Key content |
|---|---|---|
| M1 | Healthcare, HIPAA | PHI handling, 24h incident notice, BAA gate |
| M2 | Securities, investment, fundraising, GIFT City structures | MNPI handling, mutual securities warranties |
| M3 | Agency/reseller/sub-processing | End-client consent, flow-down undertakings |
| M4 | Cross-border (party, group, or data subjects outside India) | Transfer basis, DPDPA + GDPR/CCPA mapping |
| M5 | Counterparty operates AI/automation products | Outputs and embeddings deemed CI; enterprise no-training carve-out only with evidence |
| **M6-INV** | RE investors/family offices | SPV structure charts, fund models, waterfall/IRR as defined CI; **standstill**: no direct approach to landowners, co-investors, lenders, or authorities; exclusivity toggle in Schedule 1; Disclosed Methodology extended to fund structures |
| **M6-CON** | Contractors/consultants | "Project Materials" defined class (drawings, lagoon specs, BOQs, soil/site surveys); numbered-copy control; no derivative designs; no bid-shopping of BOQs; sub-consultant flow-down |
| **M6-JV** | JV/land partners | Title documents inspection-only (data room or registrar copies, no originals leave custody); no caveat/encumbrance filings from disclosed title info; no approaches to landowners or revenue authorities |
| **M7** | Club partners/investors | Membership economics, member counts, churn, pricing tiers, expansion pipeline as defined CI; **member PII expressly barred** (override master 9.2, which limits data to business contacts and is wrong for member lists); non-disparagement; celebrity/UHNI heightened-care standard; standstill on approaching members, staff, venue landlords |

**Applies with any M6/M7:** RERA carve-out for mandatory disclosures + pre-launch pricing/inventory restriction; broker non-circumvention (Introduced Party extended to brokers, channel partners, landowners, RERA agents).

### Site Visit & Premises Rider (attach whenever anyone sets foot on a property)
Escorted access only; no photography, videography, or audio recording; **explicit drone/aerial-imaging ban** (DGCA point); no geo-tagged or contemporaneous social posts; visitor log incorporated by reference; identities of other visitors, members, and guests confidential.

### Tour NDA short form (luxury club, 1 page, tablet-signable)
For prospective members/buyers. Frictionless by design, plain language, luxury tone. Contents, all of it and nothing more: no photography/recording/social media on premises; member and guest identity privacy (UHNI/celebrity protection: you do not disclose whom you saw); quoted membership pricing confidential; staff and experience details confidential; non-disparagement-lite (no public commentary on private areas or persons); DPDP notice for the visitor's own captured data; 3-year survival; India law, Bengaluru venue. Never send the 19-clause master to a tour guest.

### Staff & Experience NDA
Base: `Data_Security_NDA_Marketing_Pilot.docx` control set. Add: guest/member privacy, no photography of guests, non-disparagement, define "affiliated brands" explicitly, IP assignment for work product, individual acknowledgment signature table.

Office teams (support, sales, data, IT, HR) take the same base as a general staff NDA, one copy per team, without the club additions. When stripping the VPN framing, keep the Section 3 controls (SSO and MFA, Approved Device, logging) under a neutral heading: deleting the section deletes those obligations. Turn the pilot's entire-agreement sentence into an additive clause, because widening its off-VPN supersession to all confidentiality terms can displace stronger terms in employment contracts. The employing entity differs by team, so the party clause carries a `[CONFIRM]` placeholder. Worked example: `Atlas/Context Docs/Legal/Staff NDA Rollout 2026-12-01.md`.

A per-team staff NDA must be team and role specific in its body, not the same form with the team name swapped or a schedule bolted on (Deep's ruling). Tailor Section 1 purpose, the Confidential Information definition plus two team defined terms, access conditions, confidentiality obligations, acceptable use, reportable incidents (team head notified with the IT Head), and return items; then add a Role-Specific Obligations section with a checkbox per role and add it to the survival list. Role names are a proposal until each team head confirms them. Build by cloning existing paragraphs with python-docx so styles and numbering carry over; render in Microsoft Word (AppleScript `save as ... format PDF`) because Quick Look ignores keep-with-next.

### Step 3: Entity check (non-negotiable)
- Champions party = **registered legal entity + CIN**, then defined as "Champions" (the ZebPay pattern done right: expand the full name once).
- Default: **Champion Superior Capital Solutions Private Limited**, CIN U67120KA2010PTC056333. That is the registered name; "Champions Superior Capital" is the trading form and never goes in a party clause. Confirm with Srivatsav/Finance which entity holds the relevant licence, property, or SPV before execution. Real estate NDAs may need the SPV itself or InfraTech's registered entity; ask, do not assume.
- **NEVER** sign as "Champions Group", "Champions Accelerator", or any trading name. Trading names cannot hold rights, enforce non-circumvention, or be sued.
- Affiliate definition pulls in the operating companies actually involved (Lake B2B, Champions Infometrics, SPAN, InfraTech, Aventura, Ranch, Beach Cities, Champions Club, SPVs).
- Signatory: Director of the contracting company, never "CEO, Champions Accelerator".
- Entities with details already on record (verify with Finance, never "none on record"): CHAMPION INFOMETRICS PRIVATE LIMITED, CIN U72901KA2016FTC093020, HSR Layout office, directors listed, CIPL paper carries CIPL branding (`Other/Archive/Claude Cowork-2026-11-06/memory/space-99222188/feedback_champions_infometrics_name.md`); Lake B2B Inc. (Delaware) for LakeB2B paper (same file, AGR NDA); Champion Superior Capital Solutions Private Limited, CIN U67120KA2010PTC056333 (`Atlas/Context Docs/Legal/NDA Assessment - Eton Solutions 2026-08-12.md`). When the entity is unchosen, list these candidates with their paths for Finance to pick. Before any "no entity or CIN in the vault" line, grep the vault for `Private Limited` and the CIN pattern `[UL][0-9]{5}[A-Z]{2}[0-9]{4}(PTC|PLC|FTC|OPC)[0-9]{6}`: a vendor-agreement issues list made that claim while CIPL's CIN sat in the vault.

### Step 4: Standard positions (Schedule 1 defaults)

| Term | Champions position |
|---|---|
| Governing law / venue | India / exclusive jurisdiction Bengaluru (arbitration optional). Never cede venue by default (Moneybee ceded Mumbai, ZebPay ceded Hyderabad; both were mistakes). Counterparty outside India: prefer arbitration seated Bengaluru over court jurisdiction, because an award enforces abroad under the New York Convention while an Indian court judgment often will not; a foreign seat is still ceding venue. Counsel confirms the seat. |
| Term | 2 years |
| Survival | 3-5 years **from termination** (never "from disclosure"); trade secrets and Personal Data perpetual |
| Non-circumvention | 24 months where purpose involves referral, introductions, revenue share, brokers, or capital sourcing. With fee/commission recovery and 10-day prior-relationship notice. Never disclaim NC/NS against a vendor touching lead flow (the Arkentech mistake). |
| Non-solicit | 12 months, mutual |
| Incident notice | 48 hours (24 hours for PHI or delivered data) |
| Residuals | Expressly excluded + no-combination rule. Strike any "indistinguishable expertise" carve-out on sight (the LakeB2B-archive loophole). |
| Sample data deletion | 15 days from request or evaluation end |
| Liquidated damages (Database NDA) | Greater of a fixed USD floor or 3x list licence value; 48h no-notice audit on suspicion; never leave the amount blank |
| Perpetual survival of ALL CI | Refuse (the executed ZebPay term). Perpetual applies to trade secrets and Personal Data only. |
| One-way data warranties on Champions | Refuse or mutualise |

### Step 5: Red-flag review checklist (run on ANY draft, ours or theirs)
1. **Entity defect:** trading name or blank CIN on either side?
2. **Agency leak:** anything stopping internal circulation beyond a deal team, or handing material to their agency/contractors? ("Employees and advisors with a need to know" alone is NOT enough.) Require deal-team ring-fence, agency consent gate, disclosure log.
3. **Data as a subclause:** if records move either direction, require the Database NDA (prohibited uses, seeding with prima facie breach presumption, security schedule, liquidated damages).
4. **Non-circumvention missing** where purpose involves introductions, brokers, members, landowners, or investors = deal-killer gap.
5. **Residuals clause** present? Strike it. The same class covers a free-to-develop clause ("Recipient may currently or in the future be developing information internally ... nothing in this Agreement is a representation that Recipient will not develop ..."): flag it for counsel whenever it lacks the master 7(d) qualifier "without use of or reference to" the Confidential Information. One transcript-only review called the form standard and missed this clause, read aloud on the recording.
6. **AI ingestion** unaddressed? Add the bar.
7. **NC/NS expressly disclaimed?** Reverse it.
8. **Venue ceded?** Push for Bengaluru.
9. **Survival from disclosure instead of termination? Perpetual all-CI? One-way warranties?** Flag all three.
10. **Facts right:** product names, property names, meeting dates, purpose recitals must match the client's vault note exactly (AtlasFive, not "Atlas V").
11. **Site access contemplated but no premises rider?** Add it.
12. **Member/guest PII in scope but only "business contact data" permitted?** Fix the scope both ways: permit what is needed, bar the rest expressly.

### Step 6: Deliverables
- **Drafting:** .docx via the docx skill, built from the relevant master with Schedule 1/2 completed, modules toggled, and the Known Bugs fixes applied. Filename: `NDA_Champions_x_{Counterparty}_{Mutual|Database|RE|Club|Tour|Staff}_{YYYY-MM-DD}.docx`. Save to `Atlas/Clients/{client}/`; Legal folder copies stay canonical.
- **Reviewing:** vault note `Atlas/Context Docs/Legal/NDA Assessment - {Counterparty} {YYYY-MM-DD}.md`: Verdict up top (patch vs reissue-on-master), what the draft gets right, defects table in priority order, actions checklist, wikilinks throughout.
- Where masters were modified, the accompanying note carries a deviations-from-master table (change, why, what counsel must review). Counsel reads that table, not the whole draft.
- Unresolved facts stay as visible `[CONFIRM: ...]` placeholders plus a closing "Items to confirm before sending" checklist, delivered SEPARATELY from the sendable file. Never invent entity names, addresses, dates, or terms.
- **Send gate, run on the sendable file itself** (the note never gets this pass): extracted text must show no em dashes, no other client's name, and no `Examples:` / `Note N` / how-to / version-footer remnants; the count of `[CONFIRM` markers must equal the count of highlighted runs, so every placeholder is highlighted and nothing else is; then `docx_validate.py` plus a visual first-page check. Nothing leaves until all of it passes, and if no renderer exists say in your reply that only the first page was seen.
- End every deliverable: "Commercial drafting for internal use, not legal advice." Recommend a counsel pass on modified clauses; India s.27 restraint-of-trade risk on NC/methodology bars is specifically flagged for counsel.

### Step 7: Counsel sign-off and template release (DocuSign or shared library)

Counsel approval binds to one exact file, never to a template name.

- One release record per form, version and contracting entity: file name plus the SHA-256 of the draft actually submitted, entity and use-case scope, reviewer, written decision (hold / revise / approved within scope, with conditions), evidence link, review-by date. Hash the file you sent, and never label an internal-draft hash "approved".
- A named reviewer is not sign-off, and routing a review request is not approval: only the written ruling opens the next step, and wording approval never authorises a specific send.
- Nothing enters DocuSign or any shared template library before that ruling. Only the final clean file goes in, behind sign-in; test permissions, an incomplete envelope and archive retrieval in a sandbox before first live use. Never report the setup done on a routing decision alone.
- Finance evidence (registered entity, director authority) and any data/privacy clearance are separate records from the legal wording ruling. All three must exist before a template is marked usable.

## 100X Longevity people and vendor NDAs (not a Champions master)

100X Longevity Private Limited signs on its own paper, never as Champions. CIN U86900KA2026PTC224883 per public registry aggregators: Finance verifies it against the Certificate of Incorporation. The set is three 2-page variants (Employee, Consultant, Vendor mutual) generated from one script: `Atlas/Context Docs/Legal/100X Longevity NDA/build_nda_100x.py`. Edit clause text there and rebuild, never hand-edit one variant, or the three drift.

- Bond (minimum service) is enforceable in India as an in-term covenant when the liquidated damages are reasonable and told to the hire up front (Vijaya Bank v Prashant B Narnaware, SC, 2025 INSC 691). Draft it with a pro-rated sum and "nothing payable if the Company ends employment without cause".
- A post-exit non-compete on an employee or consultant is void under Section 27 whatever its length (Varun Tyagi v Daffodil Software, Delhi HC, 2025). When Deep wants one anyway, draft it narrow (same role, named Competing Business, India), add a severability clause, and say plainly in the note that it is a deterrent, not an enforceable bar.
- For a vendor, write the non-compete as no-use plus non-circumvention and state that ordinary business with other customers is untouched.
- Before adding a bond or non-compete, read the entity's offer-letter and consultant frameworks: when they say "no bond, no non-compete", raise the contradiction as a decision for Deep instead of drafting past it, because a court reads conflicting documents against the Company.
- A 2-page limit is a Word fact. Word's AppleScript `save as` to a path outside its group container hangs on a Grant File Access dialog, and Quick Look ignores columns and section breaks. Never run `close every document` against Word: it closes Deep's own open files. When no render is possible, report the page count as unverified.

## Clause library (harvest sources when drafting)
Seeding + reversed burden of proof (EGS 6.3 / DB master 9.2) · NC fee recovery + prior-relationship notice (EGS 10.3-10.4) · deal-team ring-fence + agency consent gate + disclosure log (EGS 4.2-4.3) · residuals exclusion + no-combination (EGS/Gorisco 7) · AI outputs deemed CI (EGS 23) · LD formula + no-notice audit (DB master 13.2/9.3) · individual personnel acknowledgment table (Cirralogix vendor template) · LinkedIn Profile access/ownership/platform-compliance trio (LakeB2B archive; the only part of that form to keep) · data ownership absent SOW (Arkentech 4b) · liability-cap disapplication for confidentiality/data breaches (Moneybee 11 / Gorisco 16.2) · lead handoff to a partner: outcome-disclosure (any deal or payment from an introduced lead reported within N business days) plus a lead-status register the partner must update on a fixed cadence, both written as Database NDA obligations, which is what makes a per-lead fee or revenue share enforceable without CRM access.

## Style rules
- No em-dashes anywhere.
- Defined terms capitalized and consistent; every defined term must be used.
- Plain, tight legal English. Tour NDA reads warm and human, not legalese.
- Tables for comparisons in review notes; wikilinks for vault references.

## Escalation
- PHI, MNPI, title documents, or member PII in scope: flag for counsel explicitly, not just the standard disclaimer.
- Asked to weaken Clause 4/5/10 protections, accept perpetual all-CI survival, or accept one-way warranties: present the risk in one paragraph, let the user decide, never weaken silently.
- Counterparty insists on their paper: run Step 5 against it and negotiate the gaps rather than accepting wholesale.

