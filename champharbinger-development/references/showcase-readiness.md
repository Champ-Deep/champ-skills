# Showcase readiness: the evidence run

Use when judging whether ChampHarbinger can DEMONSTRATE a workflow (an AI SDR
showcase, a team demo, an acceptance readback). Before planning any such demo,
also read the showcase plan and open SDR30 cards named in SKILL.md's Pitfalls,
and say whether the new demo is that showcase, a precursor, or separate.

## The readback command

The repo carries its own seven-stage readback, so never hand-write showcase SQL:

    node scripts/sdr-showcase-check.mjs --d1 champ-harbinger --campaign <uuid>

Run it from the repo root; it needs wrangler auth and `CLOUDFLARE_ACCOUNT_ID` and
shells into `deploy/cloudflare` to run wrangler. It prints seven gates (Intake,
Research, Ranking, Email, LinkedIn, Voice, Reply), then a Companies table and a
Voice table, and exits 1 on any FAIL.

- `--always-on`: checks the always-on surfaces instead of a campaign (still
  needs `--d1`).
- `--sql-only --campaign <id>`: prints the SELECTs without touching D1, the safe
  way to review its SQL. A hand-written replacement query must be validated
  against `db/migrations` first, not trusted because it ran.
- `--decisions <json>`: supplies stored ranking decisions. Without it, Ranking
  prints SKIPPED, and SKIPPED is not PASS.

Run it once per campaign under review and quote its gate lines verbatim.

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
