---
name: google-ai-access
description: "Use when picking Deep's lane for Google AI access."
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [google, gemini, workspace, providers, billing]
    related_skills: [hermes-agent, model-api-capability-verification, knowledge-tier-boundaries]
---

# Google AI access lanes

## When to Use

- Deep asks whether he can use Gemini or his Google subscription from Hermes,
  a CLI, a script, or a third-party desktop app.
- Choosing between a Gemini API key, Vertex, or an AI plan for a task.
- Any question about what his Google plan does or does not pay for.
- Wiring Ask Gemini in Chat or a Drive folder into an agent workflow.

Google sells the same models through four lanes with four different billings.
Every "can I use Gemini/Argon here" question is answered by naming the lane
first; mixing lanes is how advice becomes wrong.

| Lane | What pays | What it covers | Wired into |
|---|---|---|---|
| Google AI plan (Plus/Pro/Ultra) | monthly subscription | Quota inside eligible Google surfaces; account-specific model catalog and limits | Gemini app, AI Studio web UI, NotebookLM, Antigravity (`agy`), Jules. For Hermes through `antigravity-subscription-directsdk`, verify the exact invocation against the subscription billing gate in `model-routing`. |
| Gemini API key | Google Cloud billing, pay per token with a spend cap; free tier exists but is rate-limited | Programmatic Gemini API | Hermes `gemini` provider: `GOOGLE_API_KEY` or `GEMINI_API_KEY` in `~/.hermes/.env`, then `hermes model` |
| Vertex AI | Google Cloud billing | Same models under enterprise controls | Hermes `vertex` provider via Application Default Credentials |
| Workspace agent (Ask Gemini in Chat) | eligible Google Workspace subscription | Gemini inside Chat/Gmail/Drive/Docs, reading that account's Workspace data | Google Chat, admin-enabled |

## Always-on rules

- **Separate plan surfaces from API billing.** Do not apply AI Studio's web-only plan wording to Antigravity. A Gemini API key or Vertex route is not included Google AI plan usage. Do not enable API billing or extra usage as a workaround for a subscription-only route.
- **Check both entitlement and capacity on the signed-in account.** Read the live Antigravity catalog for exact model and effort IDs, then read `agy -p /usage --output-format json` for available allowance and reset by pool. A pool label such as `Claude and GPT models` is not a model roster. Count only models that the live catalog lists, and distinguish listed but exhausted from not listed. Recheck both before recommending a fallback after reset. For claims about included billing and permitted invocation, corroborate account evidence against current provider terms and the billing gate in `model-routing`.
- **Verify Antigravity in the executing profile.** Check `hermes -p <profile> plugins list`, the exact model ID and effective fallback chain before any invocation. Adapters using the same signed-in account do not create separate quota pools. If an adapter comparison is needed and the billing gate passes, use the same live model ID with no fallback and verify the actual route and allowance evidence. Login, discovery and a successful completion alone do not establish included billing.
- **Treat Antigravity re-sign-in as an account action, not a quota or picker fix.** Check `agy login --status`, then `agy usage` for the signed-in account's allowance and reset. If Deep requests a clean sign-in or account switch, hand him `agy logout && agy login` to run in his own Terminal and have him choose the entitled account in the browser. Logout clears the CLI session used by adapters that rely on `agy`; do not run it on his behalf. Recheck `agy login --status && agy usage` afterward, then verify the exact model in the affected Hermes profile. Re-signing into the same account does not reset its quota. For models missing despite a healthy login, use the picker catalog workflow in `hermes-agent` instead.
- **When Antigravity works but Hermes falls back, separate account evidence from route evidence.** Check `agy login --status`, `agy models`, and the model's usage pool before asking Deep to sign in again. A listed model with allowance establishes native eligibility, not adapter health, included billing, or permission for third-party inference. Check the failing Desktop profile and thread's saved provider before probing a permitted route. Do not send Deep through another sign-in for a quota, transport, or routing failure; verify that the prompt stays gone after idle and refocus in the affected chat. Use `references/antigravity-hermes-adapter.md`.
- **Never use a pasted OAuth code or token.** An authorization code such as one starting with `4/0` is a single-use credential for the window that requested it. Do not run it or retry with it. Tell Deep to paste it only into the prompt that asked for it.
- **Account topology decides visibility.** The consumer Google account holds
  the AI plan, personal Drive, AI Studio, and Antigravity. The Workspace
  account (Deep admins `championsmail.com`) is what Ask Gemini in Chat and
  Workspace agent features search. A folder or file must live on the account
  the agent reads; see `knowledge-tier-boundaries` before syncing anything up.

- **Verify the action Deep can actually take.** Identify the selected provider and exact model and use the client's own credential status check. A native CLI reply, subagent success, or isolated plugin test does not prove that Deep can invoke the same model in his Desktop chat. Report results per exact model and surface, with fallback ruled out. If a quota or credit check stopped the task before submission, report it as untested, not unavailable. Mark staged commands as inactive until the running Desktop gateway registers them and a real invocation returns the expected result.

## Pitfalls

- Do not treat "Deep uses Gemini in the app daily" as API capacity: different
  lane, different billing, separate quota.
- Do not recommend a consumer-account folder to a Workspace agent. Ask Gemini
  in Chat reads Workspace Drive data, not the personal Gmail drive.
- Do not count Google One AI credits toward AI Studio or API usage; they are a
  separate credit system Google documents as not supported in AI Studio.
- Do not pick models from a docs price table alone. Availability per lane and
  per account moves; read the live model picker in AI Studio or the provider
  registry in Hermes.

## References

- `references/desktop-gemini-api.md`: scoped credential checks and dry-run
  provider and vision verification for desktop clients, with Freefall CLI usage.

- `references/antigravity-hermes-adapter.md`: layer map when Antigravity
  models work in the app but fail in Hermes (token filename drift, local
  subscription gate, attributing repeated sign-in prompts).

- `references/ask-gemini-in-chat.md` — setup gates, entry points, what Ask
  Gemini in Chat can and cannot reach.
