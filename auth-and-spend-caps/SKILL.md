---
name: auth-and-spend-caps
description: Use when an internal tool needs team sign-in and caps.
version: 1.0.0
author: Champ
license: MIT
metadata:
  hermes:
    tags: [auth, billing, caps, internal-tools]
---

# Sign-in, roles and spend caps for an internal tool

Deep's pattern for handing an internal tool to his teams: nobody self-registers,
he creates the account, each account carries its own spending allowance, and he
adjusts all of it from an admin screen. Auth, billing and data judgment stay in
the main lane; the UI goes to the frontend lane (`model-routing`, "Backend
contract first" for that handoff).

## When to Use

- Deep wants a tool handed to his teams with per-account capping and an admin
  screen he adjusts himself.
- An internal tool currently runs on one shared API key and needs real accounts,
  roles or spend limits instead.
- A review of an internal tool turns up self-service sign-up, an unbounded caller,
  or caps enforced only in the UI.
- A frontend lane is about to be handed a tool UI with sign-in, limits or usage
  screens: the endpoint contract must exist first.

Not for consumer apps built on Clerk (`clerk-auth`) and not for outbound send
paths (`permissioned-send-lane`).

## 1. Fix the access model before writing code

Decide and write down, in this order:

1. **Who may hold an account.** Public sign-up is off; accounts are created by
   the super admin. Domain allowlisting on his own company domains is the default
   gate, and the list is editable in the admin UI rather than hard-coded.
2. **Roles.** At minimum `user` and `admin`, plus exactly one super admin who
   cannot be demoted, banned or deleted by any endpoint. Enforce that in the
   mutation itself, never only in the UI.
3. **Money.** Three numbers: a per-person monthly cap, a per-run cap, and a
   company ceiling for the month. Each has a default, each allows a per-person
   override, and "use the default" is its own state.
4. **Tiers.** Optional capabilities (premium lookup, live reachability) are
   per-account switches, off by default, implicitly on for admins.
5. **Ownership.** For each resource, declare whether it is personal or shared by an
   explicit company, entity or channel grant. Test the same scope on lists, direct IDs,
   downloads and background jobs. Return the same 404 for missing and out-of-scope
   records so another caller cannot learn which IDs exist.
6. **Delegated scope.** Keep the current server-owned account grant separate from the allowlist a user selects for their agent. Missing or empty grants authorize no live accounts. On credential issue, reject any requested scope outside the current grant. On every submission and both delegated and manual execution paths, check the target against the current grant before writing records or dispatching. Revoking an account must take effect on the next request without waiting for a credential to expire. Keep fixture-only restrictions separate from live authorization.

## 2. Auth plumbing

- Apply the suite standard to new and existing apps: Better Auth for public products and Cloudflare Access for small internal utilities. For internal tools that need app-level accounts, roles or spend caps, enforce those in the app; the Access gate does not replace per-user authorization. Migrate existing Clerk apps on their own cards. Read the current Better Auth setup through Context7 before writing code.
- Moving an app off another auth provider is a data migration, not an import swap: wallets, runs, files and API keys can be keyed by the old provider's user id. Preserve app user IDs, link only through an unambiguous verified email, stage the browser switch behind a flag, and leave service keys and signed links unchanged unless in scope. Before requesting cutover, pin the tested Git base and the live deployment version separately; a clean patch against repo HEAD does not identify what is serving traffic. With authorized aggregate reads, count legacy human accounts lacking a usable email and plan continuity for them. For a flag-based switch, state what each mode issues, accepts and revokes before changing the code. Hold cutover if account or session continuity is unproven.
- Session cookie for the browser UI. No API key field anywhere in the UI: a key
  in the browser bypasses every per-account cap, and a shared key can only be
  bounded by the company ceiling.
- Password storage follows `credential-and-secret-handling`: slow salted hash,
  never SHA-256, never reversible encryption.
- Access is granted by a single-use, short-lived setup link minted by an admin
  endpoint, so the person sets their own password and no credential passes
  through Deep or a teammate. Deliver the link as a file with its expiry and
  reissue route (`credential-and-secret-handling`).
- Prove sign-up is closed rather than assuming it: the public sign-up route
  answers with a status saying it is disabled.
- Inventory the active Clerk dashboard Restrictions before migrating: invite and domain gates are provider configuration, not behavior that moves with the code. Rebuild the approved admission policy in the app before provisioning a user or linking a provider identity. For an invite-gated app, admit a verified email only by an unambiguous existing human membership, a valid pending invite, or an explicitly configured owner exception. A service identity is never a human membership. Without a grant, return 403 without creating a membership or identity link. In the frontend brief, require an app-level access check before rendering private content: a provider session authenticates identity, not membership. Distinguish an invitation-required 403 from a signed-out 401 so denial does not trigger a login loop. If app middleware reads the provider session without forwarding its renewal cookie, call the provider's session endpoint from the browser and verify renewal there; successful protected API reads alone do not extend the browser session.

## 3. Enforce caps at the choke point, not in the UI

- Check the ceiling in the charged route itself, on every path that spends:
  single check, batch upload, background job run.
- **Claim and reserve before dispatch.** Atomically claim one stable operation ID and reserve its bounded cost against each applicable cap before calling a provider. A second request returns the existing result or in-progress state, not another call. Keep approval thresholds distinct from hard caps: approval binds an exact payload revision and never raises a cap. Recheck the grant, revision, quote and caps at dispatch.
- **Settle or hold, never guess.** Record actual usage and release only the unused reservation after a confirmed outcome. A timeout with unknown acceptance stays pending reconciliation; do not release the hold or retry it blindly. A confirmed pre-dispatch failure may be retried within a documented bound. Deduplicate callbacks and settlement by operation ID.
- **Track workflow completion separately from provider settlement.** Persist confirmed results or provider handles before parsing or assembling the final artifact. Give in-progress claims an expiry and a recovery path: resume from saved outputs without recharging, reconcile uncertain acceptance, or record a terminal failure a human can resolve. A settled charge with no saved artifact is not an active job. Test malformed provider output and a failed result write after settlement, plus a process restart mid-run; assert a bounded outcome and no duplicate dispatch or charge.
- Failures carry the whole story: a 402 whose `detail` names spent, limit and
  company ceiling; a 403 whose `detail` names the tier and who can switch it on.
  The UI displays what the API returned and invents no numbers of its own.
- Admin cap edits validate bounds (a number or explicit null, sane range) and
  return every bad field in one response, so the admin screen can show them all
  at once.
- A run that crosses its ceiling stops on the request that crosses it and says so
  in the job note; it never silently truncates the list.

## 4. Admin surface

The super admin screen covers: people (list with effective caps and spend this
month, edit caps, switch on/off, reissue setup link, change role), limits
(allowed domains, default caps, company ceiling), usage (month, total against
the ceiling, spend by person, recent activity). Write that endpoint contract
verbatim into the brief; the frontend lane never invents endpoints.

Before freezing the brief, exercise each screen's endpoints over HTTP as the least-privileged role that can open it. Write down which controls each effective grant enables. A chart-only grant can show cited row numbers already returned with the chart, not fetch source records or run history. If history is unavailable, show the latest result without a picker. Return a distinct empty state only after the full access check passes; keep the same not-found response for missing explicit IDs and out-of-scope requested IDs. Verify both callers against the same route. When the brief asks for more data than the approved API permits, narrow the brief or seek a separate access ruling; never widen grants to make the UI work.

## 5. Verify honestly

1. Local first, with every paid provider blanked and throwaway auth secrets
   (`workers-development`). Prove the blanking from an app response before any
   test that could call out.
2. Exercise every refusal, not just the happy path: wrong password, banned
   account, duplicate email, wrong domain, reusing a consumed setup link, a
   non-admin on an admin route, a person at a $0 cap, another person's job id, a
   self-service cap raise. For a sign-in migration, use a local verified but uninvited fixture and confirm denial on the identity endpoint, private reads and privileged writes with all unrelated request checks satisfied. Assert no membership or identity-link rows were created. Pair it with an invited fixture that receives the intended role and consumes the invite. A signed-out 401 or an Origin rejection does not verify the admission gate.
   For a flag-based migration, start on the unchanged base, then test the flag unset, each explicit mode, and the switch back on the same disposable database. Assert that an active session survives each transition if promised, expired sessions stay expired regardless of issuer, sign-out revokes sessions on either side of the switch, and users created under the new provider can sign in after rollback with the same app ID. Use the actual admin and browser or mobile clients for the journeys they own (`verification-gate-integrity`, "Name the fixture boundary of every pass"); include a queued write across the switch if the client supports offline work. Raw HTTP checks do not verify persistence or replay in the client.
   For delegated account scope, pair an authorized control with missing and empty grants, out-of-scope issuance, and a request that was allowed before an account was removed. Reuse the same credential after removal and test submission plus both start paths. Assert denial leaves no new draft, run, charge or outbound call. A fixture refusal based only on the user's selected allowlist does not prove the server grant check exists.
   Check provider readiness before creating records that depend on it. If missing configuration or session issuance can refuse registration, assert the refused attempt leaves no partial account or identity link and the same identity can retry after configuration is restored. A protected-route refusal or a healthy public endpoint cannot prove registration is atomic.
3. On the deployed URL, signed-out checks only unless Deep approves a paid probe:
   health, sign-in route present, public sign-up refused, signed-out API 401.
   Never bootstrap, create accounts or sign in on live to test.
4. When the paid provider has no key yet, do not stop at unit tests: put the provider's base URL behind one env var, run a local fake that plays each outcome (done, asks, capped, failed) with every payload labelled SAMPLE DATA, and drive the member journey over real HTTP on the local runtime. Report it as proven on a fake, with the provider's response shapes named as unverified.
5. Mutate each money number on its own and require red: the per-person cap,
   the per-run cap check, the per-run ceiling clamp and the company ceiling.
   The clamp is armed only by a request above the ceiling: one Treg suite never
   sent more than 1.0 against a 1.00 ceiling, so deleting the clamp left 119
   passed while the two daily caps each went red.
6. Exercise the shared execution boundary over real HTTP on the intended database.
   Race duplicate submissions and assert one dispatch per intended operation, with
   no incomplete result marked ready. Simulate an ambiguous timeout and assert the
   hold remains; replay a callback and assert one settlement. Use fixture providers
   and separately label live provider behavior unverified.
7. Name which layer each claim rests on, and call an unexercised layer
   unexercised (`verification-gate-integrity`). A route-selection claim needs the
   probe that exercises it; otherwise report it as fixed in code, unproven in
   production.

## Pitfalls

- **Do not retire an old shared key on your own.** It is a cap bypass (bounded
  only by the company ceiling) and may still be wired into scripts; stage a
  decision card with keep/retire options and your recommendation first.
- **A null cap is "use the default", a 0 cap is "cannot spend".** Rendering them
  alike either blocks a person who should run free or silently zeroes someone who
  was meant to be limited.
- **A tier flag read raw off a user row lies for admins.** Show effective
  permissions, and state the display rule in the brief so the lane can be graded
  on it.
- **One-time links must be single-use and expiring, and their expiry must reach
  Deep.** Say when it expires and stage the reissue if the screen it unlocks
  lands later than that.
- **Do not hand the frontend lane architecture.** Land the endpoints, migration
  and pushed base branch first, paste the contract verbatim, then create the card.
- **On Cloudflare Workers with SPA assets, add `"run_worker_first": ["/api/*"]`.**
  With `not_found_handling: "single-page-application"`, a browser navigation
  (`Sec-Fetch-Mode: navigate`) to `/api/auth/reset-password/<token>` is answered by
  index.html, so every setup link opens the app shell and never redirects. curl
  sends no such header and passes, so prove setup links in a real browser.
- **Specify the Origin policy on cookie-authenticated writes outside `/api/auth/*`.** Better Auth does not apply its Origin check to your app routes. Compare the request Origin against the configured trusted origins, not `url.origin`, so a dev proxy does not change policy. Reject foreign origins and decide explicitly what to do when Origin is absent. Verify trusted, foreign and absent Origin separately with the same local session and request; a foreign-Origin denial does not prove a missing-Origin denial. Verify the API-key path separately without Origin so the browser rule does not break scripts.
- **Prove the setup link in a browser before you report it as working.** Open it
  with a real browser and confirm the Set password screen. Opening it does not use
  the token up; only submitting a password does.
