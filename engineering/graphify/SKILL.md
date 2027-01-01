---
name: graphify
description: >
  Map a large codebase into a local graph, then ask it what depends on what. Use when the user says graphify
  or asks for a knowledge graph, when a change in a large repo (about 500 code files or more) could break
  callers that a text search would miss, or when a new agent needs an overview of a large unfamiliar repo.
  Not for finding one name, reading one file or a small repo, where a plain text search is quicker.
---

# Graphify

Graphify reads source code on your own machine and builds a graph of files, functions and the links between
them. You can then ask for the path between two parts, or what a change would reach.

Checked against version 0.9.140 on 2 January 2027. It changes almost daily, so run `graphify --help` when a
command here fails.

## First decide whether it is worth it

| Situation | Do this |
|---|---|
| You know the name you want | Plain text search |
| Fewer than about 500 code files | Plain text search, then read the files |
| "What breaks if I change this?" in a large repo | Graphify |
| First day in a large repo | Graphify once, then read its report |

The 500 figure is our own starting point, not a measured limit.

**Measured on one of our own TypeScript projects, 2 January 2027** (1,938 files mapped in about 25 seconds, no model).
We compared both tools with the exact list of files that use a function, for 45 functions, one step away:

| | Plain text search | Graphify `affected` |
|---|---|---|
| Files found, unique names (30 functions) | 96 of 96 | 84 of 96 |
| Wrong files listed, unique names | 26 | 0 |
| Files found, names used in several places (15 functions) | 86 of 86 | 82 of 86 |
| Wrong files listed, names used in several places | 51 | 2 |

So Graphify gives a shorter and cleaner list, and plain search never missed a file. **Before you delete or change a
function, run both.** The files Graphify missed loaded the function with `await import(...)` or called it through
an object, which is common in tests. We did not measure links two or more steps away.

## Install

Installing is a change to the machine, so get the user's yes first. The package name has two y's.

```bash
uv tool install graphifyy
```

Extras, only when needed: `"graphifyy[pdf]"`, `"graphifyy[office]"`, `"graphifyy[svg]"`, `"graphifyy[sql]"`, `"graphifyy[mcp]"`.
Keep the quotes. Without the `sql` extra, `.sql` files are left out of the map.
There is no `[grammars]` extra any more.

**Skip these unless the user asks for them by name:**

- `graphify install`, which writes instructions into the assistant's own settings.
- `graphify hook install`, which rebuilds the graph on every commit.
- The hosted service at graphify.com, which needs access to the repository.

## Map the code, locally

```bash
export GRAPHIFY_BACKEND=none
graphify extract . --code-only
graphify cluster-only .          # writes the report and the HTML map
```

Keep `GRAPHIFY_BACKEND=none` set for both. Without it, the second command may send part names to a model.

`--code-only` reads code on this machine with no model and no key. Without it, documents, PDFs and images are
sent to whichever model provider has a key set in the environment. Never run it that way on client or private
documents without the user's yes.

Results go to `graphify-out/`. Add that folder to `.gitignore` before you commit anything.

## Ask it

```bash
graphify affected "sendEmail"                 # what a change here could break
graphify affected "src/mail.ts::sendEmail"    # the same, when several files share the name
graphify path "UserService" "DatabasePool"    # how two parts connect
graphify explain "RateLimiter"                # one part and its neighbours
graphify query "what connects auth to the database?"
graphify update .                             # after the code changes
```

Each link carries a label. `EXTRACTED` was read in the source. `INFERRED` and `AMBIGUOUS` are guesses, so open
the file before you act on one. A missing link does not prove that nothing depends on the code: names built
at run time, settings files and calls between services often do not show.

`graphify god-nodes` lists the parts with the most links. `graphify export` also writes `wiki`, `svg`, `graphml` and
`neo4j`.

## Use it from an agent's tools

`graphify install` does not connect the MCP server. Install `"graphifyy[mcp]"`, then register `graphify-mcp`
with the path to `graph.json` in the agent's own settings. Changing those settings needs the user's yes.

## Put a map in the Celsus vault

After a map exists, turn it into Obsidian notes:

```bash
graphify export obsidian --dir <vault>/Atlas/GraphifiedRepos/<project>
```

It writes one note per part, so use it only on a small graph and always in a new folder. Keep the vault lean: the
report and the map go in, the code does not.

## Before you show anyone the picture

The HTML map is visual output. Open it at 390 and 1440 pixels wide and look at the screenshots, following the
`visual-verify` skill. If no browser is available, say that the picture was not checked.
