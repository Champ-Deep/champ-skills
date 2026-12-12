"use client"

import * as React from "react"

/**
 * Inkwell Scroll Comic (LakeB2B pixel edition)
 *
 * A comic you read by scrolling. Three panels, one camera. The first panel opens like
 * a page, the camera pulls back, close-up insets slide in from the sides and captions
 * type themselves as you scroll. The face inset grows into the next panel while the
 * old one tilts away, and the camera finally pushes into the red dot of the third
 * panel, which floods the page and becomes the last screen.
 *
 * Adapted from the Inkwell Scroll Comic: LakeB2B colours, pixel title type, per-image
 * overrides (images), panel labels (labels) and an outro tagline (tagline).
 * DOM + CSS only. No dependencies beyond react.
 */

export type ComicLink = { label: string; href: string }
export type ComicImage = "walk" | "face" | "steps" | "moon" | "hand" | "boot"

export type InkwellScrollComicProps = {
  /** Height of the frame. Give it a definite length. */
  height?: number | string
  /** The title inked into the first panel's sky. */
  name?: string
  /** Captions, in reading order (six of them). */
  captions?: string[]
  /** The line on the last, red screen. */
  outro?: string
  /** The small line under the outro. */
  tagline?: string
  /** The one filled call to action, top right. */
  cta?: ComicLink
  /** Base URL of the image set. */
  assets?: string
  /** Per-image URLs (bundled imports, data URIs). They win over assets. */
  images?: Partial<Record<ComicImage, string>>
  /** Optional sound: one voice line per caption (null for none) and a looping ambient track. Off until the reader taps Sound on. */
  audio?: { voices?: (string | null)[]; music?: string; musicVolume?: number }
  /** Accessible descriptions of the three panels. */
  labels?: Partial<Record<"walk" | "face" | "steps", string>>
  className?: string
}

const PAPER = "#f3efe6"
const INK = "#011a6b"
const OCHRE = "#ffb703"
const RED = "#e8033a"
const CREAM = "#fff8e8"

const FONT_HREF = "https://fonts.googleapis.com/css2?family=Press+Start+2P&family=Montserrat:wght@500;800&display=swap"
const PIXEL = '"Press Start 2P", "Courier New", monospace'
const TYPE = '"Montserrat", system-ui, sans-serif'
const IMG = "https://kedhar-components.pages.dev/inkwell-scroll-comic/"
const FILES: Record<ComicImage, string> = {
  walk: "panel-walk.webp", face: "panel-face.webp", steps: "panel-steps.webp",
  moon: "moon.webp", hand: "inset-hand.webp", boot: "inset-boot.webp",
}

const DEFAULT_CAPTIONS = [
  "Episode 01. Max Mailer has 800 million contacts.",
  "Lina runs data.",
  "Max wants to email everyone.",
  "Lina has a better plan.",
  "She finds the few who are buying.",
  "One red dot is all you need.",
]
const DEFAULT_LABELS = {
  walk: "Panel one: the office",
  face: "Panel two: a close-up",
  steps: "Panel three: the red dot",
}

/* Image sizes and the points the camera cares about, in image fractions. */
const WALK = { w: 1536, h: 1024, fx: 0.5, fy: 0.45 }
const FACE = { w: 1024, h: 1536, fx: 0.45, fy: 0.28 }
const STEPS = { w: 1536, h: 1024, fx: 0.5, fy: 0.55 }
/* in panel 3: the moon layer's box, and the red disc (centre and radius) */
const MOON = { x: 596 / 1536, y: 19 / 1024, s: 341 / 1536 }
const DISC = { x: 0.5717, y: 0.6, r: 0.016 }

// #region timeline
export const iscClamp = (v: number, a = 0, b = 1) => Math.min(b, Math.max(a, v))
/** 0 before a, 1 after b, linear between. */
export const iscSpan = (p: number, a: number, b: number) => iscClamp((p - a) / (b - a))
export const iscEaseOut = (t: number) => 1 - Math.pow(1 - t, 3)
export const iscEaseInOut = (t: number) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2)
export const iscLerp = (a: number, b: number, t: number) => a + (b - a) * t
/** Frame-rate independent smoothing factor for a time constant tau (s). */
export const iscDamp = (dt: number, tau: number) => 1 - Math.exp(-dt / tau)
/** How many characters of a caption are typed at progress t. */
export const iscTyped = (len: number, t: number) => Math.round(len * iscClamp(t))

/** Scroll beats, as fractions of the track. Exits finish before the next entrance. */
export const ISC_BEATS = {
  pullBack: [0, 0.1],
  cap: [[0, 0.05], [0.19, 0.25], [0.42, 0.47], [0.47, 0.53], [0.68, 0.73], [0.75, 0.8]],
  handIn: [0.07, 0.13],
  faceIn: [0.14, 0.2],
  aOut: [0.28, 0.38],
  faceGrow: [0.3, 0.42],
  bOut: [0.55, 0.61],
  cIn: [0.6, 0.68],
  moonRise: [0.61, 0.74],
  bootIn: [0.71, 0.77],
  push: [0.8, 0.93],
  flood: [0.88, 0.95],
  outro: [0.94, 0.995],
} as const

/**
 * Camera: where an image of size (iw, ih) sits inside a frame (fw, fh) when it covers
 * the frame at zoom z, with its focal point (fx, fy) as near the frame's centre as the
 * edges allow. Returns the image's box in frame pixels.
 */
export function iscCover(iw: number, ih: number, fw: number, fh: number, z: number, fx: number, fy: number) {
  const s = Math.max(fw / iw, fh / ih) * z
  const w = iw * s, h = ih * s
  const x = iscClamp(fw / 2 - fx * w, fw - w, 0)
  const y = iscClamp(fh / 2 - fy * h, fh - h, 0)
  return { x, y, w, h }
}
// #endregion

const ISC_CSS = `
.isc-root { position: relative; width: 100%; overflow: hidden; font-family: var(--isc-type); }
.isc-root *, .isc-root *::before, .isc-root *::after { box-sizing: border-box; }
.isc-scroll { position: absolute; inset: 0; overflow-y: auto; overflow-x: hidden; overscroll-behavior: contain; scrollbar-width: none; }
.isc-scroll::-webkit-scrollbar { display: none; }
.isc-track { position: relative; width: 100%; }
.isc-stage { position: sticky; top: 0; width: 100%; overflow: hidden; perspective: 1400px; }
.isc-grain { position: absolute; inset: 0; pointer-events: none; opacity: 0.5; background-image: radial-gradient(rgba(1,26,107,0.07) 1px, transparent 1px); background-size: 3px 3px; }
.isc-nav { position: absolute; left: 0; right: 0; top: 0; height: 64px; display: flex; align-items: center; justify-content: flex-end; gap: 18px; padding: 0 var(--isc-g); z-index: 60; }
.isc-ch { font-size: 12px; letter-spacing: 0.04em; color: var(--isc-ink); opacity: 0.75; transition: color 0.5s; }
.isc-cta { display: inline-flex; align-items: center; gap: 10px; height: 38px; padding: 0 18px; border: 1.5px solid var(--isc-ink); background: var(--isc-ink); color: var(--isc-paper); font-family: var(--isc-type); font-weight: 500; font-size: 14px; text-decoration: none; border-radius: 2px; box-shadow: 3px 3px 0 var(--isc-ochre); transition: transform 0.35s cubic-bezier(.2,.8,.2,1), box-shadow 0.35s cubic-bezier(.2,.8,.2,1); }
.isc-cta:hover, .isc-cta:focus-visible { transform: translate(-1px,-1px); box-shadow: 5px 5px 0 var(--isc-ochre); }
.isc-cta:focus-visible { outline: 2px solid var(--isc-ochre); outline-offset: 3px; }
.isc-panel { position: absolute; left: 0; top: 0; transform-origin: 50% 0%; }
.isc-frame { position: absolute; inset: 0; overflow: hidden; background: var(--isc-ink); border: 3px solid var(--isc-ink); box-shadow: 0 1px 0 rgba(0,0,0,0.04), 0 18px 40px -24px rgba(1,26,107,0.45); }
.isc-cam { position: absolute; left: 0; top: 0; }
.isc-img { position: absolute; display: block; max-width: none; user-select: none; -webkit-user-drag: none; pointer-events: none; image-rendering: pixelated; }
.isc-inset { position: absolute; left: 0; top: 0; overflow: hidden; background: var(--isc-paper); border: 3px solid var(--isc-ink); box-shadow: 6px 6px 0 var(--isc-ochre); z-index: 4; }
.isc-cap { position: absolute; left: 0; top: 0; z-index: 6; display: grid; margin: 0; padding: 9px 12px 10px; background: var(--isc-cream); border: 2px solid var(--isc-ink); color: var(--isc-ink); font-weight: 500; font-size: var(--isc-cap-fs); line-height: 1.45; box-shadow: 3px 3px 0 rgba(1,26,107,0.2); }
.isc-cap > span { grid-area: 1 / 1; }
.isc-cap .isc-ghost { visibility: hidden; }
.isc-caret { display: inline-block; width: 0.55em; height: 1em; margin-left: 1px; vertical-align: -0.12em; background: var(--isc-red); animation: isc-blink 0.9s steps(1) infinite; }
@keyframes isc-blink { 50% { opacity: 0; } }
.isc-title { position: absolute; left: 0; top: 0; z-index: 5; margin: 0; font-family: var(--isc-pixel); font-weight: 400; line-height: 1.1; color: var(--isc-ochre); text-shadow: 0.08em 0.08em 0 var(--isc-red); white-space: nowrap; }
.isc-title-ch { display: inline-block; }
.isc-disc { position: absolute; left: 0; top: 0; border-radius: 50%; background: var(--isc-red); z-index: 40; pointer-events: none; }
.isc-outro { position: absolute; left: 0; right: 0; z-index: 50; margin: 0; padding: 0 var(--isc-g); text-align: center; color: var(--isc-cream); }
.isc-outro-t { display: block; font-family: var(--isc-type); font-weight: 800; line-height: 1.05; letter-spacing: -0.01em; text-wrap: balance; }
.isc-outro-s { display: block; margin-top: 18px; font-family: var(--isc-pixel); font-size: 12px; line-height: 1.6; opacity: 0.9; }
.isc-snd { display: inline-flex; align-items: center; gap: 8px; height: 38px; padding: 0 14px; border: 1.5px solid var(--isc-ink-ui, var(--isc-ink)); background: transparent; color: var(--isc-ink-ui, var(--isc-ink)); font-family: var(--isc-type); font-weight: 500; font-size: 14px; border-radius: 2px; cursor: pointer; transition: background 0.3s, color 0.3s; }
.isc-snd:hover, .isc-snd:focus-visible { background: var(--isc-ochre); color: var(--isc-ink); }
.isc-snd:focus-visible { outline: 2px solid var(--isc-ochre); outline-offset: 3px; }
.isc-snd-bars { display: inline-flex; align-items: flex-end; gap: 2px; height: 12px; }
.isc-snd-bars i { display: block; width: 3px; background: currentColor; height: 4px; }
.isc-snd[aria-pressed="true"] .isc-snd-bars i { animation: isc-eq 0.9s steps(4) infinite; }
.isc-snd[aria-pressed="true"] .isc-snd-bars i:nth-child(2) { animation-delay: -0.3s; }
.isc-snd[aria-pressed="true"] .isc-snd-bars i:nth-child(3) { animation-delay: -0.6s; }
@keyframes isc-eq { 0% { height: 4px; } 50% { height: 12px; } 100% { height: 6px; } }
.isc-hint { position: absolute; left: 50%; bottom: 14px; z-index: 30; transform: translateX(-50%); font-size: 12px; letter-spacing: 0.04em; color: var(--isc-ink); opacity: 0.6; }
.isc-sr { position: absolute; width: 1px; height: 1px; padding: 0; margin: -1px; overflow: hidden; clip: rect(0,0,0,0); white-space: nowrap; border: 0; }
@media (prefers-reduced-motion: reduce) { .isc-caret, .isc-snd-bars i { animation: none !important; } .isc-cta, .isc-snd { transition: none; } }
`

type Box = { x: number; y: number; w: number; h: number }

export function InkwellScrollComic({
  height = "min(100svh, 900px)",
  name = "Holding Back",
  captions = DEFAULT_CAPTIONS,
  outro = "Find the few who are buying.",
  tagline = "Intent data from LakeB2B",
  cta = { label: "Try LakeB2B", href: "https://www.lakeb2b.com" },
  assets = IMG,
  images,
  audio,
  labels,
  className,
}: InkwellScrollComicProps) {
  const [soundOn, setSoundOn] = React.useState(false)
  const soundRef = React.useRef(false)
  const musicRef = React.useRef(null as HTMLAudioElement | null)
  const voiceRefs = React.useRef([] as (HTMLAudioElement | null)[])
  const playingRef = React.useRef(-1)
  const activeCapRef = React.useRef(-1)
  const speakRef = React.useRef((_i: number) => {})
  const hasAudio = !!(audio && (audio.music || (audio.voices && audio.voices.some(Boolean))))
  const toggleSound = () => {
    const next = !soundRef.current
    soundRef.current = next
    setSoundOn(next)
    const m = musicRef.current
    if (next) {
      if (m) { m.volume = audio?.musicVolume ?? 0.22; m.play().catch(() => {}) }
      if (activeCapRef.current >= 0) speakRef.current(activeCapRef.current)
    } else {
      if (m) m.pause()
      voiceRefs.current.forEach((v) => { if (v) { v.pause(); v.currentTime = 0 } })
      playingRef.current = -1
    }
  }
  const rootRef = React.useRef(null as HTMLDivElement | null)
  const scrollRef = React.useRef(null as HTMLDivElement | null)
  const trackRef = React.useRef(null as HTMLDivElement | null)
  const stageRef = React.useRef(null as HTMLDivElement | null)
  const aRef = React.useRef(null as HTMLDivElement | null)
  const bRef = React.useRef(null as HTMLDivElement | null)
  const cRef = React.useRef(null as HTMLDivElement | null)
  const capRefs = React.useRef([] as (HTMLParagraphElement | null)[])
  const typedRefs = React.useRef([] as (HTMLSpanElement | null)[])
  const discRef = React.useRef(null as HTMLDivElement | null)
  const outroRef = React.useRef(null as HTMLParagraphElement | null)
  const chRef = React.useRef(null as HTMLSpanElement | null)
  const hintRef = React.useRef(null as HTMLSpanElement | null)
  const src = (k: ComicImage) => images?.[k] ?? assets + FILES[k]
  const lab = { ...DEFAULT_LABELS, ...labels }

  React.useEffect(() => {
    if (typeof document === "undefined" || document.querySelector("link[data-isc-font]")) return
    const l = document.createElement("link")
    l.rel = "stylesheet"
    l.href = FONT_HREF
    l.setAttribute("data-isc-font", "")
    document.head.appendChild(l)
  }, [])

  React.useEffect(() => {
    const root = rootRef.current, scroller = scrollRef.current, track = trackRef.current, stage = stageRef.current
    const A = aRef.current, Bp = bRef.current, C = cRef.current, disc = discRef.current, outroEl = outroRef.current
    if (!root || !scroller || !track || !stage || !A || !Bp || !C || !disc || !outroEl) return
    const still = typeof window !== "undefined" && window.matchMedia("(prefers-reduced-motion: reduce)").matches
    const q = (el: Element, s: string) => el.querySelector(s) as HTMLElement
    const aCam = q(A, ".isc-cam"), bCam = q(Bp, ".isc-cam"), cCam = q(C, ".isc-cam")
    const aImg = q(A, ".isc-img"), bImg = q(Bp, ".isc-img"), cImg = q(C, "[data-isc-steps]"), moon = q(C, "[data-isc-moon]")
    const title = q(A, ".isc-title")
    const titleChars = Array.from(title.querySelectorAll(".isc-title-ch")) as HTMLElement[]
    const hand = q(A, "[data-isc-hand]"), boot = q(C, "[data-isc-boot]")
    const handImg = q(hand, "img"), bootImg = q(boot, "img")
    const B = ISC_BEATS

    let W = 0, H = 0, G = 32, portrait = false
    let wide: Box = { x: 0, y: 0, w: 0, h: 0 }, tall: Box = { x: 0, y: 0, w: 0, h: 0 }
    let insetW = 0

    const layout = () => {
      const r = stage.getBoundingClientRect()
      W = r.width
      H = r.height
      G = W < 640 ? 16 : 32
      portrait = W < H * 0.9
      root.style.setProperty("--isc-g", G + "px")
      track.style.height = H * 6.5 + "px"
      const top = 64, bottom = W < 640 ? 44 : 40
      const aw = W - G * 2, ah = H - top - bottom
      // wide panels: 3:2 where it fits, taller crops on phones
      let fw = Math.min(aw, ah * 1.5), fh = fw / 1.5
      if (portrait) { fw = aw; fh = Math.min(ah, fw * 1.3) }
      wide = { x: (W - fw) / 2, y: top + (ah - fh) / 2, w: fw, h: fh }
      // the portrait panel
      let tw = Math.min(aw, ah * 0.72), th = tw / 0.72
      if (portrait) { tw = aw; th = Math.min(ah, tw * 1.35) }
      tall = { x: (W - tw) / 2, y: top + (ah - th) / 2, w: tw, h: th }
      insetW = Math.max(92, Math.min(wide.w * (portrait ? 0.3 : 0.2), 230))
      root.style.setProperty("--isc-cap-fs", (W < 640 ? 12 : W < 1100 ? 13 : 15) + "px")
      for (const P of [A, C]) {
        P.style.width = wide.w + "px"
        P.style.height = wide.h + "px"
      }
      for (const [el, im] of [[hand, handImg], [boot, bootImg]] as [HTMLElement, HTMLElement][]) {
        el.style.width = insetW + "px"
        el.style.height = insetW * 1.035 + "px"
        im.style.width = "100%"
        im.style.height = "100%"
        im.style.objectFit = "cover"
      }
      // the title fills part of the first panel's sky
      title.style.fontSize = "100px"
      const tw0 = title.getBoundingClientRect().width || 300
      title.style.fontSize = Math.min((wide.w * (portrait ? 0.86 : 0.5) * 100) / tw0, wide.h * 0.12) + "px"
      const ts = parseFloat(title.style.fontSize)
      title.style.transform = "translate3d(" + (wide.w * 0.04).toFixed(1) + "px," + (wide.h * 0.05 + ts * 0.08).toFixed(1) + "px,0)"
      outroEl.style.top = H * 0.36 + "px"
      const ot = q(outroEl, ".isc-outro-t")
      ot.style.fontSize = Math.min(W * (portrait ? 0.09 : 0.056), H * 0.1) + "px"
      placeCaps()
    }

    /* captions: [panel, left frac or null, top frac or null, right frac, bottom frac, max width frac] */
    const capPlace = () => {
      const narrowB = W < tall.w + 2 * 280 + G * 2
      return [
        { p: A, l: null, t: 0.2, r: 0.04, b: null, mw: portrait ? 0.6 : 0.34 },
        { p: A, l: portrait ? 0.08 : 0.3, t: null, r: null, b: 0.06, mw: portrait ? 0.62 : 0.34 },
        narrowB ? { p: Bp, l: 0.05, t: 0.05, r: null, b: null, mw: 0.7 } : { p: Bp, l: -0.04, t: 0.22, r: null, b: null, mw: 0.5, outside: "left" },
        narrowB ? { p: Bp, l: null, t: null, r: 0.05, b: 0.05, mw: 0.8 } : { p: Bp, l: null, t: null, r: -0.04, b: 0.16, mw: 0.62, outside: "right" },
        { p: C, l: 0.04, t: 0.06, r: null, b: null, mw: portrait ? 0.5 : 0.28 },
        { p: C, l: 0.04, t: null, r: null, b: 0.06, mw: portrait ? 0.5 : 0.3 },
      ] as { p: HTMLElement; l: number | null; t: number | null; r: number | null; b: number | null; mw: number; outside?: string }[]
    }
    const placeCaps = () => {
      const pl = capPlace()
      capRefs.current.forEach((el, i) => {
        const c = pl[i]
        if (!el || !c) return
        const pw = c.p === Bp ? tall.w : wide.w, ph = c.p === Bp ? tall.h : wide.h
        const mw = c.outside ? Math.min(300, (W - tall.w) / 2 - G - 12) : pw * c.mw
        el.style.maxWidth = Math.max(150, mw) + "px"
        el.style.width = "max-content"
        const bw = el.offsetWidth, bh = el.offsetHeight
        let x: number, y: number
        if (c.outside === "left") x = -bw - 22
        else if (c.outside === "right") x = pw + 22
        else x = c.l !== null ? c.l * pw : pw - (c.r || 0) * pw - bw
        if (c.t !== null) y = c.t * ph
        else y = ph - (c.b || 0) * ph - bh
        // phones: the first caption sits under the title instead of beside it
        if (i === 0 && portrait) {
          const fs = parseFloat(title.style.fontSize) || 60
          x = pw * 0.05
          y = ph * 0.05 + fs * 0.08 + fs * 1.1 + 14
        }
        el.style.transform = "translate3d(" + x.toFixed(1) + "px," + y.toFixed(1) + "px,0)"
      })
    }

    const ro = new ResizeObserver(layout)
    ro.observe(stage)
    layout()
    if (document.fonts) {
      document.fonts.ready.then(layout)
      document.fonts.addEventListener("loadingdone", layout)
    }

    const prevT = captions.map(() => 0)
    const speak = (i: number) => {
      if (!soundRef.current) return
      const v = voiceRefs.current[i]
      if (!v) return
      const cur = playingRef.current
      if (cur >= 0 && cur !== i) { const o = voiceRefs.current[cur]; if (o) { o.pause(); o.currentTime = 0 } }
      playingRef.current = i
      v.currentTime = 0
      v.play().catch(() => {})
    }
    speakRef.current = speak
    let target = 0, p = 0, last = performance.now(), raf = 0
    const t0 = last
    const onScroll = () => {
      const max = scroller.scrollHeight - scroller.clientHeight
      target = max > 0 ? scroller.scrollTop / max : 0
    }
    scroller.addEventListener("scroll", onScroll, { passive: true })

    const cam = (camEl: HTMLElement, img: HTMLElement, I: { w: number; h: number }, fw: number, fh: number, z: number, fx: number, fy: number) => {
      const c = iscCover(I.w, I.h, fw, fh, z, fx, fy)
      camEl.style.width = c.w + "px"
      camEl.style.height = c.h + "px"
      camEl.style.transform = "translate3d(" + c.x.toFixed(2) + "px," + c.y.toFixed(2) + "px,0)"
      img.style.width = c.w + "px"
      img.style.height = c.h + "px"
      return c
    }
    const place = (el: HTMLElement, x: number, y: number, extra = "") => {
      el.style.transform = "translate3d(" + x.toFixed(1) + "px," + y.toFixed(1) + "px,0)" + extra
    }

    const frame = (now: number) => {
      const dt = Math.min(0.05, (now - last) / 1000)
      last = now
      p = still ? target : p + (target - p) * iscDamp(dt, 0.18)
      const intro = still ? 1 : iscClamp((now - t0) / 1000 / 2.2)

      // ---- panel A: opens like a page, the camera pulls back ----
      const open = iscEaseOut(iscSpan(intro, 0.02, 0.4))
      const aOut = iscEaseInOut(iscSpan(p, B.aOut[0], B.aOut[1]))
      A.style.clipPath = open < 1 ? "inset(0 0 " + ((1 - open) * 100).toFixed(2) + "% 0)" : ""
      place(A, wide.x, wide.y - aOut * (wide.y + wide.h + 40), " rotateX(" + (aOut * 32).toFixed(2) + "deg)")
      A.style.visibility = aOut >= 1 ? "hidden" : "visible"
      const zA = iscLerp(1.3, 1.12, iscEaseOut(iscSpan(intro, 0.05, 0.9))) - 0.12 * iscEaseInOut(iscSpan(p, B.pullBack[0], B.pullBack[1])) + 0.06 * iscSpan(p, B.pullBack[1], B.aOut[1])
      cam(aCam, aImg, WALK, wide.w, wide.h, zA, WALK.fx, WALK.fy)
      titleChars.forEach((ch, i) => {
        const k = iscEaseOut(iscSpan(intro, 0.3 + i * 0.04, 0.6 + i * 0.04))
        ch.style.opacity = String(k)
        ch.style.transform = "translate3d(0," + ((1 - k) * 0.25).toFixed(3) + "em,0)"
      })
      const handK = iscEaseOut(iscSpan(p, B.handIn[0], B.handIn[1]))
      place(hand, -Math.min(insetW * 0.22, wide.x - 8) - (1 - handK) * (wide.x + insetW * 1.2), wide.h * 0.5, " rotate(" + ((1 - handK) * -10 - 2).toFixed(2) + "deg)")
      hand.style.visibility = handK > 0 ? "visible" : "hidden"

      // ---- the face inset, which grows into panel B ----
      const faceK = iscEaseOut(iscSpan(p, B.faceIn[0], B.faceIn[1]))
      const grow = iscEaseInOut(iscSpan(p, B.faceGrow[0], B.faceGrow[1]))
      const bOut = iscEaseInOut(iscSpan(p, B.bOut[0], B.bOut[1]))
      const iw = insetW * 1.05, ih = iw * 1.25
      const ix = wide.x + wide.w - iw + Math.min(iw * 0.22, W - wide.x - wide.w - 8) + (1 - faceK) * (W - wide.x - wide.w + iw * 1.2)
      const iy = wide.y + wide.h * 0.36
      const bx = iscLerp(ix, tall.x, grow), by = iscLerp(iy, tall.y, grow) - bOut * (tall.y + tall.h + 40)
      const bw = iscLerp(iw, tall.w, grow), bh = iscLerp(ih, tall.h, grow)
      Bp.style.width = bw + "px"
      Bp.style.height = bh + "px"
      place(Bp, bx, by, " rotate(" + ((1 - grow) * 3).toFixed(2) + "deg) rotateX(" + (bOut * 28).toFixed(2) + "deg)")
      Bp.style.visibility = faceK > 0 && bOut < 1 ? "visible" : "hidden"
      const zB = iscLerp(2.1, 1.0, grow) + 0.05 * iscSpan(p, B.faceGrow[1], B.bOut[0])
      cam(bCam, bImg, FACE, bw, bh, zB, iscLerp(0.45, FACE.fx, grow), iscLerp(0.26, FACE.fy, grow))

      // ---- panel C: rises in ----
      const cIn = iscEaseOut(iscSpan(p, B.cIn[0], B.cIn[1]))
      // a dolly-in that keeps accelerating, so it reads as the camera falling into the dot
      const pushT = iscSpan(p, B.push[0], B.push[1])
      const push = pushT * pushT
      const aim = iscEaseInOut(pushT)
      place(C, wide.x, wide.y + (1 - cIn) * (H - wide.y + 40), " rotateX(" + ((1 - cIn) * -18).toFixed(2) + "deg)")
      C.style.visibility = cIn > 0 ? "visible" : "hidden"
      const zC = 1.0 + 1.6 * push
      const cc = cam(cCam, cImg, STEPS, wide.w, wide.h, zC, iscLerp(STEPS.fx, DISC.x, aim), iscLerp(STEPS.fy, DISC.y, aim))
      const blur = iscSpan(pushT, 0.25, 1) * 9
      cImg.style.filter = blur > 0.05 ? "blur(" + blur.toFixed(2) + "px)" : ""
      moon.style.filter = cImg.style.filter
      const rise = iscEaseOut(iscSpan(p, B.moonRise[0], B.moonRise[1]))
      moon.style.width = cc.w * MOON.s + "px"
      moon.style.height = cc.w * MOON.s + "px"
      place(moon, cc.w * MOON.x, cc.h * MOON.y + (1 - rise) * cc.h * 0.62)
      const bootK = iscEaseOut(iscSpan(p, B.bootIn[0], B.bootIn[1]))
      place(boot, wide.w - insetW + Math.min(insetW * 0.22, W - wide.x - wide.w - 8) + (1 - bootK) * (W - wide.x - wide.w + insetW * 1.3), wide.h * 0.44, " rotate(" + ((1 - bootK) * 10 + 2).toFixed(2) + "deg)")
      boot.style.visibility = bootK > 0 ? "visible" : "hidden"

      // ---- the red dot: a vector circle laid over the pixel one, then it floods the page ----
      const flood = iscEaseInOut(iscSpan(p, B.flood[0], B.flood[1]))
      if (cIn >= 1 && p >= B.flood[0]) {
        const cx = wide.x + cc.x + DISC.x * cc.w, cy = wide.y + cc.y + DISC.y * cc.h
        const r0 = DISC.r * cc.w
        const far = Math.max(Math.hypot(cx, cy), Math.hypot(W - cx, cy), Math.hypot(cx, H - cy), Math.hypot(W - cx, H - cy)) + 4
        const r = iscLerp(r0, far, flood)
        disc.style.width = r * 2 + "px"
        disc.style.height = r * 2 + "px"
        place(disc, cx - r, cy - r)
        disc.style.visibility = "visible"
      } else disc.style.visibility = "hidden"
      const oi = iscEaseOut(iscSpan(p, B.outro[0], B.outro[1]))
      outroEl.style.opacity = String(oi)
      outroEl.style.transform = "translate3d(0," + ((1 - oi) * 24).toFixed(1) + "px,0)"
      outroEl.style.visibility = oi > 0 ? "visible" : "hidden"
      root.style.setProperty("--isc-ink-ui", flood >= 1 ? CREAM : INK)

      // ---- captions type themselves ----
      capRefs.current.forEach((el, i) => {
        const span = typedRefs.current[i]
        if (!el || !span) return
        const [a, b] = B.cap[i]
        let t = iscSpan(p, a, b)
        if (i === 0) t = Math.max(t, iscSpan(intro, 0.55, 1))
        if (i === 2 || i === 3) t = grow >= 1 ? t : 0
        if (prevT[i] === 0 && t > 0 && t < 1) speak(i)
        if (t > 0) activeCapRef.current = i
        prevT[i] = t
        const text = captions[i] || ""
        const n = iscTyped(text.length, t)
        if (span.dataset.n !== String(n)) {
          span.dataset.n = String(n)
          if (span.firstChild) span.firstChild.nodeValue = text.slice(0, n)
          else span.appendChild(document.createTextNode(text.slice(0, n)))
        }
        const caret = span.nextElementSibling as HTMLElement | null
        if (caret) caret.style.display = t > 0 && t < 1 ? "inline-block" : "none"
        el.style.visibility = t > 0 ? "visible" : "hidden"
      })
      if (chRef.current) {
        const ch = p < B.aOut[1] ? "I" : p < B.cIn[0] ? "II" : "III"
        if (chRef.current.dataset.ch !== ch) { chRef.current.dataset.ch = ch; chRef.current.textContent = "Ch. " + ch + " / III" }
      }
      if (hintRef.current) hintRef.current.style.opacity = String(0.6 * iscSpan(intro, 0.8, 1) * (1 - iscSpan(p, 0.01, 0.05)))
      raf = requestAnimationFrame(frame)
    }
    raf = requestAnimationFrame(frame)

    return () => {
      cancelAnimationFrame(raf)
      ro.disconnect()
      if (document.fonts) document.fonts.removeEventListener("loadingdone", layout)
      scroller.removeEventListener("scroll", onScroll)
    }
  }, [captions, name, assets, images])

  const cap = (i: number) => (
    <p key={i} ref={(el) => { capRefs.current[i] = el }} className="isc-cap" style={{ visibility: "hidden" }}>
      <span className="isc-sr">{captions[i]}</span>
      <span className="isc-ghost" aria-hidden="true">{captions[i]}</span>
      <span aria-hidden="true">
        <span ref={(el) => { typedRefs.current[i] = el }} />
        <i className="isc-caret" />
      </span>
    </p>
  )

  return (
    <div
      ref={rootRef}
      className={"isc-root" + (className ? " " + className : "")}
      style={{
        height,
        background: PAPER,
        color: INK,
        ["--isc-paper" as string]: PAPER,
        ["--isc-ink" as string]: INK,
        ["--isc-ochre" as string]: OCHRE,
        ["--isc-red" as string]: RED,
        ["--isc-cream" as string]: CREAM,
        ["--isc-pixel" as string]: PIXEL,
        ["--isc-type" as string]: TYPE,
      }}
      data-audit-noscroll=""
    >
      <style>{ISC_CSS}</style>
      <div ref={scrollRef} className="isc-scroll" data-isc-scroller="">
        <div ref={trackRef} className="isc-track" style={{ height: "650%" }}>
          <div ref={stageRef} className="isc-stage" style={{ height }}>
            <div className="isc-grain" />

            {/* Panel I */}
            <div ref={aRef} className="isc-panel" role="img" aria-label={lab.walk}>
              <div className="isc-frame">
                <div className="isc-cam">
                  <img className="isc-img" src={src("walk")} alt="" style={{ maxWidth: "none", left: 0, top: 0 }} />
                </div>
                <h2 className="isc-title" aria-label={name}>
                  {Array.from(name).map((c, i) => (
                    <span key={i} className="isc-title-ch" aria-hidden="true" style={{ opacity: 0 }}>{c === " " ? " " : c}</span>
                  ))}
                </h2>
              </div>
              <div className="isc-inset" data-isc-hand="" style={{ visibility: "hidden" }}>
                <img className="isc-img" src={src("hand")} alt="" style={{ maxWidth: "none", left: 0, top: 0 }} />
              </div>
              {cap(0)}
              {cap(1)}
            </div>

            {/* Panel II: starts life as an inset in panel I */}
            <div ref={bRef} className="isc-panel" role="img" aria-label={lab.face} style={{ visibility: "hidden", zIndex: 8 }}>
              <div className="isc-frame" style={{ background: PAPER }}>
                <div className="isc-cam">
                  <img className="isc-img" src={src("face")} alt="" style={{ maxWidth: "none", left: 0, top: 0 }} />
                </div>
              </div>
              {cap(2)}
              {cap(3)}
            </div>

            {/* Panel III: the moon is its own layer, behind the scene */}
            <div ref={cRef} className="isc-panel" role="img" aria-label={lab.steps} style={{ visibility: "hidden", zIndex: 9 }}>
              <div className="isc-frame">
                <div className="isc-cam">
                  <img className="isc-img" data-isc-moon="" src={src("moon")} alt="" style={{ maxWidth: "none", left: 0, top: 0 }} />
                  <img className="isc-img" data-isc-steps="" src={src("steps")} alt="" style={{ maxWidth: "none", left: 0, top: 0 }} />
                </div>
              </div>
              <div className="isc-inset" data-isc-boot="" style={{ visibility: "hidden" }}>
                <img className="isc-img" src={src("boot")} alt="" style={{ maxWidth: "none", left: 0, top: 0 }} />
              </div>
              {cap(4)}
              {cap(5)}
            </div>

            <div ref={discRef} className="isc-disc" style={{ visibility: "hidden" }} />
            <p ref={outroRef} className="isc-outro" style={{ visibility: "hidden" }}>
              <span className="isc-outro-t">{outro}</span>
              <span className="isc-outro-s">{name} &middot; {tagline}</span>
            </p>

            <nav className="isc-nav" aria-label="Main">
              {hasAudio && (
                <button type="button" className="isc-snd" aria-pressed={soundOn} onClick={toggleSound}>
                  <span className="isc-snd-bars" aria-hidden="true"><i /><i /><i /></span>
                  {soundOn ? "Sound off" : "Sound on"}
                </button>
              )}
              <span ref={chRef} className="isc-ch" style={{ color: "var(--isc-ink-ui)" }}>Ch. I / III</span>
              <a className="isc-cta" href={cta.href}>{cta.label}</a>
            </nav>
            {audio?.music && <audio ref={musicRef} src={audio.music} loop preload="none" />}
            {(audio?.voices || []).map((v, i) => (v ? <audio key={i} ref={(el) => { voiceRefs.current[i] = el }} src={v} preload="auto" /> : null))}
            <span ref={hintRef} className="isc-hint" aria-hidden="true" style={{ opacity: 0 }}>scroll to read</span>
          </div>
        </div>
      </div>
    </div>
  )
}

export default InkwellScrollComic
