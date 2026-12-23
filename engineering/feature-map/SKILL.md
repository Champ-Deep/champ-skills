---
name: feature-map
description: Use when an app needs a FEATURE_MAP.md or a check done the way a user would.
tags: [proof-first, verification, testing]
---

# Feature map

Rule 2 of `proof-first`: tests and type checks passing do not prove a change does what Champ meant. Using it the way a person would does. A `FEATURE_MAP.md` lists every feature from the user's side, so "that thing in the left sidebar" needs no guessing, and says how a person proves each one works.

## What the file holds

- One line on who uses the app and where it runs, the command that starts it locally, and where test accounts live (never the secrets themselves).
- A table, one row per feature: **Area**, **Feature** (the words on the screen), **Where** (route or screen), **How a person checks it** (open X, do Y, see Z), **One-way door** (send, delete, pay, publish, with its guard today or "none"), **Proof for a PR** (what a PR touching it must show).
- A closing list, **Proof of done for this app**: the screenshots, requests and runs any PR in this repo owes.

Seven repos have one on their proof-first branch: ChampOracle, ChampHarbinger, deependhq-site, Event Scout, ChampBeam, Intent Bot and ChamPDF. champ-skills has none; its CLAUDE.md says what proof a skill change owes. The seven were drafted from code on 7 Dec 2026 and say so at the top until each check has been run once.

## Drafting a map

1. Read routes, navigation, screens, API handlers and scheduled jobs. Write each feature in the words the user sees.
2. Mark every row that sends, deletes, pays or publishes, with its guard today: a confirm step, an approval queue, a cap, or none. Rows with none go to `one-way-doors`.
3. Write the check as steps a stranger could follow on a local or preview build, never production for a door.
4. Put "drafted from code, not yet run" at the top until someone has run every check once, then replace it with the date it was run.

## Running the check

1. Start the app the way its README says, or open the PR's preview build.
2. Walk the rows the change touches. For screens: `visual-verify` `shoot.py` at 1440 and 390 and look at every shot. For APIs: the exact request and response. For jobs: one real run on test data with its counts.
3. Save the steps that worked as a script beside the map (`tests/proof/<area>.spec.ts`, or a shell script of `curl` calls) and link it from the row, so the next check runs the same way.
4. Put the shots and output in the PR's Proof section and name the rows you walked.

## Keeping it true

- A PR that adds a screen, a feature or a door adds its row in the same PR.
- A PR that changes how a feature is used updates the row's check.
- When a check stops matching the app, fix the map before you fix anything else: a wrong map makes every later proof wrong.
