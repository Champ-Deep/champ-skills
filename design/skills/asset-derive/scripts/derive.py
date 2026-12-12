#!/usr/bin/env python3
"""Turn any image into designer assets, locally, with no API cost.

  derive.py TOOL in.png OUTDIR [options]

Tools that need only Pillow and NumPy:
  palette   --colors 6         swatch PNG, CSS custom properties, JSON (k-means on pixels)
  halftone  --dot 8            print-style dot screen
  posterize --levels 4         flat screen-print colour reduction
  upscale   --factor 2|4       Lanczos resample, capped at 8192 px on a side (not AI upscaling)
  lineart   --detail low|medium|high [--invert]
                               edge drawing; uses OpenCV Canny when installed, else a Sobel edge

Tools that need an extra library (the script says which when it is missing):
  vectorize --mode color|binary --detail low|medium|high    true SVG trace (vtracer)
  cutout                                                     transparent background (rembg, U2-Net,
                                                             downloads about 170 MB of weights once)
  skeleton  [--invert]         1 px structural spine as PNG (scikit-image), plus SVG with vtracer
  all                          every tool whose library is present

Every output is written to OUTDIR as <input-stem>.<tool>.<ext>; a JSON summary of what was
written is printed.
"""
import argparse
import json
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

MAX_OUT = 8192


def load_rgb(path):
    img = Image.open(path)
    if img.mode in ("RGBA", "LA", "P"):
        img = img.convert("RGBA")
        bg = Image.new("RGBA", img.size, (255, 255, 255, 255))
        img = Image.alpha_composite(bg, img)
    return img.convert("RGB")


def out_path(outdir, src, tool, ext):
    stem = os.path.splitext(os.path.basename(src))[0]
    return os.path.join(outdir, f"{stem}.{tool}.{ext}")


def need(module, pip_name):
    try:
        return __import__(module)
    except ImportError:
        raise SystemExit(f"this tool needs {pip_name}: pip install {pip_name}")


# ---------- Pillow + NumPy tools ----------

def palette(src, outdir, colors=6, seed=0):
    k = max(2, min(int(colors), 12))
    img = load_rgb(src)
    img.thumbnail((256, 256), Image.LANCZOS)
    px = np.asarray(img).reshape(-1, 3).astype(np.float32)
    rng = np.random.default_rng(seed)
    # k-means++ start, then Lloyd iterations
    centers = [px[rng.integers(len(px))]]
    for _ in range(1, k):
        d = np.min(((px[:, None, :] - np.array(centers)[None]) ** 2).sum(-1), axis=1)
        centers.append(px[rng.choice(len(px), p=d / d.sum())] if d.sum() > 0 else px[rng.integers(len(px))])
    centers = np.array(centers)
    for _ in range(30):
        labels = np.argmin(((px[:, None, :] - centers[None]) ** 2).sum(-1), axis=1)
        new = np.array([px[labels == i].mean(0) if np.any(labels == i) else centers[i] for i in range(k)])
        if np.allclose(new, centers, atol=0.5):
            break
        centers = new
    counts = np.bincount(labels, minlength=k)
    order = np.argsort(-counts)
    cols = [{"hex": "#{:02X}{:02X}{:02X}".format(*centers[i].clip(0, 255).astype(int)),
             "rgb": [int(c) for c in centers[i].clip(0, 255)],
             "share": round(float(counts[i]) / len(labels), 4)} for i in order]
    sw, sh = 160, 200
    strip = Image.new("RGB", (sw * k, sh), "white")
    draw = ImageDraw.Draw(strip)
    for i, c in enumerate(cols):
        draw.rectangle([i * sw, 0, (i + 1) * sw, sh - 40], fill=tuple(c["rgb"]))
        draw.text((i * sw + 12, sh - 30), c["hex"], fill="black")
    p_png = out_path(outdir, src, "palette", "png")
    p_css = out_path(outdir, src, "palette", "css")
    p_json = out_path(outdir, src, "palette", "json")
    strip.save(p_png)
    with open(p_css, "w") as f:
        f.write(":root {\n" + "\n".join(f"  --palette-{i + 1}: {c['hex']};" for i, c in enumerate(cols)) + "\n}\n")
    with open(p_json, "w") as f:
        json.dump(cols, f, indent=1)
    return [p_png, p_css, p_json]


def halftone(src, outdir, dot=8):
    dot = max(4, min(int(dot), 24))
    gray = load_rgb(src).convert("L")
    w, h = gray.size
    a = np.asarray(gray, dtype=np.float32)
    out = Image.new("L", (w, h), 255)
    draw = ImageDraw.Draw(out)
    for y in range(0, h, dot):
        for x in range(0, w, dot):
            cell = a[y:y + dot, x:x + dot]
            r = (1 - cell.mean() / 255) * dot * 0.65
            if r >= 0.8:
                cx, cy = x + dot / 2, y + dot / 2
                draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=0)
    p = out_path(outdir, src, "halftone", "png")
    out.convert("RGB").save(p)
    return [p]


def posterize(src, outdir, levels=4):
    levels = max(2, min(int(levels), 8))
    q = load_rgb(src).quantize(colors=levels * 4, method=Image.MEDIANCUT).convert("RGB")
    p = out_path(outdir, src, "posterize", "png")
    q.save(p)
    return [p]


def upscale(src, outdir, factor=2):
    factor = 4 if int(factor) >= 4 else 2
    img = load_rgb(src)
    w, h = img.size
    scale = min(factor, MAX_OUT / max(w, h))
    if scale > 1:
        img = img.resize((int(w * scale), int(h * scale)), Image.LANCZOS)
    p = out_path(outdir, src, f"upscale{factor}x", "png")
    img.save(p)
    return [p]


def lineart(src, outdir, detail="medium", invert=False):
    gray = load_rgb(src).convert("L")
    try:
        import cv2
        lo, hi = {"low": (100, 220), "medium": (60, 160), "high": (30, 100)}.get(detail, (60, 160))
        g = np.asarray(gray)
        g = cv2.bilateralFilter(g, 7, 50, 50)
        edges = cv2.dilate(cv2.Canny(g, lo, hi), np.ones((2, 2), np.uint8))
    except ImportError:
        thr = {"low": 90, "medium": 55, "high": 30}.get(detail, 55)
        g = np.asarray(gray.filter(ImageFilter.GaussianBlur(1.2)), dtype=np.float32)
        gx = np.zeros_like(g)
        gy = np.zeros_like(g)
        gx[:, 1:-1] = g[:, 2:] - g[:, :-2]
        gy[1:-1, :] = g[2:, :] - g[:-2, :]
        edges = ((np.hypot(gx, gy) > thr) * 255).astype(np.uint8)
    out = edges if invert else 255 - edges
    p = out_path(outdir, src, "lineart", "png")
    Image.fromarray(out.astype(np.uint8)).save(p)
    return [p]


# ---------- tools that need an extra library ----------

VT_DETAIL = {
    "low": dict(filter_speckle=8, color_precision=4, layer_difference=32, path_precision=3),
    "medium": dict(filter_speckle=4, color_precision=6, layer_difference=16, path_precision=5),
    "high": dict(filter_speckle=2, color_precision=8, layer_difference=8, path_precision=8),
}


def _trace(png_path, svg_path, mode="color", detail="medium"):
    vtracer = need("vtracer", "vtracer")
    vtracer.convert_image_to_svg_py(png_path, svg_path, colormode="color" if mode == "color" else "binary",
                                    hierarchical="stacked", mode="spline", corner_threshold=60,
                                    length_threshold=4.0, max_iterations=10, splice_threshold=45,
                                    **VT_DETAIL.get(detail, VT_DETAIL["medium"]))


def vectorize(src, outdir, mode="color", detail="medium"):
    tmp = out_path(outdir, src, "vectorize-src", "png")
    load_rgb(src).save(tmp)
    p = out_path(outdir, src, f"vector-{mode}", "svg")
    try:
        _trace(tmp, p, mode, detail)
    finally:
        os.remove(tmp)
    return [p]


def cutout(src, outdir):
    rembg = need("rembg", "rembg")
    session = rembg.new_session("u2net")
    with open(src, "rb") as f:
        data = rembg.remove(f.read(), session=session)
    p = out_path(outdir, src, "cutout", "png")
    with open(p, "wb") as f:
        f.write(data)
    return [p]


def skeleton(src, outdir, invert=False):
    morph = need("skimage.morphology", "scikit-image")
    filters = need("skimage.filters", "scikit-image")
    gray = np.asarray(load_rgb(src).convert("L").filter(ImageFilter.GaussianBlur(1.5)), dtype=np.float32)
    fg = gray < filters.threshold_otsu(gray)
    if invert:
        fg = ~fg
    if fg.mean() > 0.5:  # the "foreground" swallowed most of the frame: take the minority side
        fg = ~fg
    skel = morph.skeletonize(fg)
    png = np.zeros(gray.shape, np.uint8)
    png[skel] = 255
    p = out_path(outdir, src, "skeleton", "png")
    Image.fromarray(png).save(p)
    outs = [p]
    try:
        thick = Image.fromarray((255 - png)).filter(ImageFilter.MinFilter(3))  # 3 px dark strokes on white
        tmp = out_path(outdir, src, "skeleton-trace", "png")
        thick.convert("RGB").save(tmp)
        svg = out_path(outdir, src, "skeleton", "svg")
        _trace(tmp, svg, "binary", "high")
        os.remove(tmp)
        outs.append(svg)
    except SystemExit:
        pass  # no vtracer: PNG only
    return outs


TOOLS = {"palette": palette, "halftone": halftone, "posterize": posterize, "upscale": upscale,
         "lineart": lineart, "vectorize": vectorize, "cutout": cutout, "skeleton": skeleton}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("tool", choices=list(TOOLS) + ["all"])
    ap.add_argument("src")
    ap.add_argument("outdir")
    ap.add_argument("--colors", type=int, default=6)
    ap.add_argument("--dot", type=int, default=8)
    ap.add_argument("--levels", type=int, default=4)
    ap.add_argument("--factor", type=int, default=2)
    ap.add_argument("--detail", default="medium", choices=["low", "medium", "high"])
    ap.add_argument("--mode", default="color", choices=["color", "binary"])
    ap.add_argument("--invert", action="store_true")
    a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True)

    args = {"palette": dict(colors=a.colors), "halftone": dict(dot=a.dot), "posterize": dict(levels=a.levels),
            "upscale": dict(factor=a.factor), "lineart": dict(detail=a.detail, invert=a.invert),
            "vectorize": dict(mode=a.mode, detail=a.detail), "cutout": {}, "skeleton": dict(invert=a.invert)}
    tools = list(TOOLS) if a.tool == "all" else [a.tool]
    written, skipped = {}, {}
    for t in tools:
        try:
            written[t] = TOOLS[t](a.src, a.outdir, **args[t])
        except SystemExit as e:
            if a.tool != "all":
                raise
            skipped[t] = str(e)
    print(json.dumps({"written": written, "skipped": skipped}, indent=1))


if __name__ == "__main__":
    sys.exit(main())
