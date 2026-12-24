# Antigravity via Hermes: layer map

Use this when a model works in the Antigravity app or `agy` but Hermes refuses
it. Work the layers top-down and stop at the first one that fails.

| Layer | Check | Healthy looks like |
|---|---|---|
| 1. Account entitlement | `agy login --status`; `agy models`; `agy -p /usage --output-format json` | Signed in as the entitled account; model id listed; its pool shows allowance |
| 2. Adapter discovery | Import the plugin's `models.parse_catalog` on live `agy models` output | Base ids (e.g. `gemini-helium`, `gemini-4-neon`) appear |
| 3. Adapter sign-in check | Compare the actual gateway plugin fingerprint to the patched source. Check `agy login --status` in the relevant process context. | The live copy sees the same login. |
| 4. Local subscription gate | Check `subscription_policy.permitted` for the real provider, URL, model and platform, plus `hermes usage --provider antigravity-subscription-directsdk --json`. | Fresh windows, explicit permission. This is not proof of inference. |

Check https://antigravity.google/docs/faq/ before any inference. The official CLI as a tool or subagent differs from a third-party raw model proxy for an external loop. Do not run the latter. Check the separate Google AI Ultra participating-app route independently. Never infer Hermes inference from a native CLI result.

## Layer 3: token filename drift

The plugin (`~/.hermes/plugins/antigravity-subscription-directsdk/process.py`,
`_TOKEN_FILENAMES`) checks sign-in by token file presence under
`~/.gemini/antigravity-cli/`. It also symlinks that file into the isolated HOME
it runs agy in. agy upgrades rename the file (observed:
`jetski-standalone-oauth-token` to `antigravity-oauth-token` to
`antigravity-oauth-token-unified`). When the names drift, every Hermes call
reads as signed out while `agy login --status` is healthy.

Check: `ls ~/.gemini/antigravity-cli/ | grep -i token`, compared with
`_TOKEN_FILENAMES`. Fix: put the current name first in the tuple. Never read or
print the token contents. The edit is local and can be lost on a plugin update.
After `hermes plugins update`, rerun the layer 3 check.

## Layer 4: local subscription gate

"No eligible included subscription. Check sign-in and quota" comes from Hermes
(`agent/turn_api_call.py`, with `agent/subscription_policy.py`), not from Google.
The gate reads `~/.hermes/state/kanban_quota.json`. It denies the call when
that state is not `applied`, is older than 900 seconds, or has no usable
`agy-gemini` / `agy-claude` bucket at or above the floor in `LIMITS`. Check the
file's freshness and bucket before blaming the account. Do not bypass the gate.
It enforces Deep's billing rules (`model-routing`).

## Attributing repeated Google sign-in prompts

1. Reproduce idle then refocus in the affected Desktop chat. Correlate the prompt with the initiating gateway operation: picker or quota poll, or turn submission. A Google sign-in URL does not identify the caller, and CLI logs from the real HOME omit temporary HOME runs. Keep only status and sanitized error categories, never raw OAuth output or token contents.
2. For passive focus checks, prefer a fresh applied quota snapshot. Poll separately using `agy usage --json` with closed stdin and a bounded timeout. If telemetry is stale or unavailable, report unknown and fail closed, without launching interactive login. Retry bounded, read-only metadata checks only; a timed-out task may already have run, so do not submit it again automatically.
3. If the prompt is turn-triggered, compare the affected thread's saved route and attempted primary with a fresh unpinned chat in the same profile. Follow `hermes-agent`'s `references/provider-quota-routing.md` for changing a pinned route; a successful fallback is not a changed primary.
4. Test repeated passive status checks with subprocess spawning forbidden. After a plugin change, confirm the running gateway loaded the intended copy, then recheck idle and refocus in the affected chat. If adding an explicit Desktop command on a permitted route, run `hermes plugins validate <plugin-dir>` and test the handler through `hermes_cli.plugin_command_dispatch.invoke_plugin_command` first. Those verify the staged package and dispatch in isolation, not Desktop registration. After approved activation, invoke the command from the actual Desktop chat and confirm the expected answer without fallback. Test each model separately.
