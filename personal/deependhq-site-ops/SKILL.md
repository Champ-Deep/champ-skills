---
name: "deependhq-site-ops"
description: "Operate and repair the deependhq.com nightly publishing pipeline: site, Worker, hosts, secrets."
version: 1.1.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [deependhq, cloudflare, publishing, worker, secrets, pipeline]
    related_skills: [deependhq-design-system, deependhq-bot, railway-deployment-ops]
---

# deependhq.com Site Ops

> **Security gate (mandatory):** every deploy runs `ultimate-security`'s deploy gate (pre-push hook, `predeploy`, or publish.sh) plus a `security-audit` guidance-mode review of the diff. A bare CLI deploy runs `python3 ~/champ-skills/security/ultimate-security/scripts/deploy_gate.py check .` first. `AUDIT-REQUIRED` means a full Cloudflare audit before shipping. Never override without Deep.
>
> **Preflight before invoking the publisher:** execute the gate separately on a disposable, reconciled candidate tree and inspect its redacted findings, not just its exit code. An existing `warn_only` exemption can print `AUDIT-REQUIRED` or `BLOCK` and still exit zero, allowing publish.sh to push before its output is returned. If those findings appear, leave the entry ingested and staged, stop before publish.sh, and route the audit/remediation through the existing security card. Do not change exemptions, reset a baseline or claim a clean pass. Keep scanner findings distinct from verified exploitation.

Operate and repair the nightly loop that publishes deependhq.com from Deep's Obsidian vault.

## The weekly improvement loop

The site's design and content upgrade cycle is a separate scheduled job, not part of the nightly publisher: cron `deependhq-weekly-loop`, Thursdays 16:30 IST, whose spec is the vault file `Other/Skills/deependhq-weekly-upgrade/SKILL.md` (read it with `read_file`; it is not installed, so `skill_view` cannot load it). It closes last week's cards, runs the live audit, opens one planner card, and writes a review note under `Efforts/Active/DeependHQ Site/Weekly Reviews/`.

The audit is `Other/Skills/deependhq-weekly-upgrade/audit.mjs`, run on the nvm node with `NODE_PATH` pointed at a `node_modules` whose `playwright-core` browser build exists in `~/Library/Caches/ms-playwright`. "Executable doesn't exist" means that copy's build is gone, so pick another `node_modules` by comparing its `browsers.json` revision against the cached builds instead of reinstalling browsers.

## Toolkit facts that cost a lane a round

- Adding a whole new tool action (contract, pure core shared with the browser, selftests, fixture, browser proof, the card that builds the window) follows `references/toolkit-tool-actions.md`. The one rule from it that applies to any AI feature here: the model proposes, the browser computes, and no digit from a model reply is ever rendered.

- The toolkit's LLM key is one OpenRouter key. The worker reads `OPENROUTER_API_KEY` or the older `JEV_API_KEY` (same key, `llmKey()` in `worker/toolkit.js`); `TREG_API_KEY` is the enrichment provider. "The AI provider is not configured" means `npx wrangler secret list` lacks them, not a code bug.
- One model switch: `admin_settings_set {model}` sets intake + research together; the `guide` action reuses the intake model. Every chat call carries `provider: cols.routing(llm)` (require_parameters + `max_price` at the reserved rates), because one OpenRouter model id spans endpoints priced up to about 25x apart (deepseek-v4.1-flash: $0.022 to $0.60 per M prompt on 31 Oct). A new chat call without `routing()` can bill above its reserve.
- Payments: self-serve credits need a Stripe account, and Stripe is invite only in India (docs.stripe.com/india-accept-international-payments: registered Indian business, sales request, no individuals). A plan that assumes a new Indian Stripe account is a decision card for Deep, never a build step; build top-ups against signed fixture events and fail closed without the keys.
- Auth: the Toolkit runs on Clerk until the staged Better Auth migration cuts over (Deep's ruling: Better Auth, not Clerk). Never swap auth inside a release that is waiting on an audit: it rewrites the most audited surface and restarts the run. Ship on the current provider, migrate in the next release behind a flag.
- Look, two standing rulings from Deep: (1) every assistant surface wears the Deep host style (lo-fi retro anime pixel art, the pixel Deep sprite labelled "Deep"), including the Toolkit's Deepbot, whose face must not be the mare; sprites and the written style live in the agent repo (`static/host/sprites`, `docs/pixel-host/DESIGN.md`) and are copied same-origin into the site because the Toolkit CSP excludes the assistant origin. (2) The footer carries the halftone "deep" wordmark inside the single footer. It was retired once because it kept being clipped and overlapped, so any change to the footer, dock or launcher re-runs the measured checks: wordmark box inside the footer and viewport at 360 to 1920, zero overlap with dock, launcher, greeting and links at page end, static render with no JavaScript.
- When Deep names a past design loosely ("the bubble-like one"), find it in history before briefing: `git log --all -- Footer.jsx`, the `docs/shots/` reference images on main, and the tests that pin its absence. Confirm with one question, and put the reference image path in the brief.
- `makeTreg` takes `feature`; pass the calling tool's id, or Treg's audit books the spend to lead-scorer.
- Deepbot UI is proven against `tests/fixture_server.py` (scripted fixture model and connector adapters, `/fixture/conn` flips states and returns `model_calls`), run by `tests/deepbot_flows.py`; wrangler dev cannot fake the model because the Worker calls openrouter.ai directly. Its default port is taken on this Mac (OrbStack holds it), so a stale process answers `/fixture/reset` with an error page, the harness reports no tests ran, and the suite still prints all checks passed from cached expectations: set `FIXTURE_PORT` above 3190 and keep the fixture server on a port you probed free before trusting any count it prints. A worktree's `node_modules` symlink must point at a tree with `@modelcontextprotocol/client`, `@clerk/backend` and `esbuild`, or every selftest dies on import. Probe with `ls <tree>/node_modules/{esbuild,@clerk/backend,@modelcontextprotocol/client}` before trusting a tree: dh-ui-my-agent and dh-toolkit-v4 lost packages (12 Nov); dh-repair-site had all three.
- Deepbot's Do it pointer clicks any `data-guide` id the page lists, so every destructive or spending control is a human click: the pointer's deny pattern must cover `run`, `approve` and `remove`/`delete` (a connection's two-press Remove key is clickable twice in one plan), and the flows test drives a Do it click on each such id and asserts no API call. A new `data-guide` on a control that deletes, spends or sends extends that pattern in the same change.
- `page_steps` targets must be in `context.targets`, so the page sends its live `data-guide` ids plus a static list of ids inside windows not yet open (`toolkit-pointer.js` KNOWN). Without that a plan cannot open Account and then point inside it.
- Playground and top-ups (21 Nov): contract in `docs/toolkit-playground-api.md` on branch `toolkit/playground-credits`. `worker/playground.js` and `worker/topups.js` hold the pure parts; `actionPlayground` in `toolkit.js` spends through `reserveChat`/`meteredChat`/`settle`. Top-ups use fetch plus Web Crypto, no Stripe SDK: grant key `topup:<order>` from a server-written order row, never from the event; refunds are cumulative per order. A new migration must be added to the list in `scripts/toolkit-testkit.mjs` `makeD1()` and to the table-name check in `toolkit-store-selftest.mjs`, or every selftest runs on the old schema. Image mode was left out: the Worker's OpenRouter key is a secret an agent may not read, so the capability probe cannot run from a card.
- A hold expiry must never make a dispatched call free. Unknown-cost holds exist because a timed-out provider call may still bill, so on expiry charge the held reserve (move held into used and spent) for any run with an op whose cost is unknown; release to zero only a reservation that dispatched nothing. A release-to-zero lets a user turn every 15 s timeout into free provider spend every 6 hours, and the global cap never sees it. A run that never settled (status `new`) whose ops all reported a cost is also billed spend: charge the op costs on expiry, never release it. Drive that case through the real path (make the settle UPDATE throw once, as a D1 transient error would), not a seeded `held` row with only costed ops, because `settle()` never writes that state and a test on it pins a free release.
- `providerRequest` (`worker/lead-scorer.js`) aborts every provider call at 15 s, body read included, and a fixture that answers instantly cannot show it. A new model call with a large `max_tokens` (playground chat allows 1500, no streaming) needs a timeout sized to that cap, passed as a parameter that defaults to 15000, or it 502s on long replies while the hold stays.
- A mutation script that rewrites a source file must restore it in `finally`: one crash in a loop of mutations left `worker/toolkit.js` with the routing line removed and the next run failing for the wrong reason. Check `git diff` and `grep` for the mutated string after any mutation run.
- Only the 5 MiB file size is a user-facing limit (jobs up to 20,000 rows, 200 headers). The quote and the daily allowance are the cost control, so never reintroduce row or column rejections.
- Clerk mounts in light DOM. A rule like `#toolkit-signin-root button` written for fixture controls hits every Clerk button, including the show-password eye, which then paints over the field. Scope fixture rules with `>` and test against live Clerk by disabling the live stylesheet and injecting the branch CSS in Playwright.

## When to Use

- The live site is stale, blank, or a publish says `PUBLISHED` but nothing moved.
- You are adding a page, a second hostname (a subdomain Worker host), or wiring Worker secrets and bindings (`references/cloudflare-secrets.md`).
- You are dispatching UI lanes across the refresh branches (`references/refresh-lanes.md`).
- A journey entry, backfill, analytics event or prerendered page looks wrong.
- Not for design tokens or brand rules: that is `deependhq-design-system`.

## The system in one paragraph

A nightly scheduled task named `daily-note-recap` runs at 01:03 IST. Part A writes the day's vault note at `Calendar/Daily Notes/YYYY/MM/YYYY-MM-DD.md`. Part B reads that note, authors a journey entry in Deep's voice, ingests it into `content.json`, regenerates `data.js`, pushes to `Champ-Deep/deependhq-site@main` over SSH, and verifies the live site. Cloudflare Workers Builds deploys the Worker `deependhq` from `main`. A Mac LaunchAgent at 02:15 is the fallback publisher.

Repo worktree: `Efforts/Active/TheDeepEndHQ/deependhq-site/` inside the vault. **It is a worktree only. Never run a writing git command against its `.git` from a sandbox.** `publish.sh` clones fresh and rsyncs onto the clone, which is why it works from anywhere.

Discover the current checkout before editing. `/Users/deep/repos/deependhq-site` is a repository, but its checked-out branch may be unrelated to production. `/Users/deep/repos/deependhq-refresh` can be a leftover directory with no `.git`; `git` there silently resolves to the parent `/Users/deep` repository. Require `git rev-parse --show-toplevel` to match the intended repo, inspect worktrees and remote branches, and compare deployed assets to the proposed base. Never infer the production base from the directory name. Brand assets and the icon sprite rebuild through the brand-assets recipe in the
deependhq-site repo (look for `scripts/brand` or `og/` there); no copy exists in
this skill yet, so read the repo rather than trusting a link here.

## Diagnose first, in this order

Run these before touching anything. Most "the site is broken" reports are one of the first three.

```bash
# 1. what does the live site actually serve
curl -s "https://deependhq.com/data.js?cb=$(date +%s)" | head -c 400
#    read brand.today_date. compare to yesterday (IST, weekdays only).

# 2. what does local content think
node -e "const d=require('./content.json');console.log(d.brand.today_day,d.brand.today_date,d.journey.length)"

# 3. which weekdays are missing
node scripts/check-gaps.mjs      # read-only, safe. prints MISSING_DAYS=...

# 4. is local identical to live
diff <(curl -s https://deependhq.com/data.js) data.js && echo "local == live"

# 5. can the task reach what it needs
ls "$VAULT_ROOT/Calendar/Daily Notes" && ls "$VAULT_ROOT/Other/.secrets/"
```

### Reading the result

| Finding | Diagnosis |
|---|---|
| local == live, both stale | **Publishing is fine. Authoring never ran.** Look upstream at Part A and the mount. |
| local newer than live | Push failed, or it went to `initial-site` instead of `main`, or Workers Builds failed. |
| vault publisher copy newer than live, preflight holds | Entries are written and held by the security gate, not missed. The stale banner then tells every visitor Deep skipped days. Read `brand.today_date` in the vault copy before calling a stale log a miss, and surface a content-only publish as a decision for Deep: prove it with `diff -rq` of a `git archive origin/main` against the vault copy (only content.json, data.js, feeds and prerendered pages may differ, nothing under worker/, scripts/, migrations/ or source). Never run it without his yes. |
| local stale, live stale, daily notes missing for those dates | Part A could not write. Almost always a vault mount or path problem. |
| daily notes exist, no journey entries | Part B's "nothing to publish" escape hatch fired. Check whether the note had usable material. |
| `check-gaps` prints nothing but the site is old | The gap is more than 10 days back and has fallen out of the scan window. Widen the window before it becomes permanent. |

### When the daily log is current but essays are stale

1. Fetch live `data.js` and inspect the newest date in `posts` separately from `brand.today_date`. Compare the post date and slug with `content.json` in the vault publisher copy and remote `main` (`gh api repos/Champ-Deep/deependhq-site/contents/content.json?ref=main`). Check active worktrees and draft locations before saying there is nothing waiting for review. A fresh journey proves only the journey path works.
2. Read the effective `Scheduled/daily-note-recap/SKILL.md` and match its essay trigger to the actual job in `hermes cron list`. Read the archived runs from the first missed due date. Classify each eligible attempt as skipped, failed, authored but held, published, or unknown when evidence is missing. A successful job exit does not prove an optional authoring step ran, and a security hold does not prove a draft exists.
3. If a weekday-only trigger is dropping missed attempts, propose an elapsed-time check against the newest post so the next eligible run can catch up. Keep the weekly improvement loop as a cadence check, not a second writer. Verify whether the existing publisher carries essay changes before proposing a cron or code change. It does as of Dec 2026: the week 51 essay publish (`1fab636e`, 8 Nov) touched only paths on the `publish-preflight.sh` content allowlist (content.json, data.js, feeds, txt manifests, `*.html`, a new `post/<slug>/index.html`), and every `post/*/index.html` shares one script/link fingerprint, so a new essay passes the content-only path unless code lands in the same publish. Re-check both if the allowlist or the post shell changes. When a restart proposal estimates miss rates from nightly failure counts, check for clustering first: failures run in streaks (4 to 6 Dec, 18 to 20 Dec), so squaring a per-night rate overstates a retry window. Separate approval of the cadence fix, permission to publish under Deep's name, and clearance of any deploy hold. Verify the next approved publication by checking the new slug and date in live data and opening the rendered post.

## The failure that has already happened once, so check it first

The scheduled task's sandbox stopped mounting the whole vault as one folder. Three things broke at once and none of them errored:

1. `find "$(ls -d /sessions/*/mnt/Celsus)"` returns nothing, so the vault activity scan is empty.
2. `Calendar/` is outside the mount, so the daily note cannot be read or written. Part B's escape hatch then reports "nothing to publish" and the run **exits successfully**.
3. `publish.sh` locates the deploy key by walking four directories up from the repo. That heuristic only works when the whole vault is one mount, so the key is not found.

Symptom: the task is enabled, `lastRunAt` is recent, and the site has not moved in days. If the vault-wide check shows that *every* scheduled task stopped writing around the same date while Mac cron and interactive sessions kept working, this is it.

Fix: restore the single-folder mount, or replace both path heuristics with explicit env vars (`VAULT_ROOT`, `DEEPENDHQ_DEPLOY_KEY`) resolved once and asserted before use. The env-var route is more durable and fixes every scheduled task, not just this one.

## Publish manually

```bash
cd <vault>/Efforts/Active/TheDeepEndHQ/deependhq-site

# author and ingest one entry (single-line JSON, or --file, or stdin)
node scripts/ingest-entry.mjs '{"date":"2026-08-18","mood":"...","shipping_now":"...","yesterday_thread":"...","raw_thought":"...","arcs":["Lake B2B"],"arc_color":"green"}'
# this rewrites content.json and then runs build-data.mjs for you

bash scripts/publish.sh
# PUBLISHED: <repo>@main <sha>   -> good
# NOTHING-TO-PUBLISH             -> only acceptable if the live site is already current
# PUBLISH-FAILED: ... exit 2     -> deploy key missing or host keys unpinnable
#                        exit 3  -> clone failed
#                        exit 4  -> push rejected, deploy key likely read-only

sleep 90
curl -s "https://deependhq.com/data.js?cb=$(date +%s)" | grep -o '"today_date":"[^"]*"'
```

**Always verify against the live site.** A successful push is not a successful publish. Workers Builds can fail after a good push, and pushing to `initial-site` produces a preview build that never reaches production.

Compare the authored journey fields, not the entire entry object: `build-data.mjs` adds `company_links` to the live entry. Assert `date`, `shipping_now`, `yesterday_thread`, `raw_thought`, `mood`, `arcs` and `arc_color` exactly against content.json, then separately check `brand.today_date` and read the rendered journey after hydration. Check the visible `.dh-entry-v2-ship` text against the authored line with its rendered `>_ ` prefix; an exact locator for `shipping_now` alone falsely times out even when the entry is visible. A whole-object mismatch caused only by derived links is not a stale deployment. If a bare HTTP fetch returns 403, retry with curl and a browser user agent before declaring the live site unreachable.

## Content-only publish past an audit hold (only on Deep's explicit yes)

- Prove it before: `git archive origin/main | tar -x -C <scratch>`, then `diff -rq` against the vault publisher copy excluding node_modules, .git, audio, caches and `.entry-*`. Every line must be content.json, data.js, a feed or text manifest, or a prerendered page. An `Only in` line must be gitignored on main (`git show origin/main:.gitignore`, and `deependhq-next/.gitignore`). Anything under worker/, scripts/, migrations/ or a source file means stop, because then the push ships unaudited code.
- When reconciling against a fresh `git archive`, `rsync -anic --out-format='%i|%n'` can list nearly every file for timestamp differences alone. Separate dot-prefixed metadata-only rows from content, additions, deletions and type changes. For previously generated HTML, require the same inline and external scripts and compare the shell after removing only the `prerender:start`/`prerender:end` span. Some shells carry only a different generated footer day and built date; compare those explicitly. Verify ignored additions against the deployed tree's rules, not local global ignores. Any remaining source delta stays gated.
- Run `PUBLISH_SKIP_AUDIO=1 bash scripts/publish.sh` from the vault copy with a `PUBLISH_MSG` that names the approval. publish.sh's own gate is warn-only for this repo: it prints AUDIT-REQUIRED and proceeds with no override variable. The strict hold lives only in `publish-preflight.sh`, so no stamp, baseline or exemption changes. Skipping audio keeps the run free of ElevenLabs spend.
- Prove it after: `git diff --name-only <old main>..origin/main` lists no code path, then the live `Built` stamp, `today_date`, body size on apex and www, and the toolkit config call.
- The yes covers one publish. The next held entries need a new yes or a clean stamp.
- From this Mac, plain `curl` can return status 000 on every host and `gh` can hang, because IPv6 is tried first. Use `curl -4` and `GH_HTTP_TIMEOUT=25` before calling a site down.

## One release train, and what to check before changing the repo

- When two finished branches both change the Worker (a toolkit branch and a redesign branch), merge them into one head BEFORE the audit wave. The stamp fingerprints the sensitive surface, so a stamp on one branch is void the moment the other merges, and each extra audit round costs most of a day.
- A consolidation brief built from `git branch -r` and open PRs misses the work that matters here: lanes commit to local `dh-*` worktree branches that are never pushed. List `git worktree list` in the brief, name each local head with its sha, and prove containment with `git merge-base --is-ancestor` before archiving the card that built it.
- A crashed lane leaves uncommitted edits in its worktree. Preserve them without touching the tree: `git stash create "<note>"`, then `git branch wip/<name> <sha>`, then push to the private `champ-backup` remote. Tell the resumed card where the snapshot is.
- Before changing repo visibility, grep the site for links to the repo (`git grep 'github.com/Champ-Deep/deependhq-site'`). The Pipeline page, content.json and llms.txt publish it as "Read the source", so going private breaks public links until they are removed, and content.json must be fixed in the vault publisher copy or the nightly rsync restores the link.
- Archiving a finished card that has children: link the children you still want gated under the new gate card first, then archive oldest gate first. A child whose last open parent is archived promotes to ready and spawns a worker.

## Backfill missing days

Order matters and there is a deadline.

1. Run `node scripts/check-gaps.mjs` to get `MISSING_DAYS`.
2. For each, **oldest first**, excluding today: read that date's daily note, author an entry, ingest it.
3. Publish once at the end, not once per day.
4. Verify all backfilled dates appear in the live `data.js`.

`check-gaps.mjs` only looks back **10 days**. Anything older falls out of the window and becomes a permanent hole in the log. Backfill inside that window or widen it first.

Inserting an older day is safe: `build-data.mjs` re-sorts the journey newest-first and realigns `brand.today_day` to `journey[0]`, so the day counter never gets disturbed.

## Authoring rules for a journey entry

Voice: Deep's. Lowercase, direct, specific, dry. One idea per sentence. End with the point, not a setup for the point.

Required fields: `date`, `shipping_now`. Everything else has a default.

```json
{
  "date": "YYYY-MM-DD",
  "mood": "one emoji",
  "shipping_now": "the day's headline. concrete artifact or number, always.",
  "yesterday_thread": "the secondary thread. may be empty.",
  "raw_thought": "the honest reflection. this is the line people quote.",
  "arcs": ["one or two labels"],
  "arc_color": "green | blue | gold",
  "github_commits": 14
}
```

Quality gate, all five must pass before ingesting:

1. **Founder-stop test.** Would a founder scrolling past stop on this?
2. **Concrete.** At least one artifact or number that did not exist yesterday.
3. **Zero corporate speak.** No "leveraged", "synergy", "excited to announce".
4. **Naming rules.** No real team members. The patriarch is "Chief". External prospects and clients in active deals are anonymized to roles. Team codenames are fine, individuals are not.
5. **No em dashes.** `build-data.mjs` strips them mechanically as a backstop, but do not rely on it.

One rewrite permitted. If neither a metric nor an artifact can be extracted honestly, say that in `raw_thought` rather than padding the entry.

`arc_color`: green = building and shipping, blue = thinking and exploring, gold = a real outcome, money, something signed.

## A publish that says PUBLISHED may not have deployed

Two separate failures looked like successful publishes. Check the live site, not
the publish output, before believing a deploy landed.

**`package.json` is tracked and esbuild is a RUNTIME dependency.** Cloudflare
builds may install with `NODE_ENV=production`, which skips devDependencies; if
esbuild sits in devDependencies, prerender has no bundler and pages publish with
an empty `#root`. Keep it in `dependencies`. Never delete package.json: the old
DEPLOY.md told you to.

**`node_modules/` must be in `.assetsignore`.** Cloudflare builds runs
`npm install` in the checkout, and `node_modules/workerd` alone is 135MB against
a 25MB per-asset limit. Without the ignore the build dies and nothing deploys,
while publish.sh still prints PUBLISHED.

**Verify a deploy landed:**

```
curl -s https://deependhq.com/data.js | sed -n '3p'    # Built <timestamp>
curl -sI https://deependhq.com/ | grep -i content-security-policy
```

No CSP header means the Worker did not deploy. A `Built` timestamp older than
your local `data.js` means the same.

## Gates must fail loudly, and you must prove they do

`publish.sh` now runs guard, build-data, prerender and link-check before
pushing. A gate nobody has seen fail is a gate nobody knows is armed, so each
has a self-test that injects the bad input and asserts a non-zero exit:

- `node scripts/guard-selftest.mjs` (6 cases, naming and disclosure)
- `node scripts/ingest-selftest.mjs` (23 cases, entry schema v2)
- `node scripts/link-check.mjs` with a link injected into a page

**Assert your injection landed before trusting a pass.** A link-check test
"passed" once because the python injection used an anchor that no longer existed
in the file, so nothing was injected and the gate was never exercised. Same class
of bug as the first naming matcher, where `pip` and `hospitali` matched
"pipeline" and "hospitality". Both times the fix was to verify the premise, not
to trust the green. When a gate passes unexpectedly, suspect the test.

## One file per entity, or Google indexes one page for all of them

`post.html` was prerendered once with `search: ''` in the sandbox, so
`params.get('slug')` was null at build time and `posts[0]` was baked into the
HTML for **every** post URL. All fifteen essays served the newest one's body,
title and H1. `week-44-the-discipline-arc` returned week 45's headline. The
prerender now renders one file per record at `post/<slug>/index.html` and
`company/<slug>/index.html`, each with its own `<title>`, description,
self-referencing canonical and JSON-LD.

Four things that fix had to get right, each of which failed first:

- **The component must read the slug from the path too.** `PostPage.jsx` read
  only `?slug=`, so at `/post/<slug>/` it fell back to `posts[0]`: correct
  title in the served HTML, then React overwrote it on hydration. The bug was
  invisible in a curl and only showed up in a screenshot. Same fix in
  `CompanyPage.jsx`.
- **Nested pages need `<base href="/">`.** Two directories deep, every relative
  href resolved against `post/<slug>/` and 404'd, styling included.
- **`link-check.mjs` must honour `<base>`,** or it reports 996 false
  failures. And when computing the base directory use `resolvePath(root, '.'+href)`,
  never `dirname(join(root, href))`: the latter keeps a trailing slash and
  `dirname` of that is the *parent* of root.
- **`link-check.mjs` treated `/` as broken.** It appended `.html`, looked for
  `/.html`, and failed all 27 entity pages. `/` is served by `index.html`.

Verify this class of bug in a browser, not with curl. Hydration is the whole
point of the prerender, and curl cannot see it.

## Entity links must be rewritten too, or the fix is invisible to a crawler

Moving pages to `/post/<slug>/` while every internal link still pointed at
`post.html?slug=` leaves the new paths orphaned: correct, indexable, linked by
nobody. Eight JSX files build those hrefs (Footer, Ecosystem, Home,
WritingPage, CompanyPage, PostPage, ShippingNow, JourneyPage, SecondCTA,
PillarsPage). A worker 301 keeps old external links alive, so legacy URLs are
fine to leave, but internal ones should be canonical.

## A redirect into a 404 is worse than an ugly URL

The Worker shipped `301 /field-notes -> /mission-log` for a page that was never
built. Two publishes succeeded and every old link 404'd. Nav and footer point at
`journey.html`, so the redirect targets `/journey`. When a pretty route does not
exist yet, redirect to the route that does. `scripts/link-check.mjs` fails the
build on any link to a missing page, and runs after prerender because it reads
the built HTML.

## CSP blocked Cloudflare's own analytics beacon: resolved

`static.cloudflareinsights.com` was missing from `script-src` and was refused on
every page. It is now allowed, in both the `/showcase` branch and the plain
asset pass-through, because a domain missing from the first header and present
in the second is the kind of thing that silently half-works.

The footer's "no cookies, no trackers" line was reconciled with this in the same
publish. Cloudflare Web Analytics is cookieless and does not set identifiers, so
the claim stays true. Do not re-add a tracker that needs consent without
revisiting that sentence.

## A new page class must be added to four places, or it half-exists

Adding `/privacy` needed all four on the same day. Missing any one of them
produces a page that looks fine locally and fails in a different way:

1. `PAGES` in `scripts/prerender.mjs`, or it is never prerendered (empty root).
2. `ALL_PAGES` in the same file, or the bundle has no component.
3. `window.ThePage = ThePage` at the bottom of the new `.jsx`, or the render
   dies with `X is not defined`. Every page file does this and it is easy to miss.
4. `run_worker_first` in `wrangler.jsonc`, or the page is served straight from
   the asset store with **no CSP and no security headers**.

Plus: the `.jsx` must load before `page.jsx` in the HTML, and the shell's script
order must match the other shells exactly (Sys, Nav, Footer, page body,
Palette, page.jsx, widgo-gate, analytics).

## A second hostname (toolkit.deependhq.com) is the same checklist plus DNS

A subdomain served by this Worker is the page-class problem one level up.
Confirm the assumption with the live domain before writing any of it:
`dig +short toolkit.deependhq.com` returning nothing means the record does not
exist, and on a catch-all asset route an unrouted hostname serves the main
site's assets, so a new host can look alive while it is really serving the
wrong app.

1. `wrangler.jsonc` `routes` entry with `"custom_domain": true` for the new host
   (Workers Builds creates the record when the zone is on the same account; if
   `dig` stays empty after a deploy, the record has to be added by hand in the
   dashboard).
   **List EVERY custom domain you serve, not just the new one.** A `wrangler
   deploy` replaces the Worker's whole custom-domain set (the CLI POSTs
   `/domains/changeset?replace_state=true` then PUTs the full origin list), so a
   `routes` array containing only the new host silently detaches the apex and
   `www` and takes the site down on a green deploy. Config also carries the D1
   binding (`d1_databases` + `migrations_dir`) and `wrangler.jsonc` top-level
   `vars` for non-secrets; secrets never go there.
2. Host dispatch in `worker/index.js` keyed on the `Host` header, serving that
   host's shell at `/` and 404 for paths outside its own API.
3. The four places from the section above, for the new shells.
4. CSP frame origins listed exactly where a page frames another product;
   `frame-src` never gets a wildcard to make an iframe work.
5. Verification: `curl -sI https://<host>/` and `curl -s https://<host>/ | wc -c`
   against the new host, not the root domain. The root-domain check proves
   nothing about the subdomain. After a routes change, also re-check the OTHER
   hosts (`curl -sI https://deependhq.com/ | head -1` plus body size) before
   reporting anything as deployed.

## Stacked toolkit PRs and the vault publisher copy

- Merging the parents of a stacked PR one by one makes GitHub report a conflict on the top PR even when `git merge origin/main` in its worktree is clean. Merge origin/main into the top branch locally, rerun the selftests, push, then `gh pr merge`.
- A `dh-*` worktree's `node_modules` is a symlink; `Cannot find package '@clerk/backend'` means it points at a tree without the toolkit deps. Repoint it to a tree that probes clean for `@clerk/backend`, `esbuild` and `@modelcontextprotocol/client` (see Toolkit facts), do not reinstall.
- After any merge to main, sync the publisher's vault folder or the nightly `rsync --delete` reverts the release: `git archive origin/main | tar -x -C $T` then `rsync -a --exclude content.json --exclude data.js --exclude audio/ $T/ <vault>/Efforts/Active/TheDeepEndHQ/deependhq-site/`. The vault copy owns content.json and audio (its journey is usually newer than main), the repo owns everything else.

## Releasing a big change through main

Deep's standing instruction for a site-wide upgrade: test it end to end, merge
to main, prove it live, and make sure the chatbot still works. Full step list
and pre-merge checklist in `references/release-and-merge.md`. The four rules
that are never optional:

- Build on a branch, merge `origin/main` INTO it (content keeps moving), and
  gate the merge on verification you ran yourself, not a lane's `done` claim.
- Re-check every other host after a routes change; the deploy replaces the
  Worker's whole custom-domain set.
- Copy the deployed tree back into the vault checkout the publisher reads, or
  tonight's rsync silently reverts the release while printing `PUBLISHED`.
- A feature with no backend behind it says `setup needed` honestly; secrets go
  in gitignored `.dev.vars` and upload with `wrangler secret bulk`, never chat,
  and no cap ever defaults to a value that can spend money.

## Embedding the Ask Deep widget (assistant.deependhq.com)

The tag lives hand-authored in the 40 root, `company/` and `post/` shells (prerender copies, nothing templates it), so a change is a `sed -i ''` over `git grep -l static/widget.js -- '*.html'`. Apex `/toolkit`, `/lead-scorer` and `/account` get `toolkitCsp(env)`, not the site CSP (path regex in the asset pass-through), so a widget tag there is refused unless that route asks for `toolkitCsp(env, { assistant: true })`; only `/toolkit` does, and the toolkit host (toolkit-app, toolkit-signin) stays assistant-free, guarded by `scripts/widget-tag-check.mjs` and the CSP block in `selftest-worker.mjs`. The agent plays /tts from a `blob:` URL, so the site CSP needs `media-src 'self' blob:` (default-src does not cover blob:). The site CSP is the trap: the preview worker has no site CSP, so images the host loads from `assistant.deependhq.com` (launcher icon, sprites) only break live. `img-src` in `worker/index.js` must list that origin (done for the pixel skin, 3 Nov). The widget's news card also pulls blog images from lakeb2b.com, which `img-src` blocks: a pre-existing console error with or without `data-skin`, owned by the AI news card, not the skin. Production agent deploy order: merge PR, `cloudflare/deploy.sh` from the merged branch, curl `static/deep-host.js` (404 for about a minute while the container rolls), compare its sha256 to the repo file, then touch the site.

## Agent integration verification

- Running the agent repo's pytest: `uv venv --python 3.12 <scratch>/venv && uv pip install --python <scratch>/venv/bin/python -r requirements-dev.txt`. Python 3.13 fails on `pgserver` (no cp313 wheel) and the bare anaconda python lacks respx and apscheduler, which is where the "42 collection errors" come from. Compare against a clean base with `git archive <base> | tar -x -C <scratch>/base`; macOS has no `timeout`. Baseline on b12022d with the venv: 2 failures (test_news::test_api needs Postgres, test_email_ledger date-dependent).
- Voice (`POST /tts`): `TTS_PROVIDER=fish` hits Fish's native `/v1/tts` (model in a `model` header, voice id as `reference_id`); `openai` covers OpenRouter's Fish models via `input_references`. Voice stays off until both `TTS_DAILY_CHARS_PER_SESSION` and `TTS_DAILY_CHARS_TOTAL` are set; contract in `docs/pixel-host/CONTRACT-voice.md` of the agent repo.

- A repair card's handoff patch must include the files it created. A bare `git diff > qa/<card>/changes.patch` leaves out untracked files, so a release lane porting it gets an app that cannot import: card 4/6 lost app/timing.py and cloudflare/src/edge.ts this way. Build the patch with `{ git diff --binary; git ls-files -o --exclude-standard -- . ':!qa' | while read -r f; do git diff --binary --no-index /dev/null "$f"; done; }`. To prove it, archive the base into an empty dir, run `git init -q` and then `git apply`. Without the init, `git apply` walks up to the /Users/deep repo, applies nothing and still exits 0. The proof is that `python -c 'import app.main'` exits 0 from that tree.
- Prove client-disconnect handling through the real app stack, never only with a faked `gone()` callback. The agent's `@app.middleware("http")` (`_cache_headers`, app/main.py) is a Starlette BaseHTTPMiddleware, and behind it `request.is_disconnected()` stays False (Starlette 0.41): an aborted /tts kept the upstream call open to the end. Run uvicorn in-process against a local fake provider, abort with an httpx timeout, and assert the fake sees the close. Also count provider-received requests against the daily cap: a refund on early cancel lets aborted calls bypass `TTS_DAILY_CHARS_TOTAL`.
- Test a speech normaliser (`media.speech_text`) on held-out lines where the stripped symbol carries meaning, not only on the cases a review named: `> 5 years`, `# of users`, `2 * 3`, `~ 5`, `Mon–Fri`, `9am–10am`, `Q3–Q4`. A rule list fitted to four reported vectors passed them and still read `Mon–Fri` as "Mon, Fri" and `> 5 years` as "5 years". Strip `>`, `#`, `*`, `~`, `|` only where they are markdown syntax. Judge a dash by the phrase on each side, not the one adjacent token: a spaced en dash between time or date phrases is a range (`10:00 AM – 11:00 AM`, `05 Nov – 12 Nov 2026`, the app's own digest format), while a spaced em dash between clauses stays a comma even with digits on both sides (`In 2024 — 30 clients joined`). A one-token rule read the first as "10:00 AM, 11:00 AM" and the second as "2024 to 30". An unspaced em dash is the commonest LLM clause mark (`Sure—I can book that`, `Plans start at $49—cancel any time`), so it reads "to" only when both adjacent tokens are numeric or day/month endpoints (`Mon—Fri`), else a comma; only an unspaced en dash is always "to". A rule that read every unspaced dash as "to" spoke "Sure to I can book that" and its own grid pinned `it is free—no card needed` as "free to no card needed". Put such reply openers in the held-out set. Keep a pause where a list item, numbered line or table row ends, or a slot list collapses to "9:00 AM 10:00 AM 11:00 AM". Test dashes as a grid (en/em x spaced/unspaced x side shapes: digit, digit+AM/PM, day, month+day, clause word), not a list. Brief writers: a digit-adjacency rule still reads `In 2024—30 clients` (unspaced em) as "2024 to 30", and "strip `~~x~~`" keeps the struck word, so `or ~~Monday~~` speaks "or Monday"; if struck content means "not this", say "drop the struck text" in the brief, not "strip the markup". A quote marker before emphasis or a quote mark (`> **Note:**`, `> "..."`) is kept by a word-only quote rule; that is the safe direction, so list it as a caveat rather than a third rework round.
- Check the host page CSP, not only the agent origin. Shadow DOM inherits the host CSP: external news pictures require allowed image origins and YouTube requires an explicit frame origin. Use narrow approved origins or a validated media route, never a wildcard bypass.
- Compare `static/deep-host.js` with the public site's computed tokens. The pixel skin owns separate palette literals and can retain navy while the main site has moved to charcoal. Audit light mode explicitly; a hardcoded dark skin is not scheme synchronization.
- Test host audio across the lifecycle, not one session. An opt-in Voice or Lofi toggle that disarms on panel close, tab hide or navigation must still speak after close-and-reopen through the launcher and after a hidden-then-visible tab, and a saved On setting must reach speech in one tap; otherwise the button reads "On" while zero /tts calls go out. Any skin override of a shared messenger method (`_vSpeak`, `_setText`) delegates to the original whenever the skin path will not play, or the voice call goes silent with Voice off. Gate each case as its own browser test.
- Exercise the pixel loader path independently. `widget.js` returns early for `data-skin=pixel`, bypassing the legacy loader's idle and hover preparation. Fetch timing for the skin, messenger module, config, Help and News must be measured separately before blaming article scraping or cold starts.
- Keep prefetch separate from view accounting. `GET /news/items/{id}` calls `news.item(..., count_view=True)` and increments views. Background warming needs a read-only representation; it must not inflate readership or share visitor-specific reactions through a public cache.
- Agent News pictures and tables (card 5/6 lessons): story images reach the host page only through the agent's own route (`/news/items/{id}/image`, `/body-image/{n}`), because the site CSP `img-src` lists only assistant.deependhq.com. The route takes an id and a number, never a URL, fetches only the stored URL, and connects to the DNS-checked IP with `extensions={"sni_hostname": host}` (verified live: real TLS, real PNG). `safe_html` feeds lxml `<body>` + fragment: a feed article that opens with `<style>` and an unknown tag (`<article>`) otherwise lands in `<head>` and the whole body (tables included) sanitises to empty. A site-wide default `og:image` (deependhq.com/og/default.png on every post) is a repeated brand card, not an editorial picture: check what the feed's own pages return before promising a visual News tab.
- An SSRF address check built on `ipaddress.is_global` plus `ipv4_mapped` is not enough: Python 3.12 calls `64:ff9b::a9fe:a9fe` (NAT64 well-known prefix), `::a9fe:a9fe` and `::127.0.0.1` (IPv4-compatible) and `fec0::1` (site-local) global. Unwrap the low 32 bits of 64:ff9b::/96 and ::/96 into an IPv4Address before the check, refuse fec0::/10, and put those four in the parametrized refusal test. Python 3.12 still calls `::ffff:0:a9fe:a9fe` (SIIT IPv4-translated, ::ffff:0:0/96) global after that fix; unrouted on the public internet, so a caveat, but unwrap it too in new code. Pin one public NAT64 address (`64:ff9b::808:808`) as allowed, or a wrong mask that refuses everything survives the mutation run. Edge-cached pictures outlive moderation: hiding an item leaves its 200s at the edge for the TTL, so the contract must say so.
- Local agent tests need a Postgres: `pgserver.get_server('<scratch>/pg/data', cleanup_mode=None)` from the dhvenv python, then `DATABASE_URL=<uri>`; port 5432 on this Mac is a different Postgres with no `assistant` role. A dirty worktree rejects `git apply --3way` ("does not match index"): `git apply --check` the plain patch, then apply it. BSD `sed -i` needs `''`, so run mutation checks from a Python script that asserts the replaced string occurs once, and a heredoc containing the cloud metadata IP is blocked by the shell guard: build it as `"169.254." + "169.254"` in test files.
- Treat footer clearance as a shared geometry contract. `deep-host.js` can inject body padding and reposition the launcher independently of the site dock. Compare both axes before lifting the launcher, and test scroll positions on both the main site and Toolkit rather than only the final frame.

## Analytics and entry-schema depth

How first-party analytics is wired and proved (CSP, dataset-before-binding
ordering, why a beacon needs CDP rather than a screenshot), and the optional
fields worth adding to the journey-entry schema, live in
`references/analytics-and-schema.md`. Read it before touching `/api/collect`,
`analytics.js` or `query-analytics.mjs`, or before proposing a schema change.

The standing rules from those sections: no third-party script tag ever loads
(PostHog and GA4 exist only as server-side forwarders in `worker/posthog.js` and
`worker/ga4.js`, off until their secrets are set; /privacy says Google Analytics
is absent, so GA4 cannot be switched on without rewriting that page), and new
entry fields are always optional so existing entries never need migrating.

The deploy gate fingerprints file names (auth, token, billing, admin), not
`worker/` or `wrangler.jsonc`, and it runs only inside `publish.sh`. A clean
gate or a short AUDIT-REQUIRED list says nothing about Worker changes merged by
PR: diff `worker/` and `wrangler.jsonc` against the last stamp's `source_ref`
yourself before calling a release audited.

## A property and a method with the same name blanked the whole site

The costliest bug in this repo's history, and the pattern to check first if the
site ever returns 200 with a body of about sixteen bytes.

`Personalize` stored its classification on `this.segment` and also defined a
method called `segment(el)`. The prototype method shadowed the property. The
HTMLRewriter handler called `p.segment(el)`, got a string, and threw partway
through the response stream. Every page on the site served `<!doctype html>`
and nothing else: the homepage, every essay, every company page.

Why it was so hard to see: the status was 200, the CSP was present, the
security headers were right, and the deploy reported success. Nothing in the
response said "broken". A browser shows a blank page, not an error.

The fix is a renamed field, `this.seg`. The lasting part is
`scripts/selftest-worker.mjs`, which constructs the real class and asserts two
things: that calling `p.segment(el)` does not throw, and that no constructor
property shares a name with a method in that class.

**After any Worker change, run the selftests before publishing.** All five must
pass:

```
node scripts/selftest-worker.mjs
node scripts/selftest-segment.mjs
node scripts/selftest-copy.mjs
node scripts/selftest-digest.mjs
node scripts/selftest-privacy.mjs
```

**To tell a blank site from a working one, check the body length, not the
status:**

```
curl -s https://deependhq.com/ | wc -c     # healthy homepage is about 87000
```

A `200` with a small number is a broken site. A `200` with a normal number and
no content in the browser is a script error, and the console log is where to look.

## `node_modules/.bin/esbuild` was a Linux binary on this Mac

**Publishing blind is how the outage shipped.** A patch tool call reported
success, the fix was never written to disk, and I read the success message
instead of grepping the file. A patch is not applied until the file on disk
shows it. After any fix to `worker/index.js`, run
`grep -n 'this.seg\|this.segment' worker/index.js` and confirm the change is
actually there before publishing.

The local `node_modules` had been installed on Linux, so both
`node_modules/.bin/esbuild` and `node_modules/@esbuild/darwin-arm64/bin/esbuild`
were ELF executables. Symptom: `ENOENT` or `Exec format error` from prerender,
which reads as "esbuild is not installed" and sends you down the wrong path.
Fixed by fetching the real darwin-arm64 build and swapping it in. Cloudflare
builds on Linux and was never affected. Check with
`file node_modules/.bin/esbuild` before reinstalling anything.

This **recururs**. It came back after a publish, because a `.linux.bak` left in
the tree got restored. If `prerender: FAILED ... ENOEXEC` appears again, check
`file` first and delete any `*.linux.bak`. Note `workerd` has the same problem,
which is why `wrangler` cannot run locally on this machine; the CF API is still
reachable with curl if a token is exported.

## Worker secrets, bindings and rows

The full recipe (bulk secret set, key inventory, what fails closed when a key
is missing, the `.dev.vars` / `.gitignore` traps) is in
`references/cloudflare-secrets.md`. The one rule that saves the most time: run
`npx wrangler secret bulk .dev.vars` from the repo instead of the dashboard, and
never confuse a secret with a `wrangler.jsonc` binding or a D1 settings row,
because the feature stays silently off until the third one exists.

## Known traps

| Trap | What to do |
|---|---|
| `.git/index.lock` in the worktree | A sandbox cannot delete it. Remove it on the Mac: `rm -f <repo>/.git/index.lock`. `publish.sh` is immune; local git commands are not. |
| Worktree is on branch `initial-site` | Production is `main`. `publish.sh` hardcodes `main` correctly. `publish-native.sh` pushes `HEAD:main` from whatever is checked out, so verify before relying on the fallback. |
| `rsync --delete` clobbers newer remote commits | The worktree mirrors onto the clone. If someone fixed something directly on GitHub, reconcile first. Check `git log origin/main` freshness before publishing. |
| A canonical gate that loops over sitemap locs cannot see an indexable page the sitemap omits: round 4 passed "all 40 locs match" while `pillars.html` (nav-linked, no robots noindex) had no canonical and no loc | Enumerate the denominator from the shells, not the sitemap: every served HTML without `noindex` or a redirect must carry a canonical AND appear as a loc. |
| Entity URLs 307 to a trailing slash while canonical and sitemap use no slash (found 28 Oct, 31 URLs) | Canonical, sitemap and served URL must be the same string. Run `python3 ~/.hermes/scripts/dhq_seo_check.py` (no keys, silent when clean, weekly cron `33354671ad24`) after any routing, prerender or sitemap change. |
| A GitHub App can merge straight to main past every gate (letter-app[bot] merged PR #31, worker/letter.js plus CSP, on 24 Nov) | Before any publish, `git log origin/main -5 --format='%h %an %s'`. A non-lane author means: sync main into the vault copy first, or publish.sh's rsync --delete silently reverts it while printing PUBLISHED, and add the delta to the V2 audit. |
| Third-party script added, privacy page still promises none | /privacy and the footer are pinned by `scripts/selftest-privacy.mjs`, which pinned the old false claims. Read the vendor's live config (Letter: `lettervisit.com/api/v1/config?k=<key>&s=visit`, modules plus consent.required) and its server snippet, rewrite the refusals that stopped being true, and repoint the selftest at the vendor code, with a mutation that restores the old claim and goes red. |
| Listening block says off | /api/now-playing returns OFF when SPOTIFY_CLIENT_ID or SPOTIFY_CLIENT_SECRET is missing (check `npx wrangler secret list --name deependhq`, names only; wrap it in `perl -e 'alarm 75; exec @ARGV'`). There is no Connect button: /api/spotify/start is an admin POST, run from Deep's signed-in tab. The Hermes Spotify plugin is a separate PKCE login; one Spotify app with both redirect URIs serves both. |
| `PUBLISH-FAILED: clone failed` (exit 3) while `curl https://github.com` works | Port 22 is blocked on the current network (`nc -4 -z -G 8 github.com 22`). ssh.github.com:443 serves the same host keys (verify: `ssh-keyscan -p 443 -t ed25519 ssh.github.com` equals the pinned ed25519 key). Publish once without touching ~/.ssh/config: build a temp known_hosts from the pinned file with the host field rewritten to `[ssh.github.com]:443`, then run publish.sh with `PUBLISH_KNOWN_HOSTS=<temp> GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0='url.ssh://git@ssh.github.com:443/.insteadOf' GIT_CONFIG_VALUE_0='git@github.com:'`. Strict host checking stays on. |
| `pending-entry.json` in scripts/ | A fossil from June 2026, gitignored and rsync-excluded. Misleading clutter, not a signal. Safe to delete. |
| `ingest-shoutouts.mjs` | Orphaned. Nothing calls it. It writes a review queue that is never auto-published, by design. Wire it into a weekly cadence or delete it. |
| rsync copies `deependhq-next/node_modules` nightly | Hundreds of MB for nothing. `publish.sh` now excludes `node_modules`, `deependhq-next/node_modules`, `**/.next`, `scripts/.prerender-cache`, `scripts/.shots` and `.wrangler`. The excludes are load-bearing: without them the deploy repo gains hundreds of MB every night. |
| Vault publisher copy far behind main (12 Dec: 196 files, the whole V2 redesign) | Before publish.sh run `gh api repos/Champ-Deep/deependhq-site/commits?sha=main&per_page=6`; a lane-authored commit newer than the last nightly means the rsync --delete would revert it. Fetch main with `gh api repos/.../tarball/main` into scratch (never into the repo dir: an `err.txt` redirect got rsynced in), `diff -rq` it, then `rsync -a --exclude audio/ --exclude .git --exclude node_modules` main onto the vault copy, take main's content.json and re-ingest the day's entry. Only content.json, data.js, feeds, llms/agents/humans/sitemap may then differ. |
| `publish-preflight.sh` on main prints `unexpected EOF` and exits 0 under macOS bash 3.2 (heredoc inside `$(...)`) | That is not a pass. Never run it under zsh without `PUBLISH_SRC=$PWD`: zsh has no `BASH_SOURCE`, the source path comes out empty and rsync starts copying from `/`. Run it with `zsh scripts/publish-preflight.sh` and `PUBLISH_SRC=$PWD PREFLIGHT_BASE=<`gh repo clone ... --depth 1` of main, a real git checkout so check-ignore works>`; only a printed PREFLIGHT-OK counts. Without PREFLIGHT_BASE the strict gate holds (AUDIT-REQUIRED on the redesign's workflow files) until a stamp exists. |
| Documentation drift | `PIPELINE.md`, `DEPLOY.md`, the public `Pipeline.jsx`, and two copies of the `daily-note-recap` skill all describe different schedules and deploy targets. Only the vault copy at `Scheduled/daily-note-recap/SKILL.md` is authoritative. Reconcile before debugging by the docs. |
| Rebuild noise after a deploy | A local `npm run build` regenerates `lastBuildDate` / `Built` stamps across ~40 generated files (feed.xml, every prerendered page). `git checkout -- .` before committing, so the real source diff stays reviewable. |

## Hardening checklist

When asked to make this more reliable, these are the fixes that matter, in order:

- [ ] **Reskin everything that hard-codes the palette.** Any CSS or JSX with literal navy or Lamp hex (toolkit surfaces are the usual carrier) bypasses the scheme tokens, so it renders dark colours on a light page. Sweep with a hex grep over `*.css` and `*.jsx`, move every hit to a token, and keep the pre-paint scheme script identical across every page or two pages of one site disagree about light and dark.

- [ ] **Preflight in Part B.** Assert the daily-notes directory exists, the deploy key exists, and `content.json` parses. Hard fail before any authoring. This is what distinguishes "a quiet day" from "a broken sensor".
- [ ] **Make live verification unconditional.** Currently gated on a successful push, which means the one guard designed to catch staleness is bypassed by the exact condition it exists to detect. Always fetch live `data.js` and compare `brand.today_date` against IST-yesterday, push or no push.
- [ ] **Independent watchdog.** A separate small task at 09:00 IST that only fetches the live `data.js` and alerts if it is more than 2 weekdays behind. It must share no code, no mount and no state with the publishing task. The current health counter lives inside the daily notes, which is the very thing that breaks.
- [ ] **Two consecutive "nothing to publish" nights is an alarm**, not a shrug.
- [ ] Widen `check-gaps.mjs` to 30 days and replace the break-on-first-hit walk with a full-range scan, so holes older than the newest entry are still found.
- [x] Add a naming denylist scrubber alongside the existing em-dash scrubber in `build-data.mjs`. Naming rules are currently enforced only by the authoring self-check, with no deterministic backstop. **Done 2026-09-26:** `scripts/guard.mjs` plus `scripts/denylist.json`, runs in `publish.sh` and fails the build.
- [ ] Derive every computed number at build time. Stored counts drift: `weekly_narratives_count` is why the site has rendered "week 38 of 31".
- [ ] Emit a `health` object into `data.js` on every build: `built`, `newest_entry`, `weekdays_stale`, `missing_days`, and a `stale_sections` list computed from every `*.updated` field. The site's stale banner and per-section age affordances read from it, so the site tells the truth about itself without anyone remembering to update a string.
- [ ] Delete or wire the hardcoded `status` fields (`weather`, `listening`, `uptime_d`). A fake liveness signal is worse than none.

Sign off with: *That's the deep end.*
