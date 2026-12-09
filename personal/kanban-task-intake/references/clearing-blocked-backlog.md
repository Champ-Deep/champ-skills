# Clearing a blocked backlog (`~/.hermes/scripts/kanban_clear.py`)

Never present 300 blocked cards one by one. The sweep once carded every DEEP row individually, including September rows, and left 364 blocked cards. The fix is packs and expiry, then one reply line:

```bash
python3 ~/.hermes/scripts/kanban_clear.py triage      # ~/.hermes/cache/blocked-triage.md: EXPIRED / SEND / CALENDAR / KEEP, Deep approves the lists
python3 ~/.hermes/scripts/kanban_clear.py expire      # archives EXPIRED (title dated more than 3 days past) with a comment, TASKS.md row stays
python3 ~/.hermes/scripts/kanban_clear.py fold send   # one running inbox card carrying every send card's body, originals archived with a pointer
python3 ~/.hermes/scripts/kanban_clear.py sheet       # RETRY / ACCESS / DECIDE sheet for what is left
python3 ~/.hermes/scripts/kanban_clear.py apply "go t_a t_b; drop t_c; done t_d; retry all"
```

Buckets are regex on title and body, so Deep approves the triage lists before `expire` or `fold` runs. The sweep now never cards a send row alone (it goes into the day's `Send Pack <date>` inbox card) and never cards a row dated more than 3 days past (tagged `[kanban:stale]`).

The two rules that stay in SKILL.md whatever happens here: never present the backlog card by card, and never run `expire` or `fold` before he approves the lists.
