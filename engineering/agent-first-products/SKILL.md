---
name: "agent-first-products"
description: "Use when building a standalone agent-first product or suite."
version: 1.0.0
license: MIT
metadata:
  hermes:
    tags: [agent-first, mcp, api, webhooks, prediction-ledger, verification]
    category: engineering
    related_skills: [mcp-builder, third-party-data-source-adoption, visual-verify]
---

# Agent-first products

Build order for standalone products that expose controlled workflows to people or
agent callers.

## When to Use

Trigger on: "standalone application", "expose it via API or webhook or MCP", "make it
agent-first", "simulated audience or simulated users for testing messaging", "bring X
and Y into one suite", an admin creating or tuning bots or channels for their team, or any new tool where
an agent, not a person, is expected to call it first. Not for a feature inside an existing product (use that product's
development skill) and not for an MCP server on its own (use `mcp-builder`).

Each step gates the next.

## 0. Name the outcome before building any agent

Start with the outcome the caller needs, not a choice of runtime. Before adding an
orchestrator, write down who builds and reviews the app, what executes the workflow,
and where model calls run. A build harness is not a product dependency. Default to
a typed app-owned workflow with bounded model steps when the job has a known order;
keep authorization, spend and release gates in code. If an external assistant
contributes, give it a scoped structured handoff or an authorized tool surface,
never the owner's profile, vault or keys. Before any outside caller, settle three things:

- Who may call it, and how each caller is metered and revoked (a per-customer key, not
  the owner login).
- Data rights: contact-level or licensed data stays out of the first tool set until
  the licence and consent position is written down. Counts and aggregates come from a
  query, never from a model.
- Where inference cost sits. A read-only tool backed by rules costs us no model spend;
  a tool that calls a model per request does, and needs its own cost line.

### Pick the lightest agent pattern that fits

When an agent or multi-agent workflow is genuinely needed, climb this ladder from simplest to heaviest instead of defaulting to a full orchestrator:

1. **Tool agent:** one agent calling external systems via MCP or API (Gmail, Notion, HubSpot, Treg) for direct actions.
2. **Skills agent:** one agent executing a repeatable SOP encoded once in a skill for consistent recurring outputs.
3. **Router agent:** an intake classifier that reads incoming work and dispatches each item to the right downstream workflow or lane (support vs sales lead, triage).
4. **Sequential agents:** a fixed chain where each stage hands off to the next with a check at every boundary (prefer ICM folder stages before custom multi-agent framework code).
5. **Parallel agents:** N independent workers running simultaneously on separate items, with a final step that stitches and reconciles the results.
6. **Human-in-the-loop (HITL) agent:** the agent completes all prep and pauses for explicit human approval before external side effects. Mandatory for anything touching money, clients, or outbound sends.
7. **Orchestrator agent:** a main coordinator that decomposes open-ended goals and invokes specialist sub-agents dynamically. Use last, only when the work cannot be expressed as a simpler tool, skill, router, or pipeline.

## 1. Scope it standalone, before any code

- Own repo, own entry points, own API key. Sibling products (ChampIQ and any other
  internal app) are callers of the surface in step 3, never design dependencies.
- Cut a requested internal tie-in at scoping time, not mid-build: drop the branding and
  the shared assumptions, keep the generic integration seam, and record the cut in the
  spec so nobody re-adds it.
- Put the depth where the user's named primary use case is (for example a simulated
  audience for testing messaging). Everything else stays behind the generic surface
  until a real caller asks for it.

## 2. Data comes through the connection broker

Platform data (analytics, search, LinkedIn, Meta, ads) routes through the broker Deep
already uses (Treg, treg.to): the adapters hold no platform tokens and the product
needs no platform app review. Run the adoption checks in
`third-party-data-source-adoption` first; here, also:

- Verify broker auth (`treg connections`) before promising a live pull. A 401 is a
  human login step: stage a blocked card with the exact login and token-mint commands
  plus the acceptance check, never a retry loop and never a stubbed response.
- Ship a CSV path as a first-class fallback so the product works with zero connections.
- Pass the broker's cost-cap and attribution headers on every call, so one retry loop
  cannot run up the bill.

## 3. Expose only the surface the caller needs

For a private human-operated pilot, start with the authenticated workflow API and the approved UI. Do not add external agent interfaces before a real caller needs them. For a product meant to be called by external agents, ship and verify:

1. REST under `/v1`, bearer key minted once at init, OpenAPI at `/docs`.
2. MCP over HTTP at `/mcp/`, bearer auth, host allow-list configured for deployment.
3. MCP over stdio through a console entry point reading the key from env: the local
   agent path.
4. Agent instructions served at `/llms.txt` from the same source file as the packaged
   AGENT_SKILL.md. One file, two routes: copies drift and an agent obeys whichever copy
   it fetched.
5. Signed webhooks (HMAC-SHA256 over the raw body, header name documented) for result
   events, so callers react instead of polling.

Prove items 2 and 3 from an external client; see `mcp-builder`.

## 4. If it predicts or ranks: lock, tag, learn, score

- **Lock before results, at the database.** A trigger that rejects UPDATE and DELETE on
  prediction rows. An application-level promise is not a lock, and every accuracy claim
  rests on it.
- **Tag every prediction.** One tracking key per prediction, shipped in the
  destination's own attribution field (`utm_content=co_...`), so reconciliation is a
  join instead of a guess.
- **Fit, do not assert, the simulation's trust weight.** How far simulated judgment
  moves a number is re-fitted from real prediction/outcome pairs, and that fit is proven
  by a synthetic-recovery test that regenerates a planted weight within a tolerance. A
  hand-set weight is a placeholder and gets labeled as one.
- **Score honestly.** Accuracy is computed only from forward pairs. Demo and synthetic
  back-tests are labeled non-evidence in every report, and no accuracy claim reaches
  marketing until the forward scorecard carries it. Benchmarks carry their citation in
  the data file; ranges nobody measured are labeled derived.

## 5. Verification gate, in order

1. Tests: the full API loop, plus at least one MCP test if MCP ships.
2. Lint with a project config: known-idiomatic patterns become project-level ignores,
   not per-file suppressions.
3. Restart the server before re-driving anything. A running process serves the pre-fix
   code, and the next hour goes into hunting a bug that is already fixed.
4. UI: Playwright driving the real flow at 390 and 1440, console errors zero, then the
   full `visual-verify` gate (audit, shoot, look, fix, re-run).
5. If stdio MCP ships, prove the packaged launch path with an external client, per `mcp-builder`.
6. Dash count zero on generated HTML.

Numeric assertions take a tolerance wherever either side is rounded for display:
harmless display rounding must not fail the gate, and the fix for that is a tolerance,
never a weakened assertion.

## 6. Copy and provenance

- Normalized forms (stems, slugs, ids) are for matching; humans see the original words.
  Produce the display form where the data is created, not in each view, and grep the
  test tree for the old token in the same edit, since tests assert on strings.
- Vendor third-party skill sets with a provenance pin (a SOURCE_SHA file naming the
  upstream repo and commit) and their licence, so the rules can be re-synced and
  attributed.

## 7. Team bots are versioned configuration, never privilege

When an admin creates or tunes bots and channels for their team:

- One runtime, saved configurations: name, purpose, instructions, member and
  legal-entity grants, an allowlist of enabled tools, pinned knowledge sources. A
  product line that needs its own runtime, data or deployment is a separate app per
  step 1, not another configuration inside the first product. Reuse reviewed contracts and patterns, not the other app's operational stores, credentials or grants.
- Grants are enforced in code. Instructions, uploaded files and retrieved content
  must never be able to enable a tool, widen a grant, relax a policy or reach code
  execution; assert it with the same test you would run against an unauthenticated
  request, using a hostile channel prompt as the payload.
- Configuration rights and data rights are different roles. An admin who edits
  prompts does not inherit reads on every entity's documents, and the platform
  operator is not a backdoor to tenant data. State the actual data partition. If
  runs are entity-scoped, channels granting that entity can share those runs;
  never describe those channels as isolated data rooms.
- Publish as a version: preview against sample data, publish, roll back, and stamp
  the config version onto every result, so an answer traces to the instructions that
  produced it and a rollback provably changes behavior.

Money, withholding and tax features carry their domain rules in
`references/financial-evidence-rules.md`.

## Handoff

Anything that needs Deep (broker login, credentials, approvals) becomes a blocked card
carrying the exact commands, the acceptance check, and no secrets. The report states
what ran, what passed with counts, and what is unverified.
