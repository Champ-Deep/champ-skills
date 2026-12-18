---
name: risky-changes
description: Use when a change touches data, billing, defaults or customer-visible behavior.
---

# Risky changes

Adapted from David Ondrej's `risky-changes` (davidondrej/skills, MIT). Origin: a filter passed every test and turned off 99% of the feature on live data. Tests prove the code does what was written. Only measurement proves it is useful.

## Applies when a wrong call is expensive or visible
Public fields or filters, dropping or reordering upstream data, billing or quotas, thresholds and defaults, scoring that a buyer sees (see `defensible-data-counts`), any assumption about external data. Unsure means apply it.

## Steps
1. List the assumptions. Mark each evidenced or unverified.
2. Research each unverified one separately: how leading products decide it, what real data looks like, what users need. Contradicting evidence means redesign. Say gaps out loud.
3. Measure 10 to 20 realistic cases against the real source. Hard numbers, before and after. Save the cases and results next to the work (for Celsus efforts: the effort folder; for repos: `docs/evals/YYYY-MM-DD-<focus>.md`). No record means not verified.
4. Anything customers see or pay for goes to Deep as a decision card with the numbers. Never buried in a default.
5. Within one day of shipping, measure on real traffic, read-only. Report differences from the plan.

## Removing a layer from a live pipeline

Dropping a provider, a paid step or a feature flag out of a pipeline another lane is already
building against. Steps 1 to 5 above still apply; these are the ones a removal adds.

1. **Prove the remaining path carries the result set alone, before removing anything.** Run
   the same realistic cases with the layer forced off and compare output field by field
   against the full run. If a field only the removed layer supplied still needs a value, the
   removal is not safe, and the measurement names which layer has to take it over.
2. **Remove the layer's derived state, not just its call site.** A provider leaves behind
   spend caps and quota counters, capability flags, preflight and estimate fields, result
   columns, cache keys with their TTLs, and the request parameter that turns it on. Anything
   left behind reads as a live feature that silently does nothing, and a cache key left behind
   serves the removed provider's answers as if they were fresh. The absence proof lives in
   `verification-gate-integrity`. The same rule covers a credential deleted through the
   product UI, not just code: taking a provider key out of a settings key store must take the
   rows that key imported with it (mailboxes, records, jobs stamped with that provider), or
   they linger as live-looking rows that do nothing. Anything deliberately left behind, health
   rows and caches above all, is named in the report with what refreshes it and when.
3. **Reset per-run derived state whenever a re-run can change the layer set.** A job re-run
   with fewer layers answers out of the previous run's leftovers unless you clear them, so an
   old network name or company reads as this run's result. Clear at the start of every run,
   then prove it: run once with everything on, run again with everything off, and assert every
   layer reports as not requested.
4. **Ignore unknown parameters instead of rejecting them for the change window.** The
   consumer's already-served bundle keeps sending the removed flag until it redeploys, and a
   422 on a stale parameter turns a cosmetic staleness into a broken screen. Reject only what
   you can prove no running client sends.
5. **Hand the consumer lane the field-level diff, then hold the deploy line.** Removed
   fields, added fields, changed fields and every health flag that moved, written on their
   card, and no further deploy until they confirm they are building against what you shipped:
   a deploy behind their back invalidates the contract you just handed over.
6. **Leave the removed provider's credential in place and name the delete command.** Deleting
   a secret is Deep's action, not a cleanup step; report it as set, unread, delete with this
   command, so it is one decision away without being made for him.

## Routing a paid call through a broker

A broker (treg, or anything shaped like it) picks which vendor answers, on every call. That
makes the price a per-call property of the route rather than a property of the layer.

**Check activation before staging configuration.** Trace the condition that enables each paid capability. A shared broker credential may serve several routes, so leaving it unset does not keep a deferred route safely off if its provider selector is already staged. Keep the feature-specific gate off in both pending and deployed config until Deep approves activation. Verify setting presence by name only and check the live capability response without invoking the paid route. In tests, prove that adding the shared credential alone neither advertises the feature nor calls the provider.

1. **Cap every call, not just the run.** A per-run or per-month spend cap bounds the bill and
   says nothing about what one call costs: the broker climbs to a pricier vendor when the
   cheap ones miss, so one layer can quietly run at ten times its catalog floor. Set a
   ceiling per layer per call, and keep the run cap as the backstop behind it.
2. **Make a tier a named set of ceilings, and refuse on price.** Vendors billed per success
   charge nothing when they are refused, so tightening a ceiling is free and is always the
   right default. Name the tiers, publish each tier's measured cost per record, and put the
   choice in front of Deep rather than picking one in code: a ceiling raised silently is a
   price change nobody approved.
3. **Record cost and hit as separate fields.** A miss can bill, because an identity match
   that found nobody still pays its call fee, so a cost column without a hit column reads as
   money spent for a result. Every layer reports endpoint, serving vendor, status, hit and
   cost on one row, so a report can say which vendor answered and what it charged even when
   it answered nothing.
4. **Never choose the cheapest vendor on price alone.** The same input can come back
   contradictory from two vendors at different prices, and the cheaper one can be the wrong
   one. Who is allowed to answer is a quality floor, and a floor is a default customers live
   with, so it goes to Deep as a decision card carrying both verdicts and both prices. Do not
   encode a quality preference as a routing rule nobody saw.
5. **Take price claims from the broker's live catalog, with its sample count.** Prices for
   the same job spread by three orders of magnitude across vendors, so a remembered number is
   wrong within a quarter. Carry the sample count with every rate you quote: an ok_rate over
   millions of calls and a hit_rate over a hundred samples are not comparable evidence, and
   ok_rate (the answer was well formed) is never hit_rate (the answer found someone).
   Presenting one as the other is the error `defensible-data-counts` exists to catch.
6. **Prove every access path separately.** Single record, bulk file and API are three
   implementations of one contract and they drift: a field seeded in one returns empty in
   another, a layer switch that exists on the query string is missing from the body, and a
   run flag read by the deployed bundle disappears when the flag is renamed. Exercise each
   path against the live host, diff the field sets, and keep serving the old field name
   beside the richer object until the deployed client has moved.

See `references/routed-provider-pricing.md` for the layer-by-layer decision table and how to
read the catalog fields.

Pairs with `verification-gate-integrity` (never report a pass you did not execute) and `cross-model-review` (second reader for the code).
