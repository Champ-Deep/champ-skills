# Retention review spec

Concrete building blocks for a Champions Group retention review. Adapt counts and wording; keep the gating and anonymity rules from SKILL.md.

## Workbook columns and formulas

| Column | Content | Rule |
|---|---|---|
| A Month | 12 rows, Dec of prior year through Nov of current year, plus a `12 months` summary row | static |
| B Opening staff | input | blank until HR data arrives |
| C Closing staff | input | blank until HR data arrives |
| D Voluntary exits | input | blank until HR data arrives |
| E Average staff | `IF(G=Ready, AVERAGE(B:C), "")` | never computes on bad rows |
| F Exit rate | `IF(G=Ready, D/E, "")`, percent format | never computes on bad rows |
| G Data check | `Missing` (COUNT of B:D < 3), `Check inputs` (negative, non-integer, or B+C=0), `Check opening` (C of prior row <> B), else `Ready` | annual row requires all 12 `Ready` |

Summary row: opening = first month B, closing = last month C, exits = SUM of D, average staff = AVERAGE of monthly E, annual rate = total exits / mean monthly average. Format the annual row distinctly from entry cells so calculated totals never look editable.

Add a second sheet with: what exists in the vault today, the exact HR request (month, opening, closing, voluntary exits, source, scope), population rules (count each payroll employee once; exclude contractors, interns, internal moves, layoffs, dismissals, retirement), and the reconciliation rule (closing must equal next opening; never force a match).

## Survey page (one printed sheet)

- Header: company name, `EMPLOYEE SURVEY / 01`, rule. Title as a question: what would make you stay.
- Consent line: voluntary, skip any question, ticks only, leave off name and team.
- Likert grid, 5 rows: finish work in usual hours; knew which tasks mattered most; manager helped when stuck; could see a path to grow; comfortable raising a concern. Columns: strongly disagree to strongly agree, tick boxes per cell.
- Stay intention: very unlikely to very likely, still here in six months.
- Single forced choice (one change): workload, clearer priorities, manager support, growth, pay or benefits, flexibility, recognition, something else, no change needed, prefer not to answer.
- Return box: fold and drop in the sealed box, no photos or email, results shared only when at least 10 people answer a question.

## Suppression cheat sheet

| Situation | Action |
|---|---|
| Question has < 10 valid answers | do not report the distribution |
| Any category or derivable total < 5 | combine with a neighbouring category or suppress |
| Request for site, team or manager breakdown | decline; pool across sites |
| Respondent asks who said what | decline; only pooled tallies exist |
| Blank / multiple marks / prefer not to answer | excluded from the denominator, not counted as a category |

Valid answers are the denominator per question, never total respondents; state that in the report.
