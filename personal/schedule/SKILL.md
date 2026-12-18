---
name: schedule
description: "Create or migrate scheduled tasks in Hermes cron."
version: 1.1.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [scheduling, cron, migration, automation]
    related_skills: [hermes-agent]
---

## When to Use

The user wants something to run automatically (a recurring report, monitor, sync, sweep) or asks to move an existing schedule from another scheduler into Hermes. Not for one-off work or parallel subtasks: use `delegate_task` for those.

You are creating a reusable shortcut from the current session. Follow these steps:

## 0. Check whether the job already exists

Before creating anything, list the existing scheduled tasks and read the script
they run. The user's request ("a scheduled task to check X regularly") often
describes a monitor that already runs and only lacks a check. Extend the
existing script's config instead: two crons probing the same targets double
the alerts and then disagree with each other. A new card is warranted only
when nothing currently watches those targets.

Then look for a spec that is already written and only unscheduled: a process
skill sitting in the vault under `Other/Skills/` that no job points at. That
is the common failure, a procedure written once, run once and never wired up.
Schedule it and point the prompt at its path rather than rewriting it: the
prompt carries the objective, the absolute path to the spec, and one line
telling the run to read that file first with `read_file`, because a vault
skill is not installed and `skill_view` cannot load it. Report the pair, job
id plus spec path, so neither half is discoverable without the other.

## 1. Analyze the session

Review the session history to identify the core task the user performed or requested. Distill it into a single, repeatable objective.

## 2. Draft a prompt

The prompt will be used for future autonomous runs — it must be entirely self-contained. Future runs will NOT have access to this session, so never reference "the current conversation," "the above," or any ephemeral context.

Include in the description:
- A clear objective statement (what to accomplish)
- Specific steps to execute
- Any relevant file paths, URLs, repositories, or tool names
- A pointer to a spec already on disk by absolute path, instead of its text
  pasted into the prompt. Same rule as the migration step below: a pasted copy
  drifts from the file, and two versions of one procedure are two answers.
- Expected output or success criteria
- Any constraints or preferences the user expressed

Write the description in second-person imperative ("Check the inbox…", "Run the test suite…"). Keep it concise but complete enough that a fresh session could execute it cold.

## 3. Choose a taskName

Pick a short, descriptive name in kebab-case (e.g. "daily-inbox-summary", "weekly-dep-audit", "format-pr-description").

## 4. Determine scheduling

Decide whether the task is recurring or one-off:
- **Clearly one-off** (e.g. "refactor this function") → omit the cron expression.
- **Clearly recurring** (e.g. "check my inbox every morning") → include an appropriate cron expression.
- **Ambiguous** → propose a reasonable schedule and ask the user to confirm (Hermes: the `clarify` tool; Claude: `AskUserQuestion`) before proceeding.

**IMPORTANT: Cron expressions run in the user's local machine timezone, NOT UTC.** Use local times directly in the cron expression. For example, if the user asks for "8am every Friday", use `0 8 * * 5` — do NOT convert to UTC.

Create the job with the platform's scheduling tool: `create_scheduled_task` in Claude Cowork, or the `cronjob` tool (`action: create`) in Hermes. Hermes cron fields follow the same local-timezone rule as above.

## 5. Verify the trigger, output, and delivery separately

1. Read back the exact job ID, enabled or paused state, cadence, next fire, and destination in the owning profile. For Hermes, use `hermes cron list` and inspect only the relevant job fields in `~/.hermes/cron/jobs.json` if the list omits them.
2. For Telegram delivery, confirm the intended `telegram:<chat_id>` against successful jobs for the same recipient in that profile. Do not rely on bare `telegram` when `origin` is null: a CLI or Kanban-created job can run its script and archive stdout without resolving a recipient. If found, scan the same profile for enabled jobs with that exact configuration and `last_status: delivery_failed`. Check existing ownership and scope before routing sibling repairs. Repair an authorized job in place with `hermes cron edit <job_id> --deliver telegram:<chat_id>`; read back the same ID, destination and unchanged cadence.
3. Verify the archive from a fresh run of that exact job and read `last_status` and `last_error` for that run. A correct archived payload proves generation, not delivery. For authorized delivery, confirm `last_status` is `ok` with no delivery error and verify receipt when accessible. Only manually trigger a deterministic job when its effects, including sending the test notification, are authorized. For agent jobs or unapproved test sends, use the first authorized scheduled fire. Until then, report the configuration and output proof separately from unverified delivery.

## Migrating an existing schedule into Hermes

When the ask is to move a batch of tasks from another scheduler (Claude Desktop, crontab, CI cron) into Hermes one-for-one:

1. **Take cadence from the source's own dump, never from memory or chat prose.** Convert UTC source fields to local time once, keep every other cron field byte-identical, and build a parity table (source task, source cron, Hermes job name, id, first fire) before creating anything. Check `hermes cron list` first so two jobs never watch the same target. Parity of cadence does not extend to the minute: if an existing Hermes job writes the same shared file (a task list, an index, a log), move the migrated job's minute off that job's slot, because two agent runs appending one file in the same minute interleave and corrupt each other's writes.
2. **Classify each source task three ways.** Deterministic checks, builds and syncs become no-agent `--script` jobs. Judgment work becomes an agent job whose prompt is a shared substitution header plus a pointer to the spec file already on disk; never paste a whole spec into the prompt. A source prompt you cannot read gets reconstructed from that task's output artifacts, and the reconstruction is flagged in the report and the registry. Before classifying, diff the task against jobs Hermes already runs: a source task that overlaps an existing job is migrated in part only, and the dropped half goes into the new job's prompt with the reason it was dropped, otherwise a later session reads the spec on disk and restores the duplicate.
3. **Prove every script before scheduling it:** first run, an immediate second run that must emit zero bytes, and a simulated failure that must alert. A monitor that has never fired is untested.
4. **Never fire an agent job as a test run.** Migrated jobs write into real systems (vault, mail, tickets). The first scheduled fire is the test; confirm its delivery after it runs.
5. **Register each new job** in the vault's automation registry with id, cadence, outputs, delivery target and per-job gaps. Schedule parity is not data parity: a capability the source had and Hermes lacks is a named gap on that row, not a silent omission.
6. **Create jobs with the cron tool in batched calls**, not a shell loop: long prompts pushed through shell quoting and an approval gate can fail wholesale, while batched tool calls return job ids you can verify immediately.
7. **End on a decision card, not a report.** A migration leaves both schedulers live until the source copies are paused, and only the user can pause them, so the risk window stays open no matter how good the parity table looks. Put every open ruling in one kanban card in `blocked` status: which source copies to pause and when (recommended: the day after the copy's first successful fire, so no window is covered twice or zero times), any source task that overlaps a job Hermes already runs, and anything deliberately left on the source harness with the reason. Recommendation first, options numbered for a one-line reply. Report the card id in the final message alongside the parity table.

Substitution-header contents, the no-agent script contract and the registry row format live in `references/migrating-schedules.md`.

## Deterministic work runs as a no-agent script job

A recurring check that needs no judgment (a ranker, a sweep, a digest, a verifier) must not
burn a model run. Give the script `--selftest` and run it before scheduling; a scheduled
script has no session to notice it is wrong.

```bash
hermes cron create "<cron or 30m>" --name <kebab-name> --script <file.py> \
  --no-agent --deliver local --failure-deliver local
```

- `--script` takes the file name under `~/.hermes/scripts/`, not a path.
- `--deliver local` keeps stdout out of chat and `--failure-deliver local` keeps a broken
  job from nagging. Use the create response to identify the job, then read back the live
  record and verify the intended output path as in step 5.
- A shadow job writes its proposals to a dated file in the vault instead of delivering
  anything. Promotion from shadow to acting is a decision for Deep, recorded in
  `factory-decision-gate`, not a flag you flip while editing the job.
- A job whose first fire should wait on a human review ships paused:
  `hermes cron create ... --paused --paused-reason "<the review owed>"`. It then sits
  visibly in `hermes cron list` and promotes with one `hermes cron resume <id>` named
  in the decision card, instead of pinging the user with output nobody has judged.
  Use it for message-producing jobs (briefs, digests); shadow (above) is for jobs that write.
- **A job that relays a script's stdout to Deep must be true for every future fire.** Label
  each delivered line with the period it covers (two months on one fire otherwise read as one),
  and drop or replace any figure the script takes from a default baked in from a one-off study
  (a baseline count such as "vs 381 notifications"): it is false for every later period. A brief
  that quotes the script's output format ("total N vs ...") names the line, not every number in it.
- Read the script's flags from its own `--help` before wiring it; a `--no-agent` job runs
  the script exactly as declared, so a flag that does not exist fails on the first fire.
- **Pin the interpreter and every CLI by absolute path.** A cron job's PATH is not the shell's:
  a bare `python3` may resolve to a different install missing the modules your script imports
  (anything importing `hermes_cli` wants `$HOME/.hermes/hermes-agent/venv/bin/python3`), and
  helper CLIs such as `agy` may not resolve at all. The tell is a job that fails on every fire
  while the identical command works by hand.
- **Read `hermes cron list` before trusting what a job is supposed to be doing.** Consecutive
  failures and stderr live on the job row and reach no chat. When a failing job's wrapper fails
  safe by disabling something (emptying an allowlist, stopping a dispatcher), a package error
  in the script becomes a board-wide freeze, so fix the script's cause and let its own success
  path restore the setting: hand-editing the setting back while the job still fails only delays
  the next freeze.

**Watching live state (sessions, cards, queues): use the change-gated shape.** Copy
`templates/change-gated-watch.py` instead of starting from scratch. The contract it
encodes: `snapshot()` reads current state (DBs opened `file:...?mode=ro`, read-only), `evaluate()`
diffs structured fields (counts, ids, status, error) against the last snapshot persisted in a
state file, and only changed elements print. Compare structure, never raw text: a timestamp or
pid inside the payload would fire a false alert every run. Save the new snapshot even when
printing nothing, or the next run re-reports the same change. Ship `--selftest` (first run
reports, immediate rerun silent, simulated failure alerts) and `--force` (full report on demand),
run the selftest before scheduling, then prove first run / silent second run as in step 3 above.

## Reconcile dedupe state before producing anything

For a read-only digest, use `continuity: true` and `[SILENT]` rather than adding a state file. Verify continuity on disk as `context_from: ["self"]`; `continuity` is the tool field, not the stored key. Tell the job which material changes warrant a new alert, so routine heartbeats and shelf moves do not retrigger the digest.

An agent job that picks "today's item" from a state file (a log, a queue, a manifest) must reconcile that state against the artifacts actually on disk before it creates anything new. State and disk drift apart whenever items are written outside the job: a batch pre-written into one file, a run that died between state append and file write, or a human who edited the file. Without the check the job re-produces an item the state says already exists, and the duplicate lands in a real destination (a card, a post, a send) before anyone notices.

Assert both directions: a state row with no artifact means draft it from the batch source; an artifact with no state row means stop and report, do not overwrite. Put the assertion in the prompt as an explicit early step, because a fresh session sees only the prompt, never the drift it was written against.

## Changing a rule across jobs that already exist

When a standing rule (voice, formatting, addressing, delivery target) is wrong for several existing jobs, do not leave the old wording in place and add a note: each job's prompt is independent, so a stale sentence keeps firing until it is edited out.

1. Write the rule once as a skill, then attach it with `--add-skill` rather than pasting the rule into every prompt.
2. Edit each prompt in one batched pass, replacing the stale sentence (not appending a correction below it), via `hermes cron edit <job_id> --prompt "$(cat <scratch-file>)" --add-skill <skill>`. Write each long prompt to a scratch file first: quoting a multi-line prompt inline through the shell is where edits fail silently.
3. Re-read the job records from disk and assert three things per job: the old sentence is gone, the skill is attached, the new rule is present. A zero exit code only proves the CLI accepted the edit.
4. Never fire an agent job as a test run (see migration step 4); the first scheduled fire is the test.

## Diagnosing a failed agent job

An interrupted tool call (`exit_code 130`), "Operation interrupted: waiting for model response" or a bare `agent reported failure` on a laptop job is usually the Mac sleeping mid-run, not the prompt. Check three things before naming a cause:

1. Every run after the failed one: `last_status`/`last_error` in `~/.hermes/cron/jobs.json` and the newer files in `~/.hermes/cron/output/<job_id>/`. One failure that recurs is a pattern, and "retry on the next fire" is then already disproven.
2. `pmset -g log | grep -E "^<date> 0[0-2]" | grep -E "\b(Sleep|Wake|DarkWake)\s"`: a `Clamshell Sleep` or `Low Power Sleep` line inside the run window, with the failure seconds after the next full `Wake`, is the cause. The pmset store rotates after about a week, so read it the day of the failure.
3. A silent gap in `gateway.log` across the run window, or a tool call that ran far past its own `timeout`, points the same way when pmset has rotated.

The fix for sleep is a schedule or power decision for Deep (earlier fire time, AC only, or keep awake), not a prompt edit.

## Related

[[Skills MOC]]
