// UI crawl audit: open every page at every viewport in headless Chrome, take a screenshot,
// and record console errors, failed requests, low-contrast text, clipped labels, unlabelled
// or covered buttons, broken images and sideways overflow. Exits 1 when anything is found.
//
//   node crawl.mjs --base http://localhost:3000 --pages /,/pricing,/about [--out ui-crawl-out]
//   node crawl.mjs --config crawl.json
//
// crawl.json:
//   {"base": "http://localhost:3000",
//    "pages": ["/", "/pricing", {"path": "/app", "name": "app-menu", "click": "#menu-toggle"}],
//    "viewports": [["desktop", 1440, 900], ["tablet", 820, 1180], ["phone", 390, 844, true]],
//    "wait_ms": 2500, "ignore": ["favicon.ico"]}
//
// Needs Node 22+ and Chrome or Chromium (set CHROME=/path/to/chrome if it is not in the usual
// place). No npm packages. Lifted from Champ Studio scripts/ui-audit/run.mjs and made generic.

import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { resolve } from "node:path";
import { HEURISTICS, launch, sleep } from "./cdp.mjs";

const arg = (name, def) => {
  const i = process.argv.indexOf(`--${name}`);
  return i > 0 ? process.argv[i + 1] : def;
};

const cfgPath = arg("config");
const cfg = cfgPath ? JSON.parse(readFileSync(cfgPath, "utf8")) : {};
const BASE = (arg("base") ?? cfg.base ?? "http://localhost:3000").replace(/\/$/, "");
const PAGES = (arg("pages")?.split(",") ?? cfg.pages ?? ["/"]).map((p) =>
  typeof p === "string" ? { path: p } : p,
);
const VIEWPORTS = cfg.viewports ?? [
  ["desktop", 1440, 900, false],
  ["tablet", 820, 1180, true],
  ["phone", 390, 844, true],
];
const WAIT = Number(arg("wait", cfg.wait_ms ?? 2500));
const IGNORE = cfg.ignore ?? [];
const OUT = resolve(arg("out", cfg.out ?? "ui-crawl-out"));
mkdirSync(`${OUT}/shots`, { recursive: true });

const slug = (s) => s.replace(/^\/+|\/+$/g, "").replace(/[^a-zA-Z0-9]+/g, "-") || "home";
const page = await launch(OUT);
const report = [];

for (const [label, w, h, mobile = false] of VIEWPORTS) {
  await page.size(w, h, Boolean(mobile));
  for (const p of PAGES) {
    const name = `${label}-${p.name ?? slug(p.path)}`;
    page.drain();
    await page.goto(BASE + p.path, WAIT);
    if (p.click) {
      await page.js(`document.querySelector(${JSON.stringify(p.click)})?.click(), true`);
      await sleep(800);
    }
    await sleep(500);
    const heur = (await page.js(HEURISTICS)) ?? {};
    await page.shot(`${OUT}/shots/${name}.png`);
    const errors = page.drain().filter((e) => !IGNORE.some((x) => e.includes(x)));
    report.push({ name, url: BASE + p.path, viewport: [w, h], errors, ...heur });
  }
}

writeFileSync(`${OUT}/report.json`, JSON.stringify(report, null, 1));
let problems = 0;
for (const r of report) {
  const issues = r.issues ?? [];
  const bad = r.errors.length + issues.length + (r.overflowX ? 1 : 0);
  problems += bad;
  console.log(`${bad ? "FAIL" : "ok  "} ${r.name.padEnd(30)} errors=${r.errors.length} issues=${issues.length}${r.overflowX ? ` overflowX (${r.docW}>${r.vw})` : ""}`);
  for (const e of r.errors) console.log(`    ${e}`);
  for (const i of issues) console.log(`    ${JSON.stringify(i)}`);
  for (const o of r.offenders ?? []) console.log(`    overflow: ${JSON.stringify(o)}`);
}
console.log(`\n${report.length} states, ${problems} problem(s). Screenshots: ${OUT}/shots`);
page.close();
process.exit(problems ? 1 : 0);
