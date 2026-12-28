---
name: workerd-offline-contract-fixtures
description: Use when checking workerd APIs offline. Isolate fixtures.
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [workerd, cloudflare, testing]
    related_skills: [security-audit, verification-gate-integrity]
---

# Workerd offline contract fixtures

## When to Use

Use when a Node mock cannot establish redirect or binding behavior in workerd and live traffic is outside scope.

## Fixture rules

- Separate platform behavior from target behavior. Use the locally pinned workerd binary and compatibility date with an OS sandbox that denies networking. Point `globalOutbound` and experimental bindings to an in-process service by name. Use an ordinary public marker, not a credential, for header behavior checks.
- Use a `workerd test` entrypoint and exact selector to isolate each result. Where the sandbox process cap blocks Python subprocess creation, use `os.execv` with a wall-clock alarm to replace the wrapper without a fork. Do not loosen the network sandbox.
- Separate a recording stub from a real binding's validation. When the binding returns before it flushes, capture the runtime's final diagnostics and exit status. An analytics write returning or a route answering 204 does not establish persistence. Keep normal contract tests apart from rejection cases that intentionally exit nonzero.
