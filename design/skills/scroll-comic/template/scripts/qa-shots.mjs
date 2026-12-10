// Screenshots at desktop and phone sizes through the whole scroll, plus page errors.
// Run: NODE_PATH=$(npm root -g) node scripts/qa-shots.mjs dist/index.html
import { chromium } from "playwright"
import path from "node:path"
const file = "file://" + path.resolve(process.argv[2] || "dist/index.html")
const b = await chromium.launch()
for (const [tag, w, h] of [["d", 1440, 900], ["m", 390, 844]]) {
  const pg = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 1 })
  const errs = []; pg.on("pageerror", e => errs.push(String(e)))
  await pg.goto(file); await pg.waitForTimeout(3000)
  for (const f of [0, 0.12, 0.24, 0.45, 0.5, 0.76, 0.9, 1]) {
    await pg.evaluate(f => { const s = document.querySelector(".isc-scroll"); s.scrollTop = f * (s.scrollHeight - s.clientHeight) }, f)
    await pg.waitForTimeout(1400)
    await pg.screenshot({ path: `s_${tag}_${f}.jpg`, type: "jpeg", quality: 60 })
  }
  console.log(tag, errs.length ? errs : "no errors")
}
await b.close()
