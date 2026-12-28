---
name: guarantee-audit
description: "Use when auditing healthy-looking code before a merge."
tags: [audit, code-review, verification, concurrency, test-quality, merge-gate, security, delegation]
---

# Guarantee Audit

Audit code that already passes its own checks. The question is not "does it
build" but "which of the things it promises are actually enforced, and which
are only asserted in a comment".

Typical triggers: a contractor or AI-authored branch reported as done, a feature
branch you are asked to merge, "audit this and merge it if it works well",
a suite that passes suspiciously cleanly, or any merge decision where the
author is not the person who will run it in production.

## The core rule

**A green suite is evidence about the happy path and nothing else.** The
failure this skill exists to prevent: a branch ships hundreds of passing tests
while the one property the product sells, a cap that cannot be raced past, is
violated several-fold on the first concurrent load. Nothing is red, nothing
warns, and the merge looked uneventful.

The happy path being covered is not a finding. The interesting surface is
where the code makes a promise in prose and the tests never try to break it.

## Procedure

### 1. Establish the baseline yourself

Never take the suite's word from the branch author, a tracker, or an agent.
Run it, in order, in a clean checkout of the pushed commit:

```bash
# backend
uv venv --python 3.11 .venv-audit && uv pip install --python .venv-audit/bin/python -r requirements.txt
.venv-audit/bin/python -m pytest -q --tb=short 2>&1 | tee /tmp/pytest.log
# frontend
npm ci && npx tsc --noEmit && npm run build && npm run lint
npm test 2>&1 | tee /tmp/test-full.log   # the WHOLE suite, never a path filter
```

**Name the command behind each pass count.** A filtered run (`npx vitest run
src/lib/x`) reports on those paths only, and its total reads like a branch-wide
green. Run the unfiltered suite once, record the total, and state the command: a
red test outside the filter is otherwise a test you never observed rather than
one that passed.

A lint script that exits non-zero on warnings is part of the baseline, not a
detail. Record the pass/fail of each gate before analysing anything, so later
findings have something to be measured against.

### 2. Harvest the claims the code makes about itself

Docstrings are a to-do list of probes, because they are written as intent and
read as fact. Grep for the vocabulary of guarantees and read each hit's
implementation:

```bash
grep -rn -iE "atomically|race|never exceed|always |guarantee|fails closed|exactly one|idempot" --include=*.py --include=*.ts src/
```

A comment claiming a property is the highest-yield finding in an unfamiliar
repo, and checking it costs one script.

Integration promises need the consumer grepped in the DEPLOYING repo, not just
the emitting one. An event fired, a hook declared, a config key documented, a
callback passed: grep the site, host page, or caller repo for who reads or
listens to it. No consumer anywhere means the feature is scaffolded, however
complete the emitting side looks and however many tests it carries. When
reporting on a branch, classify every change in three buckets: shipped,
scaffolded (built, no consumer), absent (promised, not in the diff). Diff the
code files only; lockfiles and generated files inflate the stat and hide the
real surface.

### 3. Probe each claim by executing it

For each claim, write the smallest thing that would prove it false, and run it.
The probe must exercise the real dependency, not a double (step 4).

| The claim | The probe |
|---|---|
| "atomically consume" | N concurrent workers against a cap of 1, injected clock |
| "one X per Y, asking again returns it" | two HTTP requests behind a `threading.Barrier`, on Postgres too; count rows, vendor calls, 500s, and which row the read route now returns (a check-then-insert left a 0-arm eval that GET served) |
| "once per pack" via a fixed idempotency key | fail step 2 pre-send, then retry: a key constant per step replays step 1 as `reused` and refuses forever, though pre-send failures are safe to retry |
| "an edit needs a fresh independent approval" | Have the reviewer read draft version N, then have the owner edit only the draft, keeping the evidence revision unchanged. On separate runs, submit approve and reject with N and with no version. Expect 409, unchanged review state, and no render. Fetch N+1 as the reviewer and prove each decision succeeds with that version. Remove the version comparison in a scratch copy and require the stale cases to fail. Check the submitted version inside the decision transaction: recording the current version or checking only the evidence revision can sign unseen copy. |
| "never exceeds the daily cap" | 10 simulated days, assert the running sum |
| "restart-safe", "alarm reconciles", "never stuck in working" | halt the instance after every transaction boundary of each operation (1 to N-1, not only the one the brief names), build a fresh instance on the same storage, fire the alarm twice; assert the run left the in-progress state, ledger totals equal, 0 provider calls. One DO ledger passed its after-reserve test while a crash after the final settle (before the run write) stayed `working` forever with no alarm re-armed |
| "fails closed" when a secret is unset | boot it with the variable absent |
| "always within active hours" | tick the scheduler at the last hour of the window |
| "one process per account" | count the processes, not the config |
| "fully encapsulated" | grep for the secret on every outbound path |

```bash
# a real dependency, not the test double
docker run -d --name probe-redis -p 6399:6379 redis:7-alpine
# ... run the probe against 127.0.0.1:6399 ...
docker rm -f probe-redis
```

### Cross-panel mutations need a consumer readback

When two mounted panels render the same resource, mutate it through each panel and assert the other updates without navigation or reload. Drive create, delete and default/status changes against a stateful fixture listener, then read both panels and the listener's current record. A successful import followed by a delete can leave an optimistic imported-id Set claiming Connected forever while the server and management table show no connection. A duplicate-import test alone never exercises invalidation. Require reconnect to return after deletion and default markers to agree across consumers; a reload that repairs the UI is the control, not the fix.

### 4. Check whether the test double can express the failure

This is the step that explains a green suite hiding a real bug. A fake removes
the very condition the code must survive:

- `fakeredis`, `memsim`, an in-memory dict, any `Fake`-prefixed store executes
  commands one at a time, so the interleaving that breaks the code cannot
  occur under test.
- A mocked subprocess or transport that returns the value under test proves
  the caller handles that value. It proves nothing about producing it, so a
  selector, payload shape or spawn path can be entirely unvalidated while
  coverage reads 90 percent, because coverage counts the module body rather
  than the branch taken.
- A `set()`- or dict-backed fake has no ordering under concurrency by
  construction.

When the double removes the condition, no test in the suite can catch that
class. Re-run the probe against the real service before reporting anything.

### 5. Verify delegated findings yourself

Fan out for breadth only after step 1, then re-execute every candidate you
intend to report. A subagent reporting `file:line` is a pointer to a place to
look, not a result.

The same fan-out applies to code you just wrote and have not shipped: give the
reviewer the file paths, the intended contract, and the test command, and ask
for concrete defects with severities in its output schema. Readiness to hand
off does not substitute for being reviewed.

Budget for roughly one finding in three not reproducing, and expect false
negatives too: an audit that credited a healthcheck as correct while the
compose file's version discarded its return value and always exited 0. The
parent keeps the claim or drops it based on its own run, never the child's.

### 6. Audit the merge path, not just the code

The deploy config is where a suite cannot help you at all. Execute each one:

```bash
docker compose build <service>          # a nonexistent build target fails here
docker run --rm -d --name run -p 8477:8000 <image>
curl -s -w '\nHTTP=%{http_code}\n' http://localhost:8477/healthz
docker inspect <image> --format 'ENTRYPOINT={{.Config.Entrypoint}}'
```

Check every one of these, because each has taken down a real deploy:

- **Build targets that do not exist.** A compose file requesting a stage the
  Dockerfile never declares, so the documented first command fails.
- **Published port versus bound port.** `8080:8080` published while the
  process binds `8000` leaves the app unreachable and everything else green.
- **A healthcheck that cannot fail.** `python -c "...; check()"` discards the
  return value and exits 0 whatever happened. Run the exact command with the
  dependency absent to prove it goes red.
- **`depends_on: condition: service_healthy` on a service with no
  `healthcheck:` block**, which deadlocks startup forever.
- **`command:` overrides on an image with no `ENTRYPOINT`**, replacing the CMD
  with bare argv that nothing executes.
- **A `.env.example` describing a stack the code does not use**, while omitting
  every variable the auth path actually reads.

### 7. Check the kill switches

Search for env vars that disable a safety property, then check each for a
guard and for test coverage:

```bash
grep -rn "verify_signature\|UNSAFE\|SKIP\|DISABLE\|_BYPASS" --include=*.py --include=*.ts src/
```

A dev-mode flag with no environment guard and no test is a total bypass. Prove
it against the built image rather than reasoning about it: forge a token, get a
role, and show the response. Unauthenticated websockets, tenant streams with no
ownership check, and a `None`-defaulted dependency that skips its own guard when
unset are the same bug wearing different clothes.

### 8. Branch verdicts by containment

```bash
for b in main other-branch; do
  git merge-base --is-ancestor origin/$b origin/<candidate> \
    && echo "$b: CONTAINED" \
    || echo "$b: $(git rev-list --count origin/<candidate>..origin/$b) unique"
done
git rev-list --max-parents=0 origin/<branch>    # differing roots = different projects
```

A branch with unique commits needs a verdict on each one. "Superseded" needs
its reason stated: solved differently on the candidate branch, or a file that
exists only on the abandoned branch and is still worth reading.

## Reporting

Lead with the verdict and the number of blockers, then the gates that passed,
so the reader knows the shape of the answer before the detail. Every finding
carries its reproduction, not adjectives.

When no second-lab model is available for the fan-out in step 5, do that breadth
pass yourself as a separate read of the diff and say in the report that it was a
same-family read. A labelled weaker check is auditable; an implied independent
review that never ran is not.

State the omissions as findings in their own right: what you could not verify,
what you did not fix, and whether you merged or deleted anything. Silence
reads as oversight. A cleanup you deliberately did not do, with its size and
the reason, is a decision the reader can argue with.

Pair the written report with a single-file HTML version when the reader is not
the author. Run the visual verification gate and open the screenshots.

## Pitfalls
- Every "it works" claim needs the command output behind it: record PASS-line counts, spec-pass counts, hash matches and `/health 200` in the report so the claim can be re-derived.

- **A green suite is not a verified guarantee.** It asserts the happy path ran.
  Probe the boundary the guarantee rests on.
- **A docstring claiming a property is a lead, not a proof.** "Atomically" over
  a two-round-trip implementation is the most productive thing to grep for in
  an unfamiliar codebase.
- **A routing key in a durable row is a consumer claim.** A notification `go`, deep link or enum written by a migration lands wherever the client's map sends it. Read the map entry (for example `onGo` in the app shell) before writing "opens X" in a handoff, because an existing key can already point at an unrelated screen.
- **A scaffolded feature reads as shipped.** The emitting half (event, hook,
  config key) can be complete and tested while the consuming half lives in
  another repo, unbuilt; grep the deploying repo for the consumer before
  calling the feature present.
- **A fake that serialises cannot test a race.** Prove concurrency against the
  real service, and say in the report which double the suite uses.
- **A contract test that asserts our types, not the provider's fields.** A payload
  mirrored from our own model passes every unit test and fails the first live
  call: pin the provider's literal field names in a test, and omit optional
  blocks rather than filling them with placeholder identity data.
- **A subagent's finding is a pointer, not a result.** Re-run it. One in three
  does not reproduce, and a child's silence is not an all-clear.
- **A healthcheck that discards its return value always passes.** Assert on the
  exit code and prove it red with the dependency absent.
- **A gate that reuses a fetch helper inherits its content filters.** When a compliance read (robots.txt, a manifest, a policy file) goes through a page fetcher, read that fetcher's reject rules (content-type allowlist, block-page or captcha regex, size cap) and feed the gate a body that trips each one. A robots gate that caught every fetch error as "allowed" silently ignored any robots.txt containing `Disallow: /captcha/`, because the page fetcher's challenge regex rejected the file.
- **An upload gate keyed by normalized header has three holes to probe.** When code claims "conflicts are never auto-picked" or "no write on an unresolved required field", feed it three cases. First, two headers that normalize to one name (`Product` and `product `): a dict keyed by the normalized name keeps only the last column, and the write goes through. Second, a confirmation that names a source column missing from the file: it passes a field-only check, then raises KeyError. Third, a whitespace-only constant for a required field, which stores `' '`. One ingestion reference passed all 8 of its own scenarios with all three holes open. When a spec says it mirrors an importer's rule, diff that importer's whole header pipeline, dedupe suffixes included.
- **A path match in front of a catch-all router is a denylist.** When the handler
  sends every unmatched POST path to the same action function, a guard that refuses
  `path == "/api/act"` lets `/api/act/`, `//api/act` and `/x` through to it. Read
  the router's fallthrough, allowlist the exact paths the untrusted channel may
  use, and probe a trailing slash and an unknown path with the refused action.
- **A role-denial claim is proved by a route census as that role, not by the routes the brief named.** Walk every `APIRoute` in the app, call each one as the least-privileged role with real ids filled in (a seeded dataset name), and read every 2xx body. Twin routes serve the same data under two prefixes: one six-role branch gated `GET /api/agent/opportunities` while `GET /api/opportunities` and both `/match` routes still returned up to 200 account records to a buyer, and its own admin-route walk covered only `/api/admin`. When the census becomes a regression test, assert the set of routes answering anything other than 401/403, not the 2xx set: an empty `{}` body makes a body route answer 422 before its handler runs, so a 2xx allowlist passed with `/api/agent/provenance` reverted to sign-in only. Prove the test with a mutation on a body route, not only on a GET.
- **An "every refusal is audited" claim is proved by a refusal census, not a grep of `raise` lines.** Raises inside helpers the route calls first (a scope helper that 404s an unusable project) never show in the route file, so an audit listing only the file's own `raise` statements misses them. For each refusal reason (resource not visible, parent scope not usable, scope disabled, role lacks permission, quota), call every route as the refused caller with a working control caller, and count log rows per tool. One Intent Bot fix logged the dataset 404 but left `project=<someone else's project>` writing 0 rows on 4 MCP tools, through a helper with 9 call sites.
- **A "refuses API keys" test needs a key that works.** A session-only route tested with a made-up bearer (`qc-test`) gets 401 from every auth dependency, so the test stays green with the route moved to the key-accepting one. Mint a real key for an allowed role in the test, prove it opens an ordinary route (the control), then assert 401 on the guarded route, and require red with the dependency swapped. One admin report claimed "browser session only" on 25 green tests that all passed with API keys accepted.
- **A role migration is also judged against the build you would roll back to.** Read the previous build's legacy-role map and its unknown-role default: if it migrates at start too, a rollback and a re-deploy can ping-pong names into higher roles (viewer to user to analyst). List every such path in the handoff, not only the first one found.
- **A proof-of-inbox guarantee holds only if no other response carries the token.** When code says a privileged link counts only because it was emailed ("a link copied out of a chat cannot be accepted"), grep every create path for the token or URL in its response body and every console component that renders it. One admin-invite branch withheld the link in the shell script while the HTTP 201 returned it and the console showed a copy box, so a pasted link still made its holder an email-verified admin.
- **A guard in the route is not a guard in the service.** Any non-HTTP caller
  bypasses it. Check where the refusal actually lives.
- **Local green is not the deployed system.** A container that boots healthy
  and a documented `docker compose up` that fails on its first command are
  both ordinary, and only running each one finds them.
- **Do not merge as part of an audit.** Report the verdict, leave the base
  branch untouched, and let the reviewer decide.
- **Fixing reviewed defects one edit at a time with a test run between each.**
  Apply the independent fixes as one batch, then run the suite once: a fix that
  changes what is stored or counted moves your own assertions, and a single
  green run after the batch shows every fix together instead of failing on each
  intermediate state.

## Verification

- The suite, typecheck, build and lint were run by me, and each result recorded.
- Every safety claim in prose has been probed by execution, and each claim that
  did not survive appears as a finding with its reproduction.
- Every reported finding was reproduced against the real dependency or the
  built image, not inferred from a reading or a delegated report.
- Every branch has a containment verdict backed by command output.
- The base branch is untouched, and what was not done is stated.

## Supporting files

- `references/guarantee-probes.md` - copy-pasteable probes for the common
  guarantee classes, and the test doubles that hide each one.