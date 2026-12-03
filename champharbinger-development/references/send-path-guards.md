# Send path guards

Rules for anything that can dial, send or spend on a reviewer's click or a queued job.

## Approval lists (daily decision list, review queues)

- **Text shown above an approve control is never cut.** A list that returns a shortened `preview` beside an action that can send makes the reviewer approve words they did not read. Return the whole body and let the UI scroll. Any second rendering the recipient gets (HTML) ships its text on the same versioned item, not behind another request.
- **When a new send path lands behind an existing route, re-read every stored action that posts to that route.** The decision list kept posting `{action:"sent"}` for LinkedIn after the agent handoff arrived under `{action:"approve"}`, so Approve marked drafts sent with nothing sent. Grep the route's action enum against every builder of `actions.*`. "I sent it by hand" gets its own named action (`markSent`); approve never marks sent.
- **A row that leaves a `status = draft` list on approve needs a readback list.** Otherwise its queued, sent or failed state is invisible after the click. Add the settled rows to the same response, scoped to the campaign and the day, and count the queued ones against the channel's capacity.
- **Where approve takes an item depends on the reader, not the owner.** Pass the signed in user to the loader for anything decided by their own connected account, and use one helper for "would approve hand this over" in both the list and the approve path so they cannot disagree.
- **Prove each rule with a mutation.** Restore the cut, swap reader for owner, drop the transport filter: each must turn a db test red before the contract is handed to the UI lane.

## Trust flags, retries and one-attempt jobs

- `isTest` on a `ChannelMessage` is not a trust signal: the chat agent's `callContact` sets it for any number with no contact record. Gate a relaxed rule on a flag only the allowlist-checked routes set (`approvedNumber`), never on `isTest`.
- A gate that claims an approved send and resets it to retry on `ok: false` must split refusals by when they happened. The voice sender returns `ok: false` both before it writes the call row (guardrail, window, provider not configured) and from its catch after `startDialCall` already sent the request with a fresh `randomUUID()` Idempotency-Key, so "retry any failure" turns one Dial timeout or 4xx into a new ring every tick. Retry only pre-dial refusals, make a post-dial failure terminal, and test it with a rejecting Dial fetch over several ticks (exactly 1 fetch). Sweep every catch that follows a provider request in `src/lib/channels/*/sender.ts` in the same change: the voicemail drop catch in `voiceSender.send` returned `ok:false` with no `dialed` after `sendVoicemailDrop`, so fixing only the agent call left the drop step resending every tick. While `PILOT_STRICT_SENDS=1`, `registry.ts` refuses non pilot voice sends before any sender runs, so these paths are latent in prod; say so in the PR rather than calling the bug live.
- A job with `retryLimit: 0` that is refused at run time is gone. Check everything that can refuse it (cap, throttle, spacing against other queued and just-placed work) when it is queued, count queued jobs against the same cap as placed ones, and treat `expired` as terminal next to `failed` when counting what is still waiting.
