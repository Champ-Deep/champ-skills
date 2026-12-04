# Secret scanning in git history

A credential is usually committed once and then deleted, so a clean working tree proves nothing about exposure. History is the evidence, and the repository's own allowlist decides what a CI scan will ever show you. The whole procedure is read-only: it writes no report into the target and changes no ref.

## Procedure

1. **Take the repo's own config from the branch that defines it.**
   ```bash
   git show origin/main:.gitleaks.toml > /tmp/<repo>-gitleaks.toml
   ```
   A root `.gitleaks.toml` is an allowlist tuned to that repo's known-public values. Use it for pass A; the tool's default config instead turns every publishable key into a hit and buries the rest.
2. **Pass A, with the repo allowlist, over every ref.**
   ```bash
   gitleaks git --redact=100 --no-banner -c /tmp/<repo>-gitleaks.toml \
     --log-opts="--all" --report-format json --report-path <out>-allowed.json .
   ```
   `--all` matters: a secret committed on a side branch stays reachable after that branch is deleted, so scanning the default branch alone misses it.
3. **Pass B, no `-c` (tool default config), same refs, second report file.** Pass A is what CI would have shown; pass B is what anyone with the raw history sees. Both are required because they answer different questions, and only their difference is interesting.
4. **State the denominator with any clean claim.** The tool prints its own `commits scanned`, and it is not the same number as `git rev-list --all --count` or `git rev-list --all --no-merges --count`. Put all three next to the verdict so "no leaks found" is falsifiable.
5. **Dedupe by value, not by line count.** Dozens of hits across dozens of pages can be one publishable key repeated by the page template. Report `distinct keys` and `lines carrying them` as two separate numbers; a raw hit count never stands in for a key count.
6. **Classify before calling anything a finding.** Publishable, visitor-side identifiers (site keys, publishable keys) are not secrets even when they trip a rule; they explain hit volume. A `whsec_`, provider `_key`, or token-shaped value in a test fixture is not automatically fake: check that the fixture is never used as a live credential before clearing it. A fixture value that a real code path would send is a finding.
7. **Line-level allowlists are a blind spot, so pass B is not optional.** An allowlist entry with `regexTarget = "line"` suppresses the whole line, which hides a second secret sharing that line with an allowed value. Match every pass-B hit on an allowlisted path to the specific key the allowlist claims; if the line carries two values, the allowlist is too broad and the finding stands.
8. **Never print a secret, and never rewrite history to fix one.** `--redact=100` on every run, and pattern-redact (`s/([A-Za-z0-9_-]{5})[A-Za-z0-9_-]{12,}/\1[REDACTED]/`) on anything quoted from `git show`. Rotating an exposed credential, rewriting history, or changing repository visibility are decisions for Deep: report them, do not perform them inside a scan.

## Scope note

A history scan answers "was a secret ever committed to this repository". It cannot answer whether an exposed credential was used, whether a provider has since revoked it, or whether a third-party vendor stored what the page sent it. Those are `needs_validation` items with an owner-observed plan, not gaps the scan can close.
