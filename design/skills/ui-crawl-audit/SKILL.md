---
name: ui-crawl-audit
description: >-
  Use when a running web app or site needs a mechanical sweep before release: every page at desktop, tablet and phone sizes in headless Chrome, with screenshots and a JSON report of console errors, failed requests, low-contrast text, clipped labels, unlabelled or covered buttons, broken images and sideways overflow. No npm packages, only Node 22 and Chrome. Feeds visual-verify and responsive-viewport-qa, which still require looking at the screenshots. Lifted from the archived Champ Studio app (Dec 2026).
version: 1.0.0
author: Deep / Claude
license: proprietary
---

# UI crawl audit

A repeatable crawl that catches the problems people notice first and agents miss: a red console, a 404 behind a button, grey text on grey, a label cut off at phone width, a button something else sits on top of. It exits non-zero when it finds anything, so it can gate a release or run in CI.

It does not judge design. After it passes, still open the screenshots and look, as `visual-verify` and `responsive-viewport-qa` require.

## Run it

Start the app, then:

```bash
node scripts/crawl.mjs --base http://localhost:3000 --pages /,/pricing,/about
node scripts/crawl.mjs --config crawl.json --out ui-crawl-out
```

`crawl.json` for anything more than a page list:

```json
{
  "base": "http://localhost:3000",
  "pages": ["/", "/pricing", {"path": "/app", "name": "app-menu-open", "click": "#menu-toggle"}],
  "viewports": [["desktop", 1440, 900], ["tablet", 820, 1180, true], ["phone", 390, 844, true]],
  "wait_ms": 2500,
  "ignore": ["favicon.ico"]
}
```

- `click` runs one `document.querySelector(...).click()` after load, for a menu, tab or dialog state.
- The fourth viewport value turns on mobile emulation (touch, mobile viewport rules).
- `ignore` drops error lines containing any of these strings (a known third-party 404, for example). Keep it short; every entry hides a real failure from the next person.
- Output: `ui-crawl-out/shots/<viewport>-<page>.png` and `ui-crawl-out/report.json`. Each line of the summary is `ok` or `FAIL` with the issues under it.

Needs Node 22 or newer and Chrome or Chromium. Set `CHROME=/path/to/chrome` when it is not at the usual place (macOS Applications folder, the Windows Program Files path, or `google-chrome` on Linux). Run against your own local or staging build, never against a site you do not run.

## What each finding means

| Finding | Meaning | Usual fix |
|---|---|---|
| `EXCEPTION`, `CONSOLE.error`, `LOG` | Script error or logged error on the page | Fix the code; warnings are listed too |
| `HTTP 4xx/5xx`, `NETFAIL` | A request the page made failed | Wrong route, missing asset, server error |
| `low-contrast` | Text contrast under 2:1 against its background (a hard floor, below WCAG AA) | Darken or lighten the text; for AA run `visual-verify` |
| `clipped` | A button, label, heading, tab or badge is wider than its box with no ellipsis | Let it wrap, shorten the copy or add `text-overflow: ellipsis` |
| `unlabelled-button` | A button with no text, aria-label or title | Add `aria-label` |
| `unclickable` | Something covers the centre of a visible button or link | Fix z-index or the overlay; `covered_by` names the culprit |
| `broken-img` | An image failed to load | Fix the path |
| `overflowX` | The page scrolls sideways at this width; `offenders` lists the elements that stick out | Constrain widths, wrap tables, use `min-width: 0` in flex rows |

Contrast is measured against the nearest solid background; text over a background image is skipped, so check those by eye.

## In a project

Copy `scripts/crawl.mjs` and `scripts/cdp.mjs` into the repo (Champ Studio kept them at `scripts/ui-audit/`) with a `crawl.json`, and add one line to the README so the next release runs it too. For CI, install Chrome in the job and fail the build on a non-zero exit.

## Status

Lifted from `scripts/ui-audit/run.mjs` and `cdp.mjs` in the private repo `Champ-Deep/Champ-Studio`, where it crawled 30 app and editor states clean on 2 Nov 2026. Made generic here (any base URL, page list and viewports). In this environment the scripts pass `node --check` and fail cleanly with a clear message when Chrome is missing; a full crawl was not run because no Chrome was installed.
