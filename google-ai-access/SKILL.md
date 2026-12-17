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

- Deep asks whether he can use Gemini, Argon, or "his Google subscription"
  from Hermes, a CLI, or a script.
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
- **Account topology decides visibility.** The consumer Google account holds
  the AI plan, personal Drive, AI Studio, and Antigravity. The Workspace
  account (Deep admins `championsmail.com`) is what Ask Gemini in Chat and
  Workspace agent features search. A folder or file must live on the account
  the agent reads; see `knowledge-tier-boundaries` before syncing anything up.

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

- `references/ask-gemini-in-chat.md` — setup gates, entry points, what Ask
  Gemini in Chat can and cannot reach.
