# Migrating the Hermes home to a new host

Companion to the skill's audit method for moving Deep's Hermes installation
(config, profiles, sessions, crons, gateway) to another machine: a VPS, a cloud
VM, or a replacement laptop. Same deliverable as every other audit: an evidence
table, then a `needs_input` decision card with the cutover staged as option A.
Nothing is purchased, stopped, imported or deleted during the audit.

## 1. Size the home before anyone picks a disk tier

    du -sk ~/.hermes/* | sort -rn | head -n 25
    du -sk <vault> <external skills dirs>

Attachments, profile homes and the session store dominate; config and skills
are noise. Compare the total plus the vault against the target's disk tier and
name the directories that drive the number, because "how big is Hermes" decides
both the plan and whether a second plane can share the host.

## 2. Audit config.yaml for host coupling

Read the live config and classify every value that breaks on another OS or
another filesystem. Grep, do not eyeball:

    grep -nE '(/Users/|/home/|/opt/homebrew|127\.0\.0\.1|localhost)' ~/.hermes/config.yaml

Four classes always appear:

- **Absolute paths**: `terminal.cwd`, `skills.create_dir` and
  `skills.external_dirs`, interpreter paths in `quick_commands`, script paths
  inside cron definitions. Rewrite them on import. A stale path does not fail at
  import time; it fails silently at the first cron run, so the readback for this
  step is one cron dry run, not a green import.
- **Local-only endpoints**: `auxiliary.vision.base_url`, stdio MCP servers
  (local model gateways, Electron apps), tools that exist only on the current OS
  (for example `computer_use` on macOS). Each needs a cloud replacement, a
  disabled entry, or a named "stays on the old host" line in the card.
- **Loopback services**: anything pointing at `127.0.0.1:<port>` the new host
  will not run. List them with the port, so the card shows what disappears.
- **Voice stack**: see section 5.

Also list cron jobs whose `workdir` lives on this machine: each one either moves
with a rewritten path or stays behind, and the card must say which.

## 3. Credential rules before planning any copy

- **One running owner per bot token.** A Telegram/Slack/Discord token connected
  to two gateways fights itself (duplicate replies, offset loops). Stop the old
  gateway before the new one connects; imports bring messaging off for exactly
  this reason.
- **Never copy `auth.json` or CLI subscription logins between machines.** OAuth
  and subscription logins rotate refresh tokens, so two holders log each other
  out. Sign in fresh on the target instead.
- **Import quiet, not loud**: `hermes import --keep-host --messaging-off
  --routines-paused <zip>` keeps the target's own host identity and starts it
  with platforms and routines down. Confirm the flag set with
  `hermes import --help` on the target's version before writing the runbook.
- **Secrets move inside the backup archive, never through chat.** The zip
  carries `.env` and `auth.json`; handle it as a credential. When reporting key
  state, read values into shell variables and print masked prefixes only.
- **A second seat or team plane gets its own home and its own keys.** Separate
  `HERMES_HOME`, its own OpenRouter key with its own cap (never the house
  weekly-limit key), no mount on the personal vault. Isolation is a property of
  the import layout, not of a prompt.

## 4. Cutover order, each step with a readback gate

1. **Snapshot on the old host**: `hermes backup -o <path>` (full zip: config,
   state, sessions, `.env`, `auth.json`, cron) plus the vault and external
   skills dirs. Prove the zip reads back before anything else.
2. **Provision the target**: official installer, clone the vault and skills
   repos, create the account/user layout the two-plane plan needs.
3. **Import quiet**, then apply the section 2 fixes with
   `hermes config set KEY VAL` (never hand-edit the YAML; a stray indent can
   corrupt the file the live gateway reads).
4. **Prove the brain before the traffic**: `hermes serve --status`, one
   `hermes chat -q` turn, one cron dry run, one session resume.
5. **Only then flip ownership**: stop the old gateway, enable platforms and
   crons on the target (`hermes gateway install && hermes gateway start`).
6. **Gate on a real message**: one chat round trip on each platform and one
   voice note transcribed end to end before the old host is called retired.

Rollback at every step is "the old host is still running", which is why step 5
comes last and nothing on the old host is deleted during the audit.

## 5. Voice does not port for free

- **CPU-only Linux target**: no Apple MPS, so local `faster-whisper` runs on
  CPU. Keep it as the offline fallback with a small model; a large model on CPU
  adds seconds to every voice note, so a cloud STT provider (Groq, OpenAI) is
  the primary on a headless VPS. Provider matrix and local install: the
  `hermes-agent` skill's configuration reference.
- **Secure context is mandatory for input**: microphone, dictation and live
  voice APIs silently disappear on plain HTTP beyond loopback. Any public URL
  must be HTTPS (`hermes webapp register --public-url https://...` behind a
  tunnel); test one real voice note, not just a settings toggle.
- **TTS keys are per-host**: `edge` (free) needs nothing, cloud voices need
  their key present in the target's `.env`.

## 6. Exposing the target safely

`hermes serve --insecure` is a no-op on current versions: a public bind always
requires an auth provider. Keep `serve` on `127.0.0.1` and put a tunnel plus
`hermes webapp register --public-url` (or `--password`) in front. The desktop
app attaches through Settings > Machines with the remote machine URL, so no
desktop port needs to face the internet.

## Card and report shape

- If the target requires a purchase, price it and put the existing-server
  option first: new recurring spend is a hard gate that goes to Deep with a
  recommendation, never as an assumption.
- End the report with `Not checked:`: provider terms for subscription logins on
  a server, row-level session parity, latency from Deep's location.
- Stage the flip of each bot token as an explicit card step naming which host
  stops and which starts, in that order.
