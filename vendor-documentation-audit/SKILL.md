---
name: vendor-documentation-audit
description: "Use when auditing doc readiness for enterprise onboarding."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [compliance, vendor, onboarding, audit, checklist, evidence]
    category: business
    related_skills: [xlsx, grounded-citations, celsus-vault, pdf]
---

# Vendor Documentation Audit

When a buyer, RFP or vendor onboarding asks "send your corporate, banking, tax
and insurance documents", produce a checklist that states what exists, what state
it is in, who owns it and what would clear each item. The deliverable is an
editable workbook plus a short verdict in chat. Never submit or send anything.

## When to Use

- A client or marketplace requests vendor registration, W-9/bank letter,
  insurance certificates or security evidence.
- Deep asks "what documentation do we have and is it up to standard" for any
  group company.
- Periodic readiness review of an entity's document pack.

## Procedure

1. **Enumerate the document classes before searching.** Six groups, so nothing
   is skipped:
   | Group | Typical items |
   |---|---|
   | Entity | Incorporation certificate, good standing, DBA, authority of signatory |
   | Tax | Completed payee tax form for the buyer's jurisdiction |
   | Banking | Bank verification letter, ACH/wire instructions, vendor setup form, invoice template |
   | Insurance | General liability, professional liability (E&O), cyber/privacy, endorsements |
   | Contracts | NDA, MSA/licence/SOW, data processing or data sharing terms |
   | Compliance and security | Privacy notice, subprocessor register, regulatory filings, ISO/SOC evidence, policy pack, questionnaire answers |

2. **Search the owned sources in a fixed order.** Vault first (`Atlas/Context
   Docs/`, `Efforts/Active/<engine>/`, `Atlas/Companies/<co>/`, `Atlas/Clients/`),
   then `TASKS.md` and email-triage notes for open requests and stated deadlines,
   then local mail attachment caches, then public registries. If the live mailbox
   needs checking and no mail tool is available, queue a read-only check as a
   kanban card and say so; never send, reply or submit.

3. **Read the documents as documents, not filenames.** Extract PDF text (e.g.
   `uv run --with pypdf python`) and pull effective dates, named entities,
   signatures, coverage terms and review cycles. A filename promising a letter
   may contain instructions, a receipt or a draft.

4. **Reconcile the legal entity first.** Compare the legal name across banking
   records, policy packs, certification claims and tax records. An Inc vs LLC vs
   group-subsidiary mismatch is a blocking finding: report it before the itemised
   list, because every other document inherits the ambiguity.

5. **Classify every item with the strict status vocabulary.** Use exactly:
   - `Copy found` - a document exists but may be draft, undated or partial (say which).
   - `Referenced` - something says it exists; the document itself was not seen.
   - `Not located` - not found in the sources searched.
   - `Cleared` - reserved for an owner's review; never set it yourself.

6. **Distinguish the instrument from its lookalikes.** Wire/ACH instruction
   sheet is not a bank verification letter; a payment receipt is not proof of
   account ownership; "incorporation mentioned in onboarding notes" is not a
   certificate in hand; a policy PDF is not a certification (check the
   certificate's scope and legal entity); a questionnaire cover claim is not
   approved evidence until its approval checklist is signed off.

7. **Check public registries with normalized matching.** Strip spaces,
   punctuation and case, then match legal name, DBA and domain. A no-match is
   evidence about those identifiers only: report "no filing found under these
   names or domain in the published file", never "not registered".

8. **Compute every count programmatically** (`collections.Counter` over the
   status column) before writing the summary table. Reported totals are hard
   assertions: if prose and counts disagree, recompute.

9. **Build the deliverable as an xlsx per the `xlsx` skill**: one sheet per
   document group with read-only findings columns (item, status, owner to ask,
   what was found, what clears the check) plus a working-log block (Review status
   dropdown, Expiry/review date, Proof reference), and a Sources sheet holding
   internal evidence refs and hyperlinked public URLs. Compute expiry dates from
   the document's own effective date, never from a default.

10. **Cite and verify.** Register public sources in the `grounded-citations`
    ledger at retrieval time; `verify --evidence --strict` needs the rendered
    Sources block in the draft. Finish the chat answer with an explicit
    verification-limits section naming the sources NOT checked (private finance
    repositories, insurer portals, live mailbox).

## Pitfalls

- **Say "not located", never "missing" or "does not exist".** The search scope is
  always partial; the stronger word converts your coverage gap into a false
  claim about the company.
- **Coverage not established is not "uninsured".** When limits and policy dates
  were not found, report exactly that; asserting a coverage gap can trigger a
  needless escalation.
- **Deadlines quoted from a subject line are unverified.** Verify the request
  and any prior submission with a known contact at the buyer before acting, and
  stage rather than send.
- **Never copy account, tax or policy numbers into the checklist, chat or
  scratch files.** Reference the restricted file path instead; the deliverable
  may travel further than the audit.
- **A certification claimed in a cover note may belong to another group
  entity.** Confirm certificate scope and the legal relationship before
  repeating the claim in any deliverable.
- **Status counts must match the prose.** Recompute with Counter at the end;
  hand-typed totals drift after row edits.
- **Do not mark anything Cleared to make the sheet look finished.** Zero
  cleared with a dated, owned gap list is the honest, useful state.

## Verification

- Reload the saved workbook and assert every sheet's row count equals its data,
  the status dropdown exists, hyperlinks count matches the Sources list, and no
  cell contains a raw financial identifier or an em dash.
- Visual pass: `qlmanage -t -s 1600 -o <scratch> f.xlsx` then `vision_analyze`,
  asking specifically whether the rightmost header and last column are visible;
  clipping hides in the final column.
- Chat answer: every reported count recomputed, every public claim cited, and
  the verification-limits section present.
