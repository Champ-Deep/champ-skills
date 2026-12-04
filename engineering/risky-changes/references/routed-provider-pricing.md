# Routed provider pricing: which layer answers what, and how to read the catalog

Depth for the `risky-changes` section "Routing a paid call through a broker". The prices below
illustrate a SPREAD, read straight from a broker's public catalog in one session. Never quote
them without re-reading: the catalog endpoint takes no auth and costs nothing, so a
remembered price is a choice not to look.

## Read the catalog, do not remember it

```bash
curl -s https://treg.to/catalog/endpoints/<agent-id>      # one endpoint: cost, observed rates
curl -s "https://treg.to/catalog/search?q=reverse+phone"  # discovery across agents
```

Fields that matter, and what each one is allowed to claim:

| field | claims | must never be presented as |
|---|---|---|
| `cost.usd` | floor price for this route | what one call actually cost: the response's own charge header is the real number |
| `observed.ok_rate` | share of calls that returned a well-formed answer | share that found the person, company or address |
| `observed.hit_rate` | share that found a match | a price or a reliability claim |
| `observed.samples` | denominator behind both rates | an afterthought: without it two rates are not comparable |
| serving vendor header | which vendor answered this call | which vendor usually answers |

A rate quoted without its sample count is an anecdote. Rates with different denominators and
different meanings go in separate columns or separate sentences, never averaged and never
shown as one number.

## Layer decision table

| question being asked | layer | why this one |
|---|---|---|
| Is it a real number, is it mobile, which country | offline parse (libphonenumber family) | free, instant, no network; structurally invalid rows never reach a paid call |
| Which carrier, ported or not, line type, area, live or dead | network lookup (cheapest HLR-class route) | a network answer and a live-reachability answer return the same fields at roughly a quarter of the price; buy reachability only when handset state changes the decision |
| Whose number is this | reverse phone, cheapest vendor first | the cheapest identity source; a miss is free and coverage-limited, so a miss means no coverage, not no person |
| Will this mailbox accept mail | email verify | near the broker floor with a very large sample behind its rate |
| What email belongs to this person | email find | the direction that costs real money: floor under a cent, ceiling tens of cents when a provider answers |
| What company is this (industry, size, domain) | company enrich | firmographics; the layer most likely to climb in price |
| Who is this person (title, seniority) | person enrich | can bill for a no-match, so always report it with a hit flag |

Staging order is price order: offline, network, reverse, email, enrich, live reachability last.
An expensive layer that a cheaper one already answered is not run.

## The spread to expect

In one catalog read: email verify at the floor with millions of samples; two reverse vendors
at 0.000495 and 0.90 for the same job (hit rates 0.279 and 0.190, samples 8,088 and 121);
network versus live-reachability for one number at 0.003304 and 0.013216; enrich routes from
under a cent to 0.28. The lesson is the shape, not the digits: pick every route from the live
table, and treat a gap larger than 10x between two routes doing the same job as a reason to
check what the expensive one adds before you buy it.

## Tier table

A tier is a set of per-call ceilings. Publish the measured cost per record beside each:

| tier | buys | measured cost per full record |
|---|---|---|
| `cheap` | network phone, email check, reverse on hit, enrichment ceiling held below where firmographics land | fractions of a cent |
| `standard` (default) | the same, with enrichment allowed up to the price of a mid-tier firmographics hit | a few cents |
| `premium` | enrichment at the catalog ceiling, global reverse, paid email find | tens of cents to a dollar |

Show both ends of a run's estimate, floor and ceiling, plus the run's hard stop, in the place
where the user presses run rather than in the invoice.
