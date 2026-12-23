# A lane the guard admits can still fail every run

`allowed_profiles` in `state/kanban_quota.json` only says the guard admits a lane. Prove the lane completes:

```sql
select coalesce(outcome,status), count(*) from task_runs
where profile='<lane>' and started_at > strftime('%s','now')-86400 group by 1;
```

The default lane once showed admitted while 630 runs in 24 hours ended `rate_limited`. The profile's primary was Claude via OpenRouter (key at $0) with an exhausted Antigravity fallback, not the Anthropic subscription the guard's PROVIDERS map assumes. `hermes fallback list` shows the real primary.

Stopgap, reversible with `set-model <id> none`: `hermes kanban set-model <id> claude-opus-5-5 --provider anthropic` on ready cards (Opus at priority 90 and up, Sonnet below), then confirm heartbeats past the first minute. Cards still in todo are not covered: the lasting fix is the profile's primary model, which is Deep's call.
