---
name: asset-derive
description: >-
  Use when an image (a generated still, a logo, a product shot, a photo) needs designer assets derived from it, locally and with no API cost: a true SVG vector trace, line art, a 1 px skeleton, a transparent cutout, a colour palette as CSS variables and JSON, a halftone, a posterized screen-print version, or a 2x or 4x upscale. Triggers on "vectorize this", "make an SVG of", "remove the background", "get the palette", "line art version", "halftone", "posterize", "upscale this image". Lifted from the Derivative Lab in the archived Champ Studio app (Dec 2026).
version: 1.0.0
author: Deep / Claude
license: proprietary
---

# Asset derive

One image in, a set of design assets out, all made on the machine. Nothing is uploaded and nothing is paid for. Chain the outputs: a cutout can be vectorized, a posterized image traces into a cleaner SVG.

## Run it

```bash
python3 scripts/derive.py TOOL input.png outdir/ [options]
python3 scripts/derive.py all logo.png out/          # every tool whose library is installed
```

Outputs are named `<input>.<tool>.<ext>` and the script prints a JSON list of what it wrote and what it skipped.

| Tool | What you get | Options | Needs |
|---|---|---|---|
| `palette` | Swatch PNG, `:root` CSS variables, JSON with hex, RGB and share of the image | `--colors 2..12` (default 6) | Pillow, NumPy |
| `halftone` | Print-style dot screen, black on white | `--dot 4..24` px (default 8) | Pillow, NumPy |
| `posterize` | Flat screen-print colours | `--levels 2..8` (default 4) | Pillow |
| `upscale` | 2x or 4x Lanczos resample, capped at 8192 px | `--factor 2|4` | Pillow |
| `lineart` | Dark lines on white (pencil sketch) | `--detail low|medium|high`, `--invert` for white on black | Pillow, NumPy; uses OpenCV Canny when installed |
| `vectorize` | True SVG trace, stacked colour layers or one-colour | `--mode color|binary`, `--detail low|medium|high` | `vtracer` |
| `cutout` | PNG with transparent background | none | `rembg` (U2-Net; about 170 MB of weights download on first use) |
| `skeleton` | 1 px structural spine as PNG, plus an SVG of it when vtracer is present | `--invert` | `scikit-image` |

Installing vtracer, rembg or scikit-image is an install on the person's machine: ask first. The Pillow and NumPy tools need nothing more.

Tested in Dec 2026 on a flat test graphic with Pillow 13 and NumPy 2.5: palette, halftone, posterize, upscale and lineart wrote correct files, and the palette recovered the four source colours. vectorize, cutout and skeleton were not run, because their libraries were not installed; the vtracer settings are the ones Champ Studio used.

## Choosing settings

- **Logos and icons to SVG:** `posterize --levels 3` or `4` first, then `vectorize --mode color --detail high`. Flat colour traces cleanly; gradients and photos turn into thousands of paths.
- **One-colour marks (stamps, signatures, line icons):** `vectorize --mode binary`.
- **Photos to SVG:** `--detail low` keeps the file small enough to use on a web page. Check the file size before shipping; over about 500 KB use the PNG instead.
- **Brand palette from a mood image:** `palette --colors 5`. The share field shows which colour dominates; it is a starting point, and the brand-guideline skill still decides the real brand colours.
- **Line art misses an edge** between two colours of similar brightness (orange next to blue, for example): use `--detail high`.
- **Upscale** is resampling, not AI detail. For a soft or small source that must print large, generate a new image at the right size instead.

## Rules

- Use it on images the person owns or has rights to. Do not strip watermarks or trace other brands' logos.
- Cutouts of people: check the hair edges at 100% before using the result on a coloured background.
- Hand over the files, and for the palette paste the CSS block into the reply so the person can copy it.

## Source

Lifted from `engine/champstudio/transforms/` in the private repo `Champ-Deep/Champ-Studio` (branch `feat/studio-roadmap`). Rewritten so the core tools need only Pillow and NumPy.
