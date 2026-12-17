# Showcase readiness: the evidence run

Use when judging whether ChampHarbinger can DEMONSTRATE a workflow (an AI SDR
showcase, a team demo, an acceptance readback). Before planning any such demo,
also read the showcase plan and open SDR30 cards named in SKILL.md's Pitfalls,
and say whether the new demo is that showcase, a precursor, or separate.

## The readback command

Use the repo's seven-stage readback for its gates. Use separate, migration-tested SQL only for pilot measures the checker does not cover:

    node scripts/sdr-showcase-check.mjs --d1 champ-harbinger --campaign <uuid>

Run it from the repo root when live reads are authorized. It needs wrangler auth
and `CLOUDFLARE_ACCOUNT_ID` and shells into `deploy/cloudflare` to run wrangler.
It prints seven gates (Intake, Research, Ranking, Email, LinkedIn, Voice, Reply),
then a Companies table and a Voice table. Judge each gate rather than exit code.

- `--always-on`: checks the always-on surfaces instead of a campaign (still
  needs `--d1`).
- `--sql-only --campaign <id>`: prints the SELECTs without touching D1, the safe
  way to review its SQL. Validate any supplemental query against `db/migrations`
  and execute it on boundary fixtures before trusting the result.
- `--decisions <json>`: use the response from `GET /api/pilot/<campaignId>/decisions`
  through an authorized owner session after confirming the route and auth on the
  reviewed revision. Preserve the response body and bind it to the campaign and
  capture time. Do not hand-write it or widen endpoint access to get an export.
  Without it, Ranking prints SKIPPED. With it, confirm the expected eligible
  accounts are present and have numeric scores before accepting PASS. Import
  `ranking()` directly for an offline negative control with empty accounts,
  all-null scores and reversed scores, because shape and order checks alone can
  pass an empty or unscored list.

Run it once per campaign under review and quote its gate lines verbatim.

What exit 0 does NOT mean (checked on 95c29c1f, 16 Dec): the exit code requires only Intake, Research, Email and Reply (`exitCode` over items 0, 1, 3, 6), so Ranking, LinkedIn and Voice can be SKIPPED or FAIL under exit 0. The Reply gate passes on one halted reply with an answer even when other replies are unclassified, LinkedIn passes on any `sent` row (no receipt), Voice on any row with transcript and disposition (no consent check), and Ranking trusts whatever `--decisions` file it is handed. A readiness plan states its extra bar per gate (classified equals replies, decisions exported by the app, receipt, consent) instead of quoting the exit code.

### Read-only test baseline

1. Read `/api/version` first. In scratch, archive the matching commit with `git archive <served-sha> | tar -x -C <scratch-copy>` and run `pnpm install --frozen-lockfile --prefer-offline` there. Do not install or switch refs in the shared checkout: its dependencies may not match the build under test. Run the scoped suite with `CI=1 pnpm exec vitest run <paths>` and keep the raw log, exact path selection and build ID together. Use the Build loop skip and timeout rules in SKILL.md before reporting a baseline.
2. Run `CI=1 node --test scripts/sdr-showcase-check.test.mjs` separately in the canonical checkout. It uses `git ls-tree` on remote-tracking refs, which are not present in the archive. Record which refs the checker actually used; do not label this a checker run on the served SHA merely because the Vitest run used that SHA.
3. Read the failing assertion and the order of the checks before classifying the result. An outdated always-on assertion can fail after campaign SQL already prepared. Report the checker verdict, SQL preparation and live campaign evidence separately: Intake and Research share a statement, Ranking validates a decisions artifact rather than SQL, and preparation on local migrations does not query live D1 or pass a campaign gate.

## The readiness ladder

"Ready to showcase" is a staged ladder, not a feature list: prompt intake, fresh
prospect list, contact discovery, research, ranking, capacity plan, approved
drafting, send, follow-up, cross-channel stop, reply handoff. Report each stage
as proven, built-but-unproven, or blocked, with its evidence line beside it, and
never average the stages into one verdict. A stage whose data source is
unconfigured is blocked, not degraded.

A green unit suite and a passing readback are separate claims: quote the focused
suite's pass count WITH its skips, because a skipped protection reads green
(verification-gate-integrity, SKILL.md build loop step 7).

## Pilot data and isolation readback

1. Trace each required provenance field from provider response through storage
   to the readback. Treat entry-point labels as distinct from provider identity.
   Check the saved campaign, not just the live tool response, because mock
   labels can disappear on persistence. Mark rows without attributable provenance
   unproven; never count mock, imported or seed rows as sourced. Separate seed
   and sourced runs where the stored fields cannot enforce that distinction.
2. Define eligibility once for both WITHHELD and cost per usable contact. Use
   campaign-attributed estimated spend in the run window, not budget reservations
   or invoice claims. State freshness and verdict precedence; return null when
   no contact qualifies. From `git archive <reviewed-sha>`, apply the ordered
   `db/migrations/*.sql` to `new DatabaseSync(":memory:")` in `node:sqlite`,
   splitting each file on `--> statement-breakpoint`. Prepare the exact queries
   and assert both the per-row state and the denominator. Add a fixture with a
   fresh catch-all verdict and a still-current prior verification timestamp:
   checking positive verification first can mask the catch-all in both queries,
   so matching totals alone prove nothing. Add controls for a verified import,
   another campaign's spend and a zero denominator. Keep fixture results separate
   from production evidence.
3. For two-AM isolation, trace ownership through both storage and read paths.
   Owner-scoped mailbox connections are not enough: separate connections for the
   same address can each ingest an inbound message, and Overview can show inbox
   rows even when they did not link to that owner's send. State that as a code
   risk until delivery to both connections is observed. Check duplicate contact
   enrollment and the owner boundary of reply halts separately from dispatch
   collision checks. Scope overlap checks to the actual pair, join account
   membership through both `campaign_organizations` and `campaign_people`, and
   report counts or opaque labels rather than addresses. Keep the isolation gate
   open until the agreed mailbox and list separation is verified.

## Evidence rules per stage

- Discovery falls back silently. `discoverWithLakeB2B` returns `mode`, `source`
  and `lakeb2bConfigured`, and `source: "mock fixtures (no discovery source
  configured)"` means no real list was built whatever the code path looks like.
  LakeB2B needs `LAKEB2B_API_URL` set (a key alone does nothing, and
  `LAKEB2B_MOCK=true` forces mock), Coresignal needs `coresignal_api_key`,
  SearXNG needs `SEARXNG_URL` and returns `[]` when it is unset. Check wiring
  before judging code: `npx wrangler secret list --name champ-harbinger` for
  pushed names, plus `user_api_keys` rows and the `app_settings`
  `server_api_keys` row for keys that live in the database rather than env.
- Env names reach the app only through `APP_ENV` in `deploy/cloudflare/worker.ts` (forwarded by `appEnv`). On 95c29c1f that list has `LAKEB2B_API_URL`/`LAKEB2B_API_KEY` but not `SEARXNG_URL`, `CORESIGNAL_API_KEY` or `LAKEB2B_MOCK`, so pushing those as secrets changes nothing without a worker.ts edit and deploy. A Coresignal key in `user_api_keys` or the `server_api_keys` row needs neither. 17 Dec readback (C2): 9 secret names, none for discovery, verdict mock.
- Privacy traps in prod reads: `pilot_campaigns.test_recipients` entries are objects `{email, addedBy, addedAt}`, so string functions on `json_each.value` print the adder's address; use `json_extract(value,'$.email')` and keep only the domain. Prod `clerk_user_id` is address shaped, so a truncated owner id leaks its domain; label owners with `dense_rank() over (order by clerk_user_id)` in SQL instead.
- Channel stages are proven by rows, not by code. LinkedIn messages are staged as
  drafts beside the email path (`offerLinkedInDraft`) and we never send them;
  sequences hold at most four steps of `email` or `voice_agent`; a reply halts
  the contact's enrollments across campaigns. Count `channel_accounts` and
  `outreach_messages` before claiming a channel executed.
- A send-capacity figure is the LOWEST of three reads, never a sum: the ramp
  stage cap for the domain's age (`STAGES` in `src/lib/sequencing/send-policy.ts`,
  warm-up 0 then 10, 20, 35, aged from the earliest mailbox, unknown age reads as
  full legacy stage), the mailbox policy cap, and provider headroom
  (`applyProviderLimit` counts `provider_used` only when it was read today UTC).
  Summing `domain_health.provider_limit` across rotating domains gives a provider
  ceiling, which is not a safe sending recommendation.
