// Records a scroll-through video: slow through each caption, quicker between beats.
// Run: NODE_PATH=$(npm root -g) node scripts/record.cjs dist/index.html phone   (or desktop)
// Phone records at 540x960; upscale after:
//   ffmpeg -i rec_phone/*.webm -vf scale=1080:1920:flags=lanczos -c:v libx264 -crf 18 -pix_fmt yuv420p comic_phone.mp4
// Recording with deviceScaleFactor > 1 fills only a quarter of the frame, so do not.
const { chromium } = require("playwright")
const path = require("node:path")
const file = "file://" + path.resolve(process.argv[2] || "dist/index.html")
const tag = process.argv[3] || "phone"
const size = tag === "desktop" ? [1440, 900] : [540, 960]
;(async () => {
  const b = await chromium.launch()
  const ctx = await b.newContext({ viewport: { width: size[0], height: size[1] }, recordVideo: { dir: "rec_" + tag, size: { width: size[0], height: size[1] } } })
  const pg = await ctx.newPage()
  await pg.goto(file)
  await pg.waitForTimeout(3500)
  await pg.evaluate(async () => {
    const s = document.querySelector(".isc-scroll")
    const max = s.scrollHeight - s.clientHeight
    // [scroll fraction, seconds to get there]
    const legs = [[0.06, 2.5], [0.14, 3], [0.22, 3], [0.27, 3.5], [0.43, 4], [0.48, 3.5], [0.55, 3.5], [0.69, 4], [0.74, 3.5], [0.81, 3.5], [0.96, 4.5], [1, 1.5]]
    let from = 0
    for (const [to, sec] of legs) {
      const t0 = performance.now()
      await new Promise(res => {
        const step = () => {
          const k = Math.min(1, (performance.now() - t0) / (sec * 1000))
          const e = k < 0.5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2
          s.scrollTop = (from + (to - from) * e) * max
          k < 1 ? requestAnimationFrame(step) : res()
        }
        requestAnimationFrame(step)
      })
      from = to
      await new Promise(r => setTimeout(r, 600))
    }
  })
  await pg.waitForTimeout(3500)
  await ctx.close()
  console.log(tag, "recorded")
  await b.close()
})()
