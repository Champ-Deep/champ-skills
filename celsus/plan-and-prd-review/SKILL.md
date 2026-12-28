---
name: plan-and-prd-review
description: "Adversarially review an existing plan or PRD for gaps."
---

# Plan and PRD review

Stress-test a plan or PRD that **already exists**, then patch it. This is not a
drafting workflow and not a teardown.

**Trigger on:** 'assess this plan', 'adversarial review of the plan', 'what is
missing from this', 'does this have a clear goal and endpoint', 'what does done
look like', 'is the functionality complete end-to-end', 'go ahead and add all of
those'.

Sits beside two related skills. `decision-grill` turns a *spoken brief* into
dated rulings. `competitive-product-teardown` produces a plan *from a
competitor*. This one takes a finished artifact and asks whether it can be
executed and falsified. When a plan came out of a teardown, review both.

## Read the whole artifact, and its siblings, before judging

Read every line first. A review built on a skim produces the same generic
gaps every time and the user can tell.

Then find the documents that share ownership with it: sibling PRDs in the
vault, the effort note, the product's own README. Two documents claiming the
same subsystem in the same repo is a **real defect in the plan**, and it is the
finding most likely to change what gets built next.

The decision log is a sibling too. Vault decisions are dated, and a later note
often reverses or narrows an earlier one, so search the initiative's decision
notes and read the newest in full. A plan that silently enforces the reversed
ruling, or reverses a standing one without saying so, has the same defect as two
PRDs claiming one subsystem: it decides policy by omission. Turn the conflict
into an explicit decision with a recommendation instead of choosing in prose.

For evidence-led operating plans, check each claim, decision row and dated action against the exact source line, not just whether the citation resolves. For a roll-up, read the parent-level meeting records, initiative notes and live decision sheet as well as the approved inputs: agreements spanning multiple teams may appear in none of the input plans. Reconcile material parent-level items against each affected team's commitments, shared dependencies and active holds. Attribute meeting-summary claims to their source, distinguish reported approval from authority to execute, and carry conflicts as open decisions without lifting holds. Use Decided, Proposed or Unknown as the status, with qualifiers after it. Decided needs the ruling or agreement on record; a recorded date or owner does not make the action itself decided. A future default is a conditional outcome, not a ruling that already took effect. Mark unsupported owners and dates Unknown with the nearest relevant cite. Name the scope, denominator and caveat of any proxy beside the number; a system's conversion status is not proof of customer acceptance or payment.

When the brief itself arrives carrying several specs rather than one, resolve the
conflicts by DOMAIN and write the precedence down at the top of the artifact:
the newer document wins on behaviour and rules, the older one keeps whatever it
defined that the newer one never addressed (presentation, formats). Merging them
silently produces a plan that satisfies neither document, and a reader holding
the superseded spec sees a plan that contradicts it without saying why. Name what
was superseded explicitly, as a line in the deliverable, not as an omission.

## The falsifiability gate

The most common defect is a plan whose definition of done cannot fail.

> It is done when, over a measured 30 days, we can state our own measured rate.

Measure 8 percent, report it honestly, and the plan is satisfied. There is no
threshold anywhere, so nothing was ever at risk.

The test: could you measure a bad number and still honestly report success?
If yes, the plan is not falsifiable and needs thresholds before anything else.

The mirror defect is a threshold nobody can read. For every stop rule, name the
file or report that will hold its number and check that the field exists there
(read the evidence annex's own coverage table). If the data waits on an access
decision, name that decision card and give the rule a dated default for when the
data never lands. One Q1 sector note gated three stop rules on lead-level
industry and three comparable years, while the sibling annex written two minutes
earlier said no lead report carries industry and three years are not comparable,
so every rule would read CANNOT READ forever.

Then run each band against the plan's own workload. A ratio whose numerator and
denominator come from the same measurement, or a share measured with a component
stubbed out, can decide the band by construction. One speed plan killed a
frontend rewrite when "backend spans reach 70% of the backend request time" with
the model mocked (near 100% always), and gated eligibility on a "frontend share
of time to first answer" that none of its metrics measured. Every term in a band
needs a metric row with a command and an existing source (span name, log field).
When a band subtracts one timing from another, both ends must be the same event
(grep the emitter: a stream's first event is often a run-started marker sent
before any work, so "browser first text minus server first event" books all
server work as frontend time). Both timers must also start at the same point:
a browser timer started at submit includes every request the page sends before
the API call (a new chat's `threads/create` round trip, about 13 ms direct on
Intent Bot), so list those requests and either time them or name them as
backend time inside "frontend" F. And trace the harness's launch path to a 200
before accepting it: a served stack that skips the auth service or the test
suite's auth stand-in reads "not evaluable" on every run. When a harness reuses
a test fixture's stubs outside pytest, read what each stub returns: a query stub
often targets the suite's own seed collection (not your fixture), a fake stream
often reads a one-shot iterator that fails on request two, and a module that
calls `load_dotenv()` reaches a paid model unless every provider key is set
empty before import. "Fresh clone, no .env" is not that guard: `load_dotenv()`
walks up parent dirs, and a clone under `~/.hermes/` loads `~/.hermes/.env`,
which holds a live `OPENROUTER_API_KEY`.

## Map the requirements to code you already own, first

Before judging the plan's gaps, build the plan's own requirement list against the
repos this team already owns. One row per requirement: the section, what exists
(file, module, service, licence), and a state of exists, partial, or absent.
Absent rows are the gap list; partial rows are the real work, because the plan
usually assumes "exists" for something that imports but never runs.

Let an existing caller's code define the contract. When two systems must interoperate and one side already has a client, that client is the spec: name its file paths in the plan as read-only, and have both sides implement against it rather than a freshly invented interface. It removes a whole class of guesswork in parallel builds.

**Let the third party's own contract define the payload.** When the plan routes
through an external provider (a registrar, a payments API, a data vendor), the
provider's field names and required-block rules are the contract, not our
internal types. A payload mirrored from our models passes every unit test and
fails the first live call, because an unknown field is rejected or treated as
absent. Name the provider reference (or a captured real response) as a read-only
input in the plan, require the literal field names pinned in a test, and require
optional blocks to be omitted rather than filled with placeholder data when a
human-only value (identity, contact, billing) is not configured yet. That missing
human input then becomes its own decision row naming the exact fields, instead of
a code change discovered at the first transaction.

Check the absent ones against sibling repos too, not only the repo under review:
a component written for another product often answers this plan's requirement
outright.

**When most requirements already exist, the headline verdict is a build decision,
not a gap list.** "Do not start this; wire these three together and build only
these seven items" changes what happens next more than any number of missing
sections, and it is the finding the reader will act on. Lead with it, then give
the gaps.

Prove the mapping with a run, not a read: an existing module counts as existing
only after it has been imported or executed. A file that reads like infrastructure
can be a stub that reports success without doing the work, and the plan built on
it is wrong in a way no amount of gap-filling will fix. The code claim, not the
doc claim, is the one that survives.

**Audit where a response's fields get attached, not only where access is
checked.** A route or service gate can deny the deep read while the row
serializer still appends the sensitive fields (source quotes, meeting topics,
member names) to the view object it builds, so the data ships in API payloads,
notifications and search while every handler-level test passes. Grep the
serializer/view mapper for the field, not just the handler, and require a
per-audience safe representation at serialization time rather than hiding a
control in the UI. Same mechanism applies to outbound notices built from rows
the sender never re-reads.


Every acceptance criterion is one of two kinds:

- *demonstrate the mechanism* - the seam works against real data
- *meet a bar* - the mechanism clears a number

A plan made entirely of the first kind never fails. Fix it by attaching a
**ship / stretch / kill** value to each metric, and give every metric a
measurement method **and a named denominator**. Without the denominator the
number is argueable later: "8 percent of sessions" and "8 percent of identified
sessions" are different products.

Prioritise the threshold that decides whether the effort ships at all. The rest
are instrumentation.

Ship and kill must cover the whole range. The band between them (ship 80%, kill
under 50%) needs its own written disposition, such as hold the dependency,
investigate by error code, retest on a fresh window, plus what happens when the
sample is too small. A band with no disposition passes silently.

A no-escalation rule ("an admin cannot grant what they do not hold") is checked
against the role matrix's own grantor row. If the grantor holds none of the
capabilities a story step asks them to grant, the rule makes the story impossible.
The fix ("grantors compose any capability inside their scope") opens proxy
escalation for a team-scoped grantor, who can hand capabilities they lack to a
colleague or a freelancer. So replay the positive and negative grant cases against the rewritten rule and role
matrix. Check assigned-role edits as well as new grants: an edit can confer the
same capability without a new assignment. Mark which member-kind columns are
ceilings, and test any self-only access separately from delegated access to others.
Call this a specification check until executable authorization tests pass.

A fallback path must not depend on the gated probe it falls back from. Parse the
child dependency table into prerequisites, mark the integration probe and live
branch unavailable, then resolve tasks whose prerequisites are met until no more
can be added. Name any independent rulings assumed resolved, and leave all other
optional decisions on Hold. Require the fallback, its fixtures and the end-to-end
harness to be reachable without the live branch. If they are not, split the child
into fallback and live work and make the harness depend on the fallback path,
not the live probe. This proves plan reachability, not that the harness ran.

### Ranking and personalization plans need a fair test

Before accepting a precision-at-k gate, compute the per-case ceiling from candidate relevance prevalence. A perfect ranker cannot pass an absolute precision bar when fewer than k useful candidates exist. Label the whole frozen candidate pool blind to all rank orders, report raw precision with its ceiling, and use a justified ceiling-aware metric plus paired gains against the same gated baseline. Test the existing heuristic as well as recency ordering, and require results per offer profile so aggregate success cannot conceal failed personalization.

Require point-in-time evidence before promising historical replay. Today's feed is not an archive: later edits and later discovery cause look-ahead leakage. Name a licensed archive or a forward capture period as a prerequisite, size the holdout account universe separately from the operational pilot, and count annotation work as snapshots x candidates x profiles x reviewers. Reserve genuinely unseen data for any retest and define what happens when a revision improves but still misses the ship bar. Never count repeated account/day observations as independent trials.

Separate rule authorship from holdout judgment. At least one independent labeller, a frozen rubric, reported agreement and a pre-agreed uncertainty method make the comparison defensible. Keep unknown fit visible and routed to review rather than silently scoring it as zero.

Put safety gates before the exposure they protect. A production-readiness phase can repeat isolation, recovery and abuse tests, but cannot be the first place they are required after real pilot users or a second organisation already received access. Shared-collection plans also need tests for subscription metadata leakage and tenant corrections poisoning shared entity records.


## The structural completeness checklist

Architecture documents get mistaken for PRDs. Telltale signs: sections named
*Phasing*, *Architecture*, *Success looks like*; no screen list; no verbatim
copy; escalation or handoff mentioned in passing and specified nowhere.

For any user-facing feature, check these seven. They are the ones that were
missing in a full plan that otherwise had a clear goal, verified research, and a
credible build sequence.

| Gap | The question that exposes it |
|---|---|
| Thresholds | What number makes us stop? |
| End-to-end journey | What does the user see in the first three seconds, and what are the named paths through? |
| Handoff spec | What triggers escalation, what does the human receive, where, how fast, and what is the user told about the wait? |
| Security and abuse | Prompt injection through the user's own input, data retention, tenant isolation as a *threat*, cost exhaustion on an unauthenticated endpoint, third-party script surface |
| Cost model | Cost per interaction, then per outcome, then break-even against the value of one outcome |
| Failure modes | One row per dependency: what the user sees when it is down, rate limited, or returns empty |
| Feedback loop | What is collected, reviewed on what cadence, and which single number is trended |
| Decisions | Is every open ruling listed with a recommendation and an owner rather than buried in prose? Do the enumerated counts in the prose ("pilot on N pages", "three touchpoints") match the items actually listed? |

`references/plan-audit-checklist.md` has the per-section question list to walk
a document against. It also carries the requirement-mapping table shape and the
run-not-read proof standard for claiming a module already exists.

**Report the cheap wins as arithmetic, not as features.** Cost modelling
frequently inverts a standing assumption about what the constraint is, and that
reordering is worth more than the section itself.

## Reconcile naming systems before mapping anything

When three naming systems describe the same work (the client's phase names, the contract's deliverable codes, the tracker's milestones), map them explicitly at the top of the review and refuse to proceed until each maps to exactly one of the others or is marked unmatched. A review that silently treats a tracker milestone as the client's phase validates the wrong scope and, worse, wires payment to the wrong deliverable. Note which pairs are confirmed by an artifact and which are only assumed, and keep "reported" separate from "verified" in every row: a builder's test count or all-green report is a claim until you rerun it.

## Plan-versus-reality drift

A plan being executed against goes stale, and a plan patched after the build has
moved is stale in a second way. After adding sections, also correct:

- the **live tracker, which outranks every local plan.** Issue state is not completion evidence: the comments carry the repo, branch, PR and test counts the state column never shows, so read them and drain the pagination before concluding a board is quiet. A repo that 404s from our account means inaccessible, not absent: say so and keep the workstream open rather than repeating a stale "nothing exists" claim, which sends the next session down the wrong track.
- the **header status line**, which usually still describes the doc as unbuilt
- **each phase's own status**, split into what is built, what is verified live,
  and what is outstanding. "Built and tested" and "proven against a real
  calendar" are different claims; say which one is true.
- any **gate the build already crossed**. Say plainly that it was crossed
  before the current thresholds existed, and that is why they are written down
  rather than assumed.
- **"not decided here" lists** that still describe something as deferred to a
  phase which deliberately did not build it.
- **thresholds that contradict a number written earlier in the same document**,
  and note the revision in place rather than silently replacing it.

## Stopping a build cleanly when the scope moves

When the user pivots from building to documenting, record the state first so the
document can describe reality: branch, commit, test count, and what is verified
against live systems versus only covered by tests. A plan that claims more than
was verified is worse than one that claims less.

## Adding the missing sections

Land them in place, not as an appended bolt-on. Write the block, splice it at
the anchor heading, then fix the status lines that the new sections made
stale, in the same pass.

Verify mechanically before delivering:

```bash
# no em/en dashes anywhere in the vault file
python3 -c "import re,sys;t=open(sys.argv[1]).read();b=[i+1 for i,l in enumerate(t.split(chr(10))) if re.search(r'[—–‒―]',l)];print('violations:',len(b),b[:5])" <file>
```

For a word cap, count the whole final file, including tables and source keys. If the brief does not specify a counter, cross-check `wc -w` against Python `len(text.split())` and leave headroom under both; they can disagree at the cap.

Then check heading order with a grep, and confirm every `section N` reference in
the body resolves to a heading that exists. Cross-references break silently
when sections are inserted and nothing looks wrong.

Deliver the path as `MEDIA:` so it renders as an openable card, never a bare
path. Summarise what landed and what is still the user's to rule on. Propose
numbers as **proposals until ruled**, not as decisions taken.

## Pitfalls
- **A sweep's hit list is read in full, and an all-clients ask is checked for exits.** When a brief says search meeting notes that name the brand, open every hit, not only the files whose title names it. One Recruit Champ Q1 plan skipped a Blackpearl discovery prep that recorded a Recruit Champ client's termination notice, a breach claim and an open offboarding reply, while the plan proposed review asks to every client user of the last two years and counted that account in its licence baseline. Before any row proposes outreach to all current or former clients, grep the hits for `terminat|offboard|breach|remove.*list` and name the excluded accounts with their cite. A newer note naming a different owner goes in the plan as a conflict, never only in handoff metadata. When a fix round adds an open dependency (an offboarding reply, a dispute, a missing owner), query the board again at fix time for an open card that holds it (`select id,status from tasks where status not in ('done','archived') and (title like '%<name>%' or body like '%<name>%')`) and cite that card with its live default in "Decisions this plan waits on": the main lane often cards the same gap minutes after the review comment, and a round 2 that listed the Black Pearl reply as "Deep, no card" missed a p196 DECISION created ten minutes before it started.
- **Before a roadmap proposes an owner, grep mail triage for that person's notice.** Run `grep -rIn -iE '<name>' Atlas/Email\ Triage/` for the last 30 days and read subjects for resign, notice or last working day. One Recruit Champ Q1 technical roadmap was about to put the Track 1 lead on every row to 31 Mar while a 21 Dec P0 triage row recorded his resignation with a 25 Feb last day. Keep such a fact out of the plan file entirely: the plan is the version the leads will see, and a "Deep only, remove before sharing" section relies on a manual strip that a staging lane can skip. Put it in a comment on the open personnel or capacity decision card (or a separate private note), keep the plan's later rows at owner "per Deep's ruling" with no date or reason, and add a neutral continuity milestone instead of naming a successor.
- **Before handoff, list same-day meeting notes on the same effort.** Run `ls -t Calendar/Meetings/ | grep <today>` and read any note that names the company, product or people after your source call. A 17:22 CIPL follow-up, six minutes after the roadmap call, reversed which lead takes new features versus existing operations and added a Q1 CIPL handoff target and two decision cards; the roadmap handed off without it and was returned.
- **Every dated decision card the plan creates gets a TASKS.md row in the same run.** After `kanban_create` of a DECISION with "default if silent by <date>", append an open Active row stamped `[kanban:<decision id>]` with the default and date, and grep for it before handoff. A card alone is shelved by kanban_wip with no deadline awareness.
- A page limit ("PRD under 3 pages") is checked by rendering, not by word count. Pandoc's default template sets `@media print { font-size: 12pt }` and `max-width: 36em`, so a print CSS without `!important` silently loses and the count reads high. Either print with `!important` overrides (A4, 10pt, 15mm margins) and read `/Count` from the PDF, or open the HTML and measure `document.body.scrollHeight` at 680px width against 1009px per A4 page. Reuse-matrix and decision tables are what overflow; compress their cells and turn the card roster into one paragraph before cutting content.
- **Scope negative findings to the fact and sources checked.** Search the effort, Atlas, meeting notes and cited transcripts for both the exact term and related terms, then read the hits and reconcile newer evidence. State which outcome the reviewed records do not establish, not that no notes exist for the period: a mention proves a note exists, not that it records the decision.
- A response measure must be computable from the copy it measures. Check every counted action (link, reply option, format choice) against the sample copy line by line, and define how every reply option is counted, including "maybe".
- A Wispr share link returns 422 (login wall) to web_extract. The meeting watcher's full read survives in the default session store: `sqlite3 -readonly ~/.hermes/state.db "select id from messages where role='tool' and content like '%<distinctive word>%'"`, then slice the matching row around the topic. Cite the message id as the source and copy no personal health detail. "Login wall" is therefore never a not_checked reason. Read the raw transcript before ruling any recap term undefined or a cohort out: a technology pilot brief excluded "dormant SABC accounts" as "not defined anywhere in the vault", while the transcript had Deep saying Santosh was pulling those dormant accounts to load into HubSpot. Quote the speaker's sentence and give one option per plausible reading.
- To attach a vault file to a card, `kanban_attach_url` rejects 127.0.0.1 (SSRF guard). Print `base64 < file | tr -d '\n'`, pass it to `kanban_attach`, then prove the delivery by matching `shasum -a 256` of the attachment's `stored_path` against the source.
- Linear private uploads (`uploads.linear.app/...` links in issue or comment markdown) return 401 to curl and web_extract. Fetch them with the Linear connector `GET_ATTACHMENT` using `upload_url` plus a `file_name` with the right extension; it saves a local file that read_file can extract. Do not label such attachments unreadable before trying it.
- An evidence note handed to you is a snapshot. Re-query the tracker for issues and comments created after its date before writing; a two-day-old note missed a whole new milestone of 15 issues.
- Before writing a PRD from a card, grep the live board for cards whose body names this card's id (`sqlite3 -readonly ~/.hermes/kanban.db "select id,status,title from tasks where body like '%<card id>%'"`). A sibling card may already absorb part of the scope, own a hotspot folder until a date, or fix a contract you must consume; plan the remainder in a new folder and parent the build cards on it instead of redefining it.
- **A card's train list is a snapshot: list every open PR before picking.** Run `gh pr list --state open` plus `git merge-base --is-ancestor <approved branch head> <each open head>`, not only the PRs the card names. A W50 deependhq card named drafts #36 and #38, while an unnamed draft #39 already carried the approved hero, the footer and 259 lines of Home.jsx; picking home work from the card alone would have collided with it. Pick surfaces no open head touches (`git diff --name-only origin/main...<head>` per head) and flag the shared files as hotspots.
- **When the 21st MCP is not connected in the planner session, read Deep's bookmark lists from the last cached tool results** (`sqlite3 -readonly ~/.hermes/state.db "select id from messages where role='tool' and content like '%source=\"mcp__twentyfirst__get_bookmark_list%'"`), say the cache date in the brief (search every profile db, since the newest copies usually sit in `~/.hermes/profiles/frontend/state.db`, and `https://21st.dev/community/components/s/<tag>.md` lists candidates with no key), verify licences on the public `21st.dev/@author/components/<slug>.md` page, and make the frontend card's step 0 re-read the lists live. Never read the lane's `.env` to call the MCP yourself.
- **Fan-out cards inherit a priority, not 0.** Create the Deep decision card at the live desk floor plus 1 (read the floor with `sqlite3 ~/.hermes/kanban.db "select min(priority) from (select priority from tasks where status='blocked' order by priority desc limit 15)"`; a fixed 95 was shelved under a floor of 101 on 21 Nov) and each build child at the root's priority or the assignee's current ready-queue top (`select max(priority) from tasks where assignee='<lane>' and status='ready'`). `kanban_wip.py` shelves every needs-Deep card below the top 15, so a p0 decision sits `scheduled` unseen and every child parented on it waits forever; a p0 child in a lane with 40 ready cards is `skipped_nonspawnable` on every tick. An RFP Engine decision card at p0 was shelved 6 minutes after creation, holding 3 build cards behind it.
- **Read the gate chain before you date a step or parent a child on an existing card.** For every existing card a sequence row dates, or a new child waits on, walk its `task_links` parents to the root and read each one's status, priority and run count. A `scheduled` DECISION whose default already fired, or a `ready` p0 card with `skipped_nonspawnable` events, means the row cannot move: undate it, name the stalled gate in the exceptions, and put the unblock ask on an open main-lane card. One auth sequence dated a ChampBeam importer step for "Thu 17 Dec" while its card waited on a decision whose hold default fired 20 Nov. It also hung the whole production-proof card off one tool's child, which in turn waited on a p0 UI card with 0 runs.
- Ground every recommendation in the repo before writing it: cite `file:line` for the mechanism you are changing, and mark each system as already-built / partially-built / not-built so the plan never claims work that does not exist.

- **Trace the downstream effects before closing a gate.** List every direct child (`select child_id from task_links where parent_id='<id>'`), then read its status, remaining parents, priority and assignee. State which children become eligible, which stay gated, and which must be detached or retired before closure because they are stale or outside the authorised scope. Name the execution context, not just the lane: route approved cross-card cleanup to the main lane in Deep's interactive session, not a dispatched worker scoped to the plan card. Verify the resulting links and statuses before closing the gate; asking Deep to approve the cleanup does not make him its operator.
- **Re-measure release-train conflicts against the current base.** Pin the checked base SHA and each held head, list open PRs including drafts and other agents' work, and use `gh pr view <pr> --json baseRefName,headRefOid,files` to identify shared paths. When Deep asks about parallel Claude work, reconcile the relevant project activity you can access with the live PRs; qualify the sources checked rather than treating unseen work as absent. Run `git merge-tree --write-tree <base-sha> <held-sha>` per held head and record the observed conflicts, separating source files from generated output. Shared paths indicate overlap, and a clean branch merge check is not proof that a cherry-pick sequence works. Recheck against the new base before execution if overlapping work lands after the plan is reviewed.
- **A brief that ends in "Decisions for Deep" ships with its decision card, never "decisions travel with this review".** Before `kanban_request_review`, create one blocked needs_input DECISION card at desk floor+1 holding every decision with A (recommended), B, C, a dated default if silent and the reply format, point the brief's decision section at it, and add its TASKS.md row stamped with that card. The brief's own row is stamped with the card under review, so reconcile ticks it at approval and the decisions vanish. Prefix the letters with the brief (OPS-1, not D1) when the same effort already has a desk card asking "D1 A, D2 A": a bare "D1 A" reply is then ambiguous. Two planner briefs in one effort each shipped D1 to D4 with no holder on the same day and both went back for it.
- **A child brief never settles a decision the plan leaves to Deep.** When the plan lists a ruling as "Decision N for Deep", the child card carries it as "PROPOSED, pending Deep's Decision N" plus what the child does if he rules the other way, never "decisions already made, do not reopen". Workers treat a card body as ground truth, so one 100X analysis card pre-ruled the scope and the pilot market that the plan itself held open. The same plan's decision list also needs a home a reply can land in (one stacked blocked needs_input card at desk floor+1, or the agenda of a booked meeting), because "Default if silent" with no card and no date never fires and never gets answered.
  If a shared decision sheet already owns the batch, cite its exact row and live card rather than creating another decision or putting the ask in prose. Propose uncovered decisions as new rows for that sheet. Before handoff, read each live card's newest ruling, block reason and comments; copy its exact default and deadline, say when none is recorded, and revise or drop moot asks. Compare every dependent action date with that deadline and the gate chain: a plan cannot ask for a ruling after its default has fired.
  A decision card whose options touch a sensitive capability (monitoring,
  capture, sending, money) additionally gets a short follow-up comment on the
  card stating what the ruling does NOT authorize (deployment, real data,
  production sends, HR delivery), scoped as a proposal not an approval; an
  answered A/B/C with no such comment is later read as green-lit shipping.
- **A note the card calls "v0 brief only" is not the human's ask.** Read Deep's own message that triggered the card (`sqlite3 "file:$HOME/.hermes/state.db?mode=ro" "select timestamp, content from messages where role='user' and content like '%<product words>%'"`) before keeping anything the old note decided. One Freelance Workspace PRD kept the 14 Dec visual direction for its UI child while Deep's message said "the UI on this desperately needs improvements".
- **Check an auto-decomposed card's premise against the source quote before writing.** The decomposer paraphrases the TASKS.md row and can turn "first iteration of their app, for feedback" into "build a feedback app". Read the linked desk note and the original transcript; if the product differs or the brief lives somewhere you cannot read, block with one decision instead of writing a PRD for an invented product.
- **A card's "reuse this" table can name the wrong host.** Before planning private endpoints into a named server, check the repo's visibility (`gh repo view <owner>/<repo> --json visibility`) and what its write path actually mutates. A Celsus OS Mobile card named the public `celsus-os` serve.ts (vault-entity labels) as the host, while the Kanban decision desk was the private `swipe_triage.py` plus `celsus-os-ui`. Run every named source script once too: `fleet_dashboard.py --json` returned 0 chats because it reads only the root state.db, and `decision_scan.py --decisions-only` crashed.
- **A permission row quotes the sub-item for the plan's own category, not the general row.** Rules schedules split hours and conditions by category (entry fee charged, berthing vs event, guest tier), so read every sub-item that matches the format you compare and quote its wording. One Island New Year brief gave liquor hours as "09:00 to 23:00, or to 01:00" for every format, while Goa excise item 6(iii), the entry-fee category its ticket option fell into, reads "for consumption upto 11.00 p.m."; the same brief cited a 12-month vessel berthing NOC as the jetty permission for a one-night event and built a filing deadline on it.
- **Re-read sibling card status and the repo's branches and PRs in the minute before the final write.** A long planning run outlives its first probe: one v2 PRD called the v1 backend "running, no branches, no PRs" while that card had finished and opened PR 1 mid-run, and named the wrong card as the desk's lowest. Rerun the status query and `gh pr list` last, then fix the sentences.
- **A cron in an "exists today" row is proven by its output folder, not by `last_status`.** A `no_agent` job that prints nothing logs `ok` with "Status: silent (empty output)", so `ok` only means the script exited 0. For every job id the table names, read `last_status` and `last_error` in `~/.hermes/cron/jobs.json` and count real versus silent files in `~/.hermes/cron/output/<job id>/`. One v2 PRD said two crons send the check-in brief while the 14:45 job had sent 0 of 26 on-time runs (its run sits inside the engine's quiet window, which ends at 15:00), and it named a ruling cron that had returned HTTP 403 on every run for 30 hours. Map every cron the card lists by id, including the ones that turn out broken.
- **One label on a page gets one source, and a fixture where the sources differ.** When two routes can feed the same on-page word ("3 need you" from a sheet total and from a desk list), rule which one prints, say the other is carried and never shown, and add a harness case that forces them apart. Fixtures that give both the same value pass every test while the live page shows two numbers: one Duet brief took the count from `totals.blocked` (all blocked cards) and the guide took it from `counts.desk` (top 15, no transient), both 3 in the fixture.
- **Never write back text that came from `read_file`.** It cuts any line over 2000 characters and ends it with `... [truncated]`, so a read, replace, `write_file` round trip silently deletes the tail of a long table row (one v2 PRD lost the gap cell of its first row this way). Edit long rows with `patch`, and after any scripted rewrite run `grep -c '\[truncated\]' <file>` plus a pipe count per table row.
- **A forbidden-string gate in a child brief matches whole words.** A case-insensitive substring grep for short terms passes on nothing: `Rs` hits "first", "followers", "years"; `rent` hits "different", "current". Write the gate as a word-boundary command the worker can paste, for example `grep -inwE 'price|free|offer|rent' <file>`, and give currency as a bounded pattern (`grep -inE '\bRs\.? ?[0-9]|₹'`; without `\b` it hits "hours 9" and "followers 10"), then run it on your own plan file before handoff: a gate that flags the plan itself will flag every draft. One Bake.fit plan shipped three child briefs whose `Rs` gate hit 14 lines of the plan.
- **UI copy and child briefs never quote a cron's clock time.** A string like "the 14:45 check-in writes it" breaks the day another card moves the job. Write the event ("the next check-in"), and grep the brief and every child card body for `[0-9]{2}:[0-9]{2}` before handoff.
- **A state word about another card is read from its runs.** "Staged", "sent" or "decided" about a card you cite comes from `select profile,outcome from task_runs where task_id='<id>'` and its comments, not from its title. A card titled "Stage artist options ask" with 0 runs was reported as "ask staged, not sent".
- **Do not invent what is missing from a skim.** Read all of it first, then
  name gaps by quoting the section that has the gap.
- **Do not treat a plan with a clear goal as a finished review.** A strong goal
  and a complete end-to-end specification are independent, and having the first
  is what makes people stop looking for the second.
- **Do not soften a kill threshold into a discussion.** A threshold with no
  kill value is a preference.
- **Do not claim a gap is real without checking the sibling docs and the code.**
  Another PRD may already own the subsystem, and a doc section with no working
  code behind it is a docs fix, not a rewrite.
- **Do not count a module as existing because it reads well.** A service file that
  imports, looks complete and reports success without performing the work will be
  planned around as infrastructure; run it once before the plan depends on it.
- **Do not confuse a passing gate with a revivable codebase.** A branch may boot
  clean while two subsystems both own the same table, a sequence write lands in
  the wrong foreign key, or nothing creates the migration-version table the ORM
  expects. Those are structural, so lifting a short list of donor files beats
  reviving the tree. Fixing five runtime blockers is evidence the gate works, not
  evidence the structure is sound; run the gate again after the fixes before you
  recommend revive.
- **Do not bury the ownership conflict in a list of improvements.** It changes
  what gets built next and belongs near the top.
- **No em dashes in any vault write.** Verify on the whole file after splicing,
  since a merge can reintroduce one.
- **Do not append an `UPDATE:` block under a sentence that was wrong.** Edit the
  sentence; a document that contradicts itself is worse than one that was
  briefly incomplete.

## Deliverable scope across a request with several asks

When the request names several deliverables (a build, a test through one system,
a batch of purchases), treat each as its own definition of done and map each to
what already exists before writing any of it. One deliverable blocked on a
human-only input must not stall the others: finish and verify what the existing
code already supports, stage the blocked one as its own decision, and report
three separate lists (shipped, staged, blocked with the exact missing input).
A single undifferentiated "not done" hides that most of the work landed.

## Zero-context reader pass (from Google's Elephant-Goldfish model)

After you have drafted the findings, hand the plan alone to a fresh `delegate_task` reader (no conversation, only the document and the files it cites) and ask what it cannot answer: unstated assumptions, undefined terms, steps that need knowledge only you have. Anything the cold reader trips on is a gap a future agent will also hit. Use it for plans that will be executed by other lanes. Skip it for one-page plans. Source: github.com/google/elephant-goldfish-model (Apache-2.0); not installed, the technique needs no plugin.
