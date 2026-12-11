---
name: parallel-agent-lanes
description: Use when running parallel agent lanes across repos.
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [macos, linux]
metadata:
  hermes:
    tags: [orchestration, parallel, lanes, tmux, multi-repo, planning, agents]
    category: autonomous-ai-agents
    related_skills: [sprint-mode, stalled-repo-rescue, github-portfolio-audit]
---

# Parallel agent lanes

Use a bounded window of capacity (a free tier, a credit balance, an overnight, a
"2 days") to advance several repos at once, where the human reviews only short
reports instead of transcripts.

When the user asks what to run, the deliverable is a lane plan plus paste-ready
prompts plus a launcher, and running them is their call. When they explicitly ask
you to run the work, dispatch the lanes yourself, and still write the prompts and
the report contract down as files so the next session does not rebuild them.

## 1. Measure the ceiling before planning against it

The request almost always arrives framed as "I have X of Y left, help me use it."
The premise is frequently wrong, and planning around it wastes the whole window.

Before building anything, establish four facts:

1. **Price**, from the platform's structured catalog entry, not from memory or a
   docs page. Per-token, per-second, and per-request units differ and decide
   viability.
2. **Concurrency headroom.** Fire a burst at the parallelism you intend to use and
   count non-2xx responses. Zero rejections means parallelism is not the
   constraint; stop worrying about it.
3. **Real cost attribution.** Read the account's usage counter, make one controlled
   call of known size, read it again, compare the delta. Then find what actually
   consumes the budget. In a fanout architecture the primary model is often free
   while reference, auxiliary, vision, or summarizer models do the spending.
4. **What the allowance counter does under load.** If a documented per-day counter
   does not move across a burst, that counter is not the gate for this workload.

For a window billed to a coding subscription, read that platform's own counter directly instead of estimating: `hermes usage --provider anthropic --json` returns `used_percent` and `resets_at`, and every other provider exposes its counter the same way. Re-read it after each wave, because lanes land in between, and schedule the heaviest wave to finish before `resets_at`.

Then state the finding **before** the plan, in a short table of measured values.
If the named scarce resource turns out not to be scarce, say so plainly and
re-optimise for whatever is actually binding. Review bandwidth is usually the real
ceiling.

Never report a config lever as working unless you verified its effect at runtime.
A config reader that prints a "key not recognised" warning is reading a file, not
the running system. Verify by observing behaviour across a call, and if you could
not verify it, label it unverified rather than dropping the caveat.

## 2. Select lanes on one test

**Is there finished work that is one push away from existing?**

Not "what is interesting to build." Anything needing a product, copy, or design
decision from the user is not a lane. Prefer work that is already committed,
already tested, already drafted, and merely unpushed.

Look specifically for:

- a branch with commits, a clean tree, and no remote counterpart. **That is the
  highest-value item in most audits and it is usually one command.** Say so at the
  top of the plan.
- a secret sitting untracked and unignored. Always goes first in its lane,
  regardless of the lane's other work, because it is one careless command away
  from permanent.
- a repo with tests but no CI on the default branch.
- a repo nobody has opened in months, where "does it still run" is the deliverable
  and a failure is a legitimate finding.

One lane per repo. Lanes never touch each other's repo. State that constraint in
each prompt. The same rule covers output directories: two lanes writing into one
collide on filenames and shared assets, so partition the path in the prompt (one
lane owns `<dir>/<topic>/`, the other owns `<dir>/` everywhere except `<topic>/`)
and name the files each lane may never touch. For code lanes, isolation means a worktree, not the main checkout: `git worktree add <scratch>/<lane> -b <branch> <base>` off the default branch, so two lanes cannot stage each other's files, and run `npm install` (or the repo's install) inside each worktree at creation time so a lane never starts by fighting a cold dependency tree. When two lanes fork the SAME base
branch into two worktrees, worktree isolation does not prevent a merge conflict in
files both lanes legitimately edit: put each lane's touched-file list into BOTH
prompts and instruct each to keep its edits in those files only, so the merges
reconcile without hand-resolution. Declare in your own report that conflicts in a
shared stylesheet or registry file are expected, name the file, and say you will
resolve them by hand when merging, so a future session does not treat them as lane
failure. Give each lane a disjoint runtime too: its own port, its own copied
database or output dir, its own build output. Lane tests commonly hit a loopback
port another app already owns, so pass the machine's LAN address
(`ipconfig getifaddr en0`) as the URL to drive and tell the lane to re-derive it
rather than assume it. Reuse one dependency tree across worktrees by symlinking
`node_modules` from the main checkout into each worktree at creation instead of
letting every lane run a cold install. And write the shared contract (token tables,
build commands, allowed dependencies, done criteria) as a committed file on the
base branch before dispatching: five lanes inventing their own values is what
happens when the contract lives in prompts, and prompts do not merge.

## 3. Optimise for review cost, not token efficiency

The plan's purpose is to be approved, not to be thorough. Every lane ends in a
fixed-format short report, and the whole plan is sized so total human time is about
one hour per block.

- Fix the report line count per lane and specify the fields. Approximation by
  reading a transcript does not happen when the transcript never gets read.
- Specify the classification, not just the outcome. A lane investigating reported
  issues returns every item as REAL BUG / NOT A BUG / NEEDS DECISION with a file:line
  or command behind it, plus explicit `not verified` and `decisions needed` fields.
  "Fixed" with no classification hides the items nobody fixed. When dispatching
  through `delegate_task`, pass that contract as `output_schema` so summaries
  arrive structured.
- Put the entire user-facing timeline in the plan: when to launch, when to stop
  reading, when to review, when to merge.
- Say plainly what happens if the user finds themselves reading a transcript during
  a block. The lane prompt is wrong, not their discipline.
- Deliver plan, measurements, prompts, and launcher as separate files with `MEDIA:`
  absolute paths. A long plan pasted into chat is unreadable and unversioned.

## 4. Per-lane repo hazards worth checking first

Each of these has cost real time and each generalises:

- **A directory with no `.git` nested under a repo.** Git resolves upward, so
  `git add -A` from inside it stages the parent tree. Confirm with
  `git rev-parse --show-toplevel` before letting any agent write there. If the
  parent is a home directory with no remote and zero commits, the blast radius is
  everything.
- **A publish path with no gate.** A script that clones, rsyncs, commits, and
  pushes straight to the default branch means any edit reaches production with no
  PR and no review. Scope that lane to additive work only, and tell the lane not
  to run the publish script.
- **Untracked credential backups versus ignore patterns.** Patterns like `.env`,
  `.env.*.local`, `.env.production` all miss `.env.something.bak`. Enumerate the
  real files on disk and run `git check-ignore -v` on each. Never print a value:
  extract key names only, and say so in the prompt.
- **A documented schedule with no registered scheduler.** If a job is described in
  a README as running nightly, look in crontab, LaunchAgents, the agent's own cron
  store, and process managers. If nothing schedules it but the timestamps show it
  firing, the honest finding is that an interactive session did it, which means it
  has no owner and no guarantee.
- **A stale duplicate clone.** Two checkouts of one remote on different branches,
  one behind, is a confusion waiting to happen. Name both paths in the plan.

## 5. Prompt anatomy

See `references/lane-prompt-anatomy.md` for the full template and the reasoning.

Non-negotiable, and carried in **every** lane prompt so the user never repeats
them:

1. No em dashes, no en dashes, in any file or any report. Tell the lane to verify
   with a script over the changed files, never grep, and hold yourself to the same
   rule in your own deliverables.
2. Never merge to the default branch. Branch and PR only. No force-push.
3. Never print, commit, or report a credential value. Names only.
4. Real verification only. Paste the command and its output. "Should work" is not a
   result.
5. Delete no branch until containment is proven by command output.
6. Touch only the repo you were told to touch.
7. If a step needs a decision that is not in the prompt, stop and report it. Do not
   invent a product decision unattended.
8. Per-branch merits verdict before any cleanup recommendation.

For a lane whose output another lane (or your own code) must IMPORT, the integration
contract is part of the prompt, not something to discover later: exact export names,
exact option/field ids, the entry file path, and the command that proves it runs
("must pass `node test/x.test.js`"). A lane that decides its own API returns
something that cannot be wired in without renegotiating it, and the screenshot it
took proves pixels, not the interface. Verify the returned artifact yourself before
building on it.

## 6. Launch

In Hermes, dispatch through `delegate_task`: one task object per lane, carrying the
whole prompt (children share no context with you), a fixed-format `output_schema`,
and the isolation rules. Results arrive as separate messages per lane, the live
transcript path lets you watch a lane without polling, and `action: stop` kills one
that has drifted. Keep plan, prompts and report contract as files either way.

For lanes that need a real shell, a server left running, or work that must outlive
the session: `tmux new-session -d -s <lane> -c <worktree>` to start,
`tmux capture-pane -p -t <lane>` to inspect, `tmux kill-session -t <lane>` to tear down. Prefer `delegate_task` unless the work genuinely needs a persistent shell.

**Multi-line prompts must go through a tmux buffer, not `send-keys`.** `send-keys`
interprets every newline as a submit, so a markdown prompt arrives as a dozen
fragmented turns. Use `load-buffer` then `paste-buffer -d`, then a single Enter.
Verify the paste path once against a throwaway session by diffing the delivered
file against the source.

Verify the agent's working directory before committing to a long run. Prompts
should open with an explicit `cd` to a shell-safe path, because a directory flag
is not guaranteed to change the working directory the agent's shell commands run
in. Where a real path contains characters that break shell quoting, create
symlinks with safe names and make every prompt use those.

Report plainly what you did not run, what you could not verify, and what remains
the user's decision. Silence reads as completion.

**Wire the integration before any lane starts.** When lanes run in sequence and then combine, create the downstream integration task at dispatch time as a kanban card with `parents: [<last lane id>]`, chaining intermediate lanes the same way. It promotes and dispatches the moment its parents complete, so finishing does not depend on the human typing "continue" while the session idles, and each lane can be told in a card comment what the next card expects. A plan whose final integration step lives only in chat is a step that stalls.

### Headless lanes billed to a subscription

When the window to burn is a coding subscription rather than per-token API credit,
run the lane as a headless process instead of `delegate_task` or a card:
`delegate_task` children take whatever `delegation:` names, and a card sits behind
the dispatcher's per-profile cap and the quota guard's admission before it ever
runs, so neither spends the named window. A headless `claude -p --model <m>` lane
per repo bills the subscription directly, runs N repos at once, and needs no API key.

A `delegate_task` child running a cheap model moves a subscription counter by almost nothing, so a request to *use* a subscription allowance is served by these headless lanes, never by delegates; say which lane spends which budget in your plan.

**A budget handed over with "keep going" authorises successive waves, not one launch.** The user names a ceiling (a percentage, a time window) and expects the factory to keep dispatching until it is spent or the counter resets, deciding from prior context instead of asking between waves. What still reaches him every time: drafts only, no merge, no deploy, no closure of a source PR, and one decision card for anything irreversible.

1. One worktree per lane off the base: `git worktree add <scratch>/<lane> -b <branch> origin/<base>`.
2. Write the always-on rules once, as `<scratch>/guard.md`: no en or em dashes in
   any output, never merge, never push the default branch, no force-push, no branch
   deletes, no deploy, no secret or DNS command, never print a credential, evidence
   only (every claim backed by a command whose output you paste), write your report
   to a named file. The launcher cats it into every prompt. Rules copied into N
   prompt files get edited in N places and drift apart.
3. One prompt file per lane (`<lane>.prompt.md`) and one runner (`run.sh <lane>`)
   that `cd`s into that worktree, concatenates guard + prompt, runs
   `claude -p "$PROMPT" --model <m> --permission-mode bypassPermissions --disallowedTools 'Bash(gh pr merge:*)' 'Bash(git push origin main:*)' ... --output-format json > <lane>.out.json`,
   and is launched with `terminal(background=True, notify=True)` so completion reports itself. Multi-line prompts go through the script, never through a shell argument: quoting a 2 KB markdown brief on one line is how it gets mangled. Give the runner an optional second argument for the worktree directory (`run.sh <prompt-name> <worktree-dir>`) so a follow-up prompt can reuse an existing lane's worktree without renaming either file, and keep the launcher's own stdout in `<lane>.run.log` beside the JSON, so an exec failure is distinguishable from a lane still writing.
4. Liveness: print mode writes its JSON only at exit, so a zero-byte
   `<lane>.out.json` beside `pgrep -f 'claude -p' | wc -l` equal to the lane count
   is a healthy run, not a hang. Judge progress by commits and files in the worktree.
5. Each lane writes `<lane>-REPORT.md` with the exact commands and their pass
   counts, plus what it deliberately did not do. Re-verify every external handle
   (`gh pr view --json state`) yourself before relaying it.
6. When the lane is fixing a live file that a cron is currently running, it works
on a copy: copy into the scratch dir, patch the copy, emit a `diff -u` patch and
the one command that applies it. Nothing the lane touches is live until you apply
the patch.
7. **A lane blocked on money or an auth path it was not granted ships a design,
   not a build.** A feature aimed at anonymous visitors on a backend that only
   answers signed-in, credited users cannot be built without a budget ruling, and
   inventing a spend path is the one thing it must not do. Instruct the lane to
   write `docs/<topic>.md` naming each missing piece (budget, per-visitor cap,
   account the spend books to, bot blocking, what replaces the human step), open it
   as a draft PR **titled for what the diff actually contains, not for what the
   brief asked it to build**, and stop. Then dispatch a zero-spend interim on a
   branch stacked on the current one (retarget the dead integration at something
   already running, or reduce it to an affordance that routes there), so the user
   gets a reversible improvement while the spend decision waits. A PR titled for a
   widget that was never built is a false claim the next reader inherits.
8. **Close the loop on every lane before reporting anything.** Parse the lane's `.out.json` (`is_error`, `num_turns`, the tail of `result`), then confirm the handles it claims yourself (`gh pr list -R <repo> --search head:<branch> --json number,url,baseRefName,mergeable`), then comment on every card that lane touched: the PR URL, the test counts with the command behind each, and what it deliberately left out. Cards left uncommented keep firing as independent work.
9. **Waves, not one giant lane.** When a repo's open PRs cannot be carried green by one lane, split the work: wave 1 consolidates onto the base branch, wave 2 runs from a worktree cut off wave 1's branch with its PR base set to that branch, so the second diff shows only wave 2 and the user reviews two small PRs instead of forty. Ordering, stack detection, dependency-bump gating and the two-base case are in `references/consolidation-waves.md`.

- **Check `claude auth status` before planning a `claude -p` wave; when it reads `loggedIn: false`, run the lanes as Hermes one-shots instead.** The CLI login is separate from Hermes' own Anthropic login and only the user can restore it, so a logged-out CLI is not a blocker: `hermes -p worker chat --query-file <guard+prompt> --oneshot -Q --provider anthropic -m claude-opus-5-5 --max-turns 600 --run-budget <s>` from the worktree bills the same subscription. Three things differ. There is no `--disallowedTools`, and the lane's terminal tool inherits neither PATH nor env from the launcher, so the brake is a `lane-env.sh` the guard orders the lane to `source` first: it prepends a dir of shims (one script symlinked as gh, git, wrangler, npx, npm, railway, vercel that exits 97 on merge, deploy, force-push and `--remote` forms, self-tested against a deny and an allow list before launch) and exports invalid CLOUDFLARE_API_TOKEN, RAILWAY_TOKEN and VERCEL_TOKEN so a deploy that slips past still fails auth. Source nvm before prepending the shim dir, or nvm shadows the npm shims. Quiet mode still streams edit diffs to stdout, so a growing out file is progress, not completion; judge by commits. And tell the lane there is no kanban card, or the worker profile tries to close one.
- **A lane that exits in under an hour did the cheap third of its brief; read its "Not verified" list and relaunch on the same branch.** A long ordered brief ends at the first natural stopping point (gates green, a few fixes, a PR), with the browser walk, the end-to-end test and the audits listed as not done. Write a wave 2 prompt that names the wave 1 report and the existing PR number ("do not open a second PR, update its body"), settles any engineering choice wave 1 parked as a decision, and lists only the skipped items. Also recount any security number a lane reports: one said env backups were "reachable from 3 remote branches" when `git cat-file -e <branch>:<file>` over every remote branch found them tracked at 94 tips, main included.
- **Hash a lane's "signed-in" screenshots before believing its browser numbers.** A walk that loses its session keeps going and measures the sign-in page: one lane reported touch targets "10 to 11 -> 2" per page, and the 2 were the sign-in page's own links. Nine routes had byte-identical screenshots and `landed: /sign-in` in the results file. Group the shots by md5 and read the landed path per route; in the brief, require the walk to fail when the landed path differs from the route or two routes produce the same image.
- **Unset provider key names in the lane env file.** A lane's shell inherits the profile's LLM keys even when the launcher's shell has none, so a dev server started by a lane made a live OpenRouter call during a "no key" test. Add `unset OPENROUTER_API_KEY OPENAI_API_KEY ANTHROPIC_API_KEY ...` to the sourced env file and have the brief check `env | grep -c` for those names before starting any server.
- **"Changes confined to head tags" is not "the head tags are valid".** A lane inserted og:url after the first `>` of an og:title whose content was `deep >_`, splitting the tag on five pages. Its own new seo-check said 0 problems, an independent reviewer compared visible text only, and the main lane's diff scan passed. Catch it mechanically: `git grep -n -E 'property="og:title" content="[^"]*$' <ref> -- '*.html'` and the same shape for any tag a lane injects, and require the lane's checker to tokenize the head and selftest on a value containing `>`.
- **Private-repo CI minutes are a budget the lanes spend.** Three private repos took about 230 workflow runs in one night and GitHub stopped starting jobs ("recent account payments have failed or your spending limit needs to be increased"), so every later check showed red without running. Tell each lane to push in batches (one push per finished item group, not per commit), check for doubled `push` plus `pull_request` triggers before the first wave, and read `gh run view <id>` for that annotation before treating a red check as a code failure. Public repos are not metered.
- **A deny list stops the commands you named, not the ones you did not.** Keep the
  same rules in the prompt guard as prose: a novel command form passes a pattern
  list that never imagined it, and prose is what shapes the intent.
- **Probe the deny list before trusting it.** Permission mode and tool filtering
  interact differently across CLI versions, so block a harmless command you expect
  to be blocked and confirm it fails, then let the lanes run.
- A lane's completion claim is a self-report. Open the PRs, count the test output
  and read the report files before telling the user anything landed.

## Pitfalls

- **Do not plan against an unmeasured ceiling.** If the free tier is not the
  constraint, a plan built around rationing is the wrong plan.
- **Do not report state you measured earlier in a long session without
  re-measuring.** Work lands while you are surveying, and a stale claim becomes a
  wrong instruction in a prompt an agent will execute. Re-measure each repo
  immediately before writing its lane.
- **Never `send-keys` a multi-line prompt.** Fragmented turns, wasted window.
- **Never put a credential value in a plan, a prompt, a log, or a chat reply.**
  Names only, and prove the redaction worked before delivering.
- **Do not fold rescue work and new build work into one lane.** A lane that ends
  in a reviewable branch is worth more than a lane that ends in a debate.
- **Do not let the plan be the only artifact.** Prompts and the launcher must be
  files, not chat prose, or the next session rebuilds them from scratch.
- **A lane with no fixed report format will be reviewed by reading its
  transcript**, which is exactly the cost the plan was built to avoid.
- **A lane's final report is a self-report, not evidence.** Re-verify every claim
  that has an external handle before relaying it: `gh pr view <n> --json
  state,mergedAt` for "PR opened, not merged", list the deliverable paths with
  `search_files(target='files')`, and
  re-run your own dash/slop scan over the produced files. A report can claim
  success around a write that silently failed.
- **`status: running` on a delegate_task child is not liveness.** A child can sit
  in "running" for an hour while its model loops on reads and writes nothing.
  Check evidence, not status: transcript mtime in the live log path, `git log` /
  `git status` in the lane worktree, and whether the source files the goal names
  actually exist. A lane that has only read files for an hour is stalled, not
  working; `action: stop` it (its partial result still returns) and re-dispatch
  with an instruction to resume from its diff. To make every such interruption
  cheap, require an early WIP commit in the prompt ("commit immediately after
  reading your diff, then after every step") so nothing lives only in a dirty
  worktree.

## Supporting files

- `references/lane-prompt-anatomy.md` - the lane prompt template, field by field,
  with why each part exists and the failure it prevents; the report contract; and how to chain lanes so integration fires without a human prompt.
- `references/consolidation-waves.md` - splitting a repo's open PR fleet into
  wave 1 and a stacked wave 2: the fleet read, merge ordering, dependency-bump
  gating, platform-shaped config, and the post-run verification loop.

