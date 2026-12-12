// Checks the Sound on button: music starts, the open caption's voice plays, a later caption speaks.
// Run: NODE_PATH=$(npm root -g) node scripts/qa-sound.cjs dist/index.html
const { chromium } = require("playwright")
const path = require("node:path")
const file = "file://" + path.resolve(process.argv[2] || "dist/index.html")
;(async () => {
  const b = await chromium.launch({ args: ["--autoplay-policy=no-user-gesture-required"] })
  for (const [w, h] of [[1440, 900], [390, 844]]) {
    const pg = await b.newPage({ viewport: { width: w, height: h } })
    const errs = []; pg.on("pageerror", e => errs.push(String(e)))
    await pg.goto(file); await pg.waitForTimeout(3000)
    await pg.click(".isc-snd"); await pg.waitForTimeout(800)
    const playing = () => pg.evaluate(() => Array.from(document.querySelectorAll("audio")).map((a, i) => (a.paused ? "" : i + (a.loop ? "(loop)" : ""))).filter(Boolean).join(" "))
    console.log(w, "after tap:", await playing(), "| button:", await pg.textContent(".isc-snd"))
    await pg.evaluate(() => { const s = document.querySelector(".isc-scroll"); s.scrollTop = 0.48 * (s.scrollHeight - s.clientHeight) })
    await pg.waitForTimeout(2000)
    console.log(w, "at 0.48:", await playing(), errs.length ? errs : "no errors")
  }
  await b.close()
})()
