# Financial evidence rules

Domain depth for `agent-first-products` when a product touches invoices, purchase
orders, payments, withholding, aging or tax guidance. The skill's build order still
gates these features; these are the rules they carry.

## Money is integers, end to end

- Parse amounts into integer minor units (paise, cents) as strings or BigInt at the
  boundary, never into binary floats: 0.1 + 0.2 is not 0.3 in floats, and a ledger
  that drifts by one minor unit is a defect no display rounding excuses.
- Reject at validation anything that is not a plain decimal of at most two fraction
  digits: `1,000`, `1e3`, `-1`, `0.001`, or a token with an embedded newline. Do not
  sanitize a malformed amount into something that looks right.
- Ship a one-minor-unit test: plant a difference of exactly one paisa or cent and
  assert it is detected exactly. If that test cannot pass, no chart or dashboard
  deserves to be built on the numbers.

## Missing evidence is not zero

- Absent withholding, remittance or statement evidence is `null` in the result plus
  its own exception code. Coercing it to 0 silently reconciles records that were
  never compared.
- Sum known values only. If a column has no known values, its total stays `null`,
  not `0`. Show "Missing evidence" in both the chart and CSV total row. Keep a known
  zero numeric, and label sums of incomplete inputs as partial so they do not read
  like complete balances. Test all-missing, mixed and known-zero cases against both
  API and export.
- Keep three quantities as separate fields: observed (what a document states),
  calculated (what our arithmetic derives), confirmed (what both sides agree). Only
  the first two may be produced automatically.
- Every figure carries its source: document kind plus row or line reference into a
  normalized, numbered evidence bundle. A figure with no citation cannot enter a
  review queue, and two documents claiming one row is a validation error, not a
  merge.

## Matching stops at the boundary

- Reconcile only within one entity, one currency and one explicit key (invoice or
  PO reference). A mismatch on any of the three stops the match with an error; it is
  never closest-match-wins.
- Ambiguous keys, duplicate rows and unmatched lines go to review as exceptions,
  never auto-resolved: the expensive failure is a confident wrong pairing.
- Return an explicit authority field (for example `analysis_only`) on every result,
  and keep issuance, filing, payment, bank-detail changes and ERP writes out of the
  tool surface entirely. Capability absent beats capability denied.

## The model narrates; it never computes

- Totals, grouping, variance and matching come from deterministic code with tests. A
  model may explain an approved aggregate in words; it may not produce, select,
  round or re-derive a figure, choose a tax treatment, or decide which rows feed an
  aggregate.
- Charts read the same result object the export writes, so the picture and the
  downloaded figures cannot disagree.

## Tax guidance carries its citation or it abstains

- Every tax statement carries: official source (department portal or notification),
  statute or section, entity, jurisdiction, applicable period, effective dates, and
  the version or date it was read. Income-tax TDS, GST TDS and GST are distinct
  regimes and never merged into one answer.
- If the source, applicability or effective period cannot be established from the
  approved sources, abstain and route to the named human approver (finance
  controller or CA). Never adopt a rate from model memory or a third-party blog.
- Keep sources to an allowlist of official portals; a general web search result is
  not a tax source.

## Release order for finance features

1. Fixture-only deterministic core carrying the one-minor-unit test: no UI, no model,
   no uploads.
2. Review queue with citations over fictional data.
3. Charts and exports generated from the same result object. Before a fixture-only
   app is reachable by users, enforce a server-side allowlist of approved synthetic
   files or hashes before persisting rows. A sample-mode banner cannot stop real data
   from being uploaded.
4. Real uploads, then any model call, each gated separately: named approver,
   retention rule for original files, capped spend, and a denial proof for
   cross-entity access attempted by record id, download url, background job and
   retrieval, not just by UI navigation.