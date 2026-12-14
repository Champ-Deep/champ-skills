#!/usr/bin/env python3
"""
Pixel Editorial Video Renderer
Renders 16:9 (1280x720) or 9:16 (720x1280) code-drawn pixel-art motion graphics
with audio-reactive RPG talking-face portrait, karaoke captions, diagonal chapter
wipes, and standing sprite overlays.
"""

import argparse
import json
import math
import os
import struct
import subprocess
import tempfile
import wave
from PIL import Image, ImageDraw, ImageFont


def hex_to_rgba(h, alpha=255):
    h = h.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), alpha)


def find_font(candidates, size):
    for path in candidates:
        if os.path.exists(os.path.expanduser(path)):
            return ImageFont.truetype(os.path.expanduser(path), size)
    try:
        return ImageFont.load_default(size)
    except TypeError:  # Pillow older than 10.1
        return ImageFont.load_default()


BOLD_FONTS = [
    "/usr/share/fonts/truetype/remy-style-packs/SpaceGrotesk-Bold.ttf",
    "~/Library/Fonts/SpaceGrotesk-Bold.ttf",
    "~/Library/Fonts/Inter-Bold.otf",
    "/Library/Fonts/Inter-Bold.otf",
    "/usr/share/fonts/opentype/inter/Inter-Bold.otf",
    "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
]
REG_FONTS = [
    "/usr/share/fonts/truetype/remy-style-packs/SpaceGrotesk-Regular.ttf",
    "~/Library/Fonts/SpaceGrotesk-Regular.ttf",
    "~/Library/Fonts/Inter-Regular.otf",
    "/Library/Fonts/Inter-Regular.otf",
    "/usr/share/fonts/opentype/inter/Inter-Regular.otf",
    "/System/Library/Fonts/Supplemental/Arial.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
]
MONO_FONTS = [
    "/usr/share/fonts/truetype/remy-style-packs/RobotoMono-Bold.ttf",
    "~/Library/Fonts/RobotoMono-Bold.ttf",
    "~/Library/Fonts/JetBrainsMono-Bold.ttf",
    "/System/Library/Fonts/Menlo.ttc",
    "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf",
]


def ensure_wav(audio_path):
    """Always convert to 24 kHz mono 16-bit PCM for RMS analysis.

    Any other WAV layout (stereo, 24-bit, float) would break the struct unpack below,
    so even .wav inputs go through FFmpeg. The original file is still muxed as audio.
    """
    tmp = tempfile.NamedTemporaryFile(suffix=".wav", delete=False)
    tmp.close()
    subprocess.run(
        ["ffmpeg", "-y", "-i", audio_path, "-ar", "24000", "-ac", "1", "-c:a", "pcm_s16le", tmp.name],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    return tmp.name, True


def analyze_audio_rms(wav_path, fps, pad_sec=0.5):
    with wave.open(wav_path, "rb") as w:
        sr = w.getframerate()
        n = w.getnframes()
        dur = n / sr
        samples = struct.unpack(f"<{n}h", w.readframes(n))
    total_dur = dur + pad_sec
    total_frames = int(math.ceil(total_dur * fps))
    states = []
    for f in range(total_frames):
        i0 = min(n, int((f / fps) * sr))
        i1 = min(n, int(((f + 1) / fps) * sr))
        if i1 <= i0:
            rms = 0.0
        else:
            chunk = samples[i0:i1]
            rms = math.sqrt(sum(s * s for s in chunk) / len(chunk)) / 32768.0
        states.append(0 if rms < 0.032 else (1 if rms < 0.145 else 2))
    return total_dur, total_frames, states


def build_sprite_rig(sprite_path, char_cfg, portrait_size=112, standing_height=430):
    base = Image.open(sprite_path).convert("RGBA")
    skin = hex_to_rgba(char_cfg["skin_hex"])
    skin_dark = hex_to_rgba(char_cfg["skin_dark_hex"])
    outline = (42, 20, 18, 255)
    mouth_bg = (68, 22, 24, 255)
    tongue = (196, 94, 88, 255)
    teeth = (248, 240, 232, 255)
    m = char_cfg["mouth"]
    eyes = char_cfg["eyes"]
    pbox = tuple(char_cfg["portrait_box"])
    sbox = tuple(char_cfg["standing_box"])

    portrait_cache = {}
    standing_cache = {}
    for ms in (0, 1, 2):
        for bl in (False, True):
            im = base.copy()
            d = ImageDraw.Draw(im)
            mx0, my0, mx1, my1 = m["x0"], m["y0"], m["x1"], m["y1"]
            if ms == 1:
                d.rectangle([mx0 - 2, my0, mx1 + 2, my0 + 8], fill=skin)
                d.rectangle([mx0 + 2, my0 + 1, mx1 - 2, my0 + 10], fill=outline)
                d.rectangle([mx0 + 4, my0 + 3, mx1 - 4, my0 + 8], fill=mouth_bg)
                d.rectangle([mx0 + 5, my0 + 3, mx1 - 5, my0 + 5], fill=teeth)
            elif ms == 2:
                d.rectangle([mx0 - 2, my0, mx1 + 2, my0 + 8], fill=skin)
                d.rectangle([mx0, my0, mx1, my1], fill=outline)
                d.rectangle([mx0 + 3, my0 + 2, mx1 - 3, my1 - 2], fill=mouth_bg)
                d.rectangle([mx0 + 4, my0 + 2, mx1 - 4, my0 + 5], fill=teeth)
                d.rectangle([mx0 + 6, my1 - 5, mx1 - 6, my1 - 2], fill=tongue)
            if bl:
                for ex0, ey0, ex1, ey1 in eyes:
                    ey_mid = (ey0 + ey1) // 2 + 1
                    d.rectangle([ex0, ey0, ex1, ey1], fill=skin)
                    d.rectangle([ex0, ey_mid, ex1, ey_mid + 3], fill=outline)
                    d.rectangle([ex0 + 2, ey_mid + 4, ex1 - 2, ey_mid + 6], fill=skin_dark)

            portrait_cache[(ms, bl)] = im.crop(pbox).resize((portrait_size, portrait_size), Image.NEAREST)
            st_crop = im.crop(sbox)
            sw = int(st_crop.width * (standing_height / st_crop.height))
            standing_cache[(ms, bl)] = st_crop.resize((sw, standing_height), Image.NEAREST)
    return portrait_cache, standing_cache


def build_vignette_bg(w, h):
    bg = Image.new("RGB", (w, h), (24, 13, 18))
    px = bg.load()
    cx, cy = w * 0.45, h * 0.42
    max_d = math.hypot(w * 0.65, h * 0.65)
    for y in range(0, h, 2):
        for x in range(0, w, 2):
            t = max(0.0, min(1.0, math.hypot(x - cx, y - cy) / max_d))
            col = (int(44 * (1 - t) + 17 * t), int(23 * (1 - t) + 10 * t), int(31 * (1 - t) + 14 * t))
            px[x, y] = col
            if x + 1 < w:
                px[x + 1, y] = col
            if y + 1 < h:
                px[x, y + 1] = col
            if x + 1 < w and y + 1 < h:
                px[x + 1, y + 1] = col
    return bg


def build_wipe_panel(w, h, number_str, label_str, f_num, f_txt):
    pw = w + 440
    panel = Image.new("RGBA", (pw, h), (0, 0, 0, 0))
    fill = Image.new("RGBA", (pw, h), (229, 165, 93, 255))
    fd = ImageDraw.Draw(fill)
    for sx in range(0, pw, 36):
        fd.rectangle([sx, 0, sx + 14, h], fill=(217, 150, 76, 255))
    fd.ellipse([pw - 360, 70, pw - 220, 210], fill=(155, 184, 176, 255))
    fd.rectangle([300, int(h * 0.63), 410, int(h * 0.63) + 110], fill=(248, 240, 228, 255))
    fd.text((int(pw * 0.28), int(h * 0.28)), number_str, font=f_num, fill=(22, 16, 18, 255))
    fd.text((int(pw * 0.28), int(h * 0.48)), label_str, font=f_txt, fill=(22, 16, 18, 255))
    mask = Image.new("L", (pw, h), 0)
    ImageDraw.Draw(mask).polygon([(200, 0), (pw, 0), (pw - 200, h), (0, h)], fill=255)
    panel.paste(fill, (0, 0), mask)
    return panel


def draw_dialogue_bar(img, draw, w, h, t, ms, blink, portrait_cache, speaker, captions, f_sub, f_mono):
    ps = 132 if w >= 1000 else 108
    margin = 54 if w >= 1000 else 28
    bar_y = h - ps - (46 if w >= 1000 else 72)

    px, py = margin, bar_y
    draw.rectangle([px - 4, py - 4, px + ps + 4, py + ps + 4], fill=(181, 135, 82))
    draw.rectangle([px, py, px + ps, py + ps], fill=(38, 22, 30))
    port = portrait_cache[(ms, blink)]
    pad = (ps - port.width) // 2
    bounce = -2 if ms == 2 else (-1 if ms == 1 else 0)
    img.paste(port, (px + pad, py + pad + bounce), port)

    dx0, dy0, dx1, dy1 = px + ps + 16, bar_y + 8, w - margin, bar_y + ps
    draw.rectangle([dx0, dy0, dx1, dy1], fill=(24, 13, 18), outline=(181, 135, 82), width=2)

    tag_w = max(84, int(draw.textlength(speaker, font=f_mono)) + 28)
    draw.rectangle([dx0 + 16, dy0 - 14, dx0 + 16 + tag_w, dy0 + 12], fill=(24, 13, 18), outline=(181, 135, 82), width=2)
    draw.text((dx0 + 30, dy0 - 9), speaker, font=f_mono, fill=(238, 174, 88))

    active = None
    for ch in captions:
        if ch["start"] <= t <= ch["end"]:
            active = ch
            break
    if active is None and captions and t > captions[-1]["start"]:
        active = captions[-1]

    if active:
        words = active["text"].split()
        frac = max(0.0, min(0.999, (t - active["start"]) / max(0.1, active["end"] - active["start"])))
        active_idx = int(frac * len(words))
        max_w = (dx1 - dx0) - 48
        lines, cur, cur_w = [], [], 0
        for idx, word in enumerate(words):
            ww = draw.textlength(word + " ", font=f_sub)
            if cur and cur_w + ww > max_w:
                lines.append(cur)
                cur, cur_w = [(idx, word)], ww
            else:
                cur.append((idx, word))
                cur_w += ww
        if cur:
            lines.append(cur)

        sy = dy0 + (36 if len(lines) == 1 else 18)
        for line in lines[:2]:
            cx = dx0 + 24
            for idx, word in line:
                col = (245, 183, 98) if idx == active_idx else ((248, 242, 234) if idx < active_idx else (196, 182, 176))
                draw.text((cx, sy), word, font=f_sub, fill=col)
                cx += draw.textlength(word + " ", font=f_sub)
            sy += 36


def main():
    ap = argparse.ArgumentParser(description="Render a Pixel Editorial motion-graphic video.")
    ap.add_argument("--audio", required=True, help="Path to voiceover WAV or MP3.")
    ap.add_argument("--sprite", required=True, help="Path to transparent character PNG.")
    ap.add_argument("--character", default="deep", help="Character key in cast_manifest.json.")
    ap.add_argument("--manifest", required=True, help="Path to cast_manifest.json.")
    ap.add_argument("--scenes", required=True, help="Path to scenes JSON (captions, badge, cards, wipe).")
    ap.add_argument("--aspect", choices=["16:9", "9:16"], default="16:9")
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--qa-dir", default=None, help="Optional directory to dump QA keyframes.")
    ap.add_argument("--output", required=True, help="Output MP4 path.")
    args = ap.parse_args()

    w, h = (1280, 720) if args.aspect == "16:9" else (720, 1280)
    with open(args.manifest, "r", encoding="utf-8") as fh:
        manifest = json.load(fh)
    if args.character not in manifest["characters"]:
        raise SystemExit(f"Unknown --character '{args.character}'. Choose one of: {', '.join(manifest['characters'])}")
    char_cfg = manifest["characters"][args.character]
    with open(args.scenes, "r", encoding="utf-8") as fh:
        scene_cfg = json.load(fh)

    wav_path, cleanup_wav = ensure_wav(args.audio)
    total_dur, total_frames, mouth_states = analyze_audio_rms(wav_path, args.fps)

    port_sz = 112 if args.aspect == "16:9" else 92
    st_h = 430 if args.aspect == "16:9" else 640
    portrait_cache, standing_cache = build_sprite_rig(args.sprite, char_cfg, port_sz, st_h)
    bg_base = build_vignette_bg(w, h)

    f_sub = find_font(BOLD_FONTS, 26 if args.aspect == "16:9" else 22)
    f_card_h = find_font(BOLD_FONTS, 20)
    f_card_b = find_font(REG_FONTS, 16)
    f_mono = find_font(MONO_FONTS, 14)
    f_wipe_n = find_font(BOLD_FONTS, 112)
    f_wipe_t = find_font(BOLD_FONTS, 34)

    wipe_cfg = scene_cfg.get("wipe")
    wipe_panel = None
    if wipe_cfg:
        wipe_panel = build_wipe_panel(w, h, wipe_cfg.get("number", "02"), wipe_cfg.get("title", "NEXT"), f_wipe_n, f_wipe_t)

    os.makedirs(os.path.dirname(os.path.abspath(args.output)), exist_ok=True)
    if args.qa_dir:
        os.makedirs(args.qa_dir, exist_ok=True)

    cmd = [
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-nostats",
        "-f", "rawvideo", "-vcodec", "rawvideo",
        "-s", f"{w}x{h}", "-pix_fmt", "rgb24", "-r", str(args.fps),
        "-i", "-", "-i", args.audio,
        "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-pix_fmt", "yuv420p",
        "-af", "apad", "-c:a", "aac", "-b:a", "192k", "-shortest", args.output,
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)

    speaker = scene_cfg.get("speaker", char_cfg.get("display_name", "HOST"))
    badge = scene_cfg.get("badge", "PIXEL EDITORIAL")
    callout = scene_cfg.get("callout", {"title": "REUSABLE SKILL", "headline": "Consistent pixel edits.", "sub": "Drop sprite + voiceover."})
    captions = scene_cfg.get("captions", [])

    qa_indices = {int(total_frames * 0.25), int(total_frames * 0.75)}
    if wipe_cfg:
        qa_indices.add(int((wipe_cfg["start"] + wipe_cfg.get("duration", 0.65) / 2) * args.fps))

    for f in range(total_frames):
        t = f / args.fps
        ms = mouth_states[f]
        blink = (f % 93) in (70, 71, 72)

        img = bg_base.copy()
        draw = ImageDraw.Draw(img)

        # Top-left pill badge
        bw = max(220, int(draw.textlength(badge, font=f_mono)) + 56)
        draw.rounded_rectangle([40, 28, 40 + bw, 62], radius=17, fill=(38, 22, 29), outline=(110, 78, 62), width=1)
        draw.ellipse([54, 40, 64, 50], fill=(232, 157, 66))
        draw.text((74, 37), badge, font=f_mono, fill=(238, 226, 212))

        # Chalkboard callout card
        cw = 720 if args.aspect == "16:9" else (w - 56)
        cy = 340 if args.aspect == "16:9" else 220
        cx = 54 if args.aspect == "16:9" else 28
        draw.rounded_rectangle([cx, cy, cx + cw, cy + 150], radius=10, fill=(22, 42, 34), outline=(196, 138, 72), width=4)
        draw.text((cx + 28, cy + 22), callout["title"], font=f_mono, fill=(238, 174, 88))
        draw.text((cx + 28, cy + 56), callout["headline"], font=f_card_h, fill=(246, 240, 232))
        draw.text((cx + 28, cy + 92), callout["sub"], font=f_card_b, fill=(194, 212, 200))

        # Standing sprite
        st = standing_cache[(ms, blink)]
        bob = int(math.sin(t * 5.0) * 3) + (-2 if ms == 2 else 0)
        hx = (w - st.width - 70) if args.aspect == "16:9" else ((w - st.width) // 2)
        # The standing crop ends mid-thigh, so tuck its bottom edge behind the dialogue box
        # (same geometry as draw_dialogue_bar) to keep the cut hidden in both aspects.
        ps_bar = 132 if w >= 1000 else 108
        box_top = h - ps_bar - (46 if w >= 1000 else 72) + 8
        hy = box_top - st.height + 16 + bob
        img.paste(st, (hx, hy), st)

        draw_dialogue_bar(img, draw, w, h, t, ms, blink, portrait_cache, speaker, captions, f_sub, f_mono)

        if wipe_cfg and wipe_panel is not None:
            ws = wipe_cfg["start"]
            wd = wipe_cfg.get("duration", 0.65)
            if ws <= t <= ws + wd:
                wp = (t - ws) / wd
                x_pos = int(w - wp * (w + wipe_panel.width))
                img.paste(wipe_panel, (x_pos, 0), wipe_panel)

        if args.qa_dir and f in qa_indices:
            img.save(os.path.join(args.qa_dir, f"qa_frame_{f:04d}.png"))

        try:
            proc.stdin.write(img.tobytes())
        except BrokenPipeError:
            break  # ffmpeg exited early; its error is reported below

    try:
        proc.stdin.close()
    except BrokenPipeError:
        pass
    err = proc.stderr.read().decode("utf-8", errors="replace")
    ret = proc.wait()
    if cleanup_wav and os.path.exists(wav_path):
        os.remove(wav_path)
    if ret != 0:
        raise RuntimeError(f"ffmpeg failed:\n{err}")
    print(f"Rendered {args.output} ({total_dur:.2f}s, {total_frames} frames)")


if __name__ == "__main__":
    main()
