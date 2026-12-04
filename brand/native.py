"""Native-look looping list Reels: a real stock clip with a static list on top.

Why: the faceless Reels that break out (1M on a 6K UK account, 490K and 430K on small
Australian accounts, Nov 2026 vidIQ outliers) are a looping real-world clip (escalator,
skyline, beach) with the whole list on screen from frame one, music only. People pause
to read, the clip loops, watch time beats the length. Our branded motion cards read as
ads; this reads like a post from a person.

Usage in a post's make.py:
    from native import native_list
    native_list(__file__, brand="rp", clip="broll.mp4",
                hook="THINGS YOU CAN'T CLAIM AT TAX TIME",
                items=["Normal trips between home and work", ...],
                kicker="2026–27 · AUSTRALIA", cta="Comment CLAIM for the free Claim Sheet",
                seconds=11)
Writes reel.mp4 (1080x1920, 30 fps, H.264 + silent AAC) and cover.jpg next to make.py.
The clip comes from vidIQ find_broll (free stock, portrait). Keep the raw clip out of git:
make.py deletes it after rendering unless keep_clip=True; credit goes in post.json "broll_credit".
Text stays inside the middle 1080x1350 (grid crop) and clear of Instagram's bottom UI.
"""
import os, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1920
SAFE_TOP, SAFE_BOT = 300, 1600          # middle 1080x1350 is 285..1635
FONT_DIR = "/usr/share/fonts/opentype/inter"
ACCENT = {"rp": (255, 226, 77), "rt": (201, 161, 95)}     # refund yellow / brass
HANDLE = {"rp": "@returnpolicy.au", "rt": "@retained.au"}


def _font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


def _wrap(draw, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= width:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def overlay(brand, hook, items, kicker="", cta="", numbered=True, hook_size=74, item_size=46, note=""):
    """Transparent 1080x1920 PNG: white hook box, outlined list, accent CTA. Shrinks to fit."""
    acc = ACCENT[brand]
    for shrink in range(0, 12):
        hs, isz = hook_size - shrink * 3, item_size - shrink * 2
        img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d, sd = ImageDraw.Draw(img), ImageDraw.Draw(shadow)
        fh, fi, fk = _font("Inter-ExtraBold.otf", hs), _font("Inter-Bold.otf", isz), _font("Inter-SemiBold.otf", 30)
        x0, maxw = 72, W - 144
        y = SAFE_TOP
        if kicker:
            d.text((x0, y), kicker.upper(), font=fk, fill=acc + (255,), stroke_width=3, stroke_fill=(0, 0, 0, 200))
            y += 52
        # hook: black text on white boxes, one box per line (Instagram's "highlight" text style)
        for line in _wrap(d, hook, fh, maxw - 40):
            tw = d.textlength(line, font=fh)
            box = (x0 - 4, y, x0 + tw + 36, y + hs + 30)
            d.rounded_rectangle(box, radius=14, fill=(255, 255, 255, 255))
            d.text((x0 + 16, y + 10), line, font=fh, fill=(12, 12, 12, 255))
            y += hs + 38
        y += 26
        gap = int(isz * 0.55)
        for i, it in enumerate(items, 1):
            label = f"{i}. " if numbered else "• "
            lw = d.textlength(label, font=fi)
            for j, line in enumerate(_wrap(d, it, fi, maxw - lw)):
                tx = x0 + (0 if j == 0 else lw)
                txt = (label + line) if j == 0 else line
                sd.text((tx + 3, y + 4), txt, font=fi, fill=(0, 0, 0, 170))
                d.text((tx, y), txt, font=fi, fill=(255, 255, 255, 255), stroke_width=4, stroke_fill=(0, 0, 0, 235))
                y += int(isz * 1.18)
            y += gap - int(isz * 0.18)
        if note:
            fn = _font("Inter-SemiBold.otf", max(26, isz - 18))
            for line in _wrap(d, note, fn, maxw):
                d.text((x0, y), line, font=fn, fill=(235, 235, 235, 255), stroke_width=3, stroke_fill=(0, 0, 0, 220))
                y += int((isz - 18) * 1.3)
            y += 10
        if cta:
            y += 14
            fc = _font("Inter-ExtraBold.otf", isz)
            for line in _wrap(d, cta, fc, maxw):
                d.text((x0, y), line, font=fc, fill=acc + (255,), stroke_width=4, stroke_fill=(0, 0, 0, 235))
                y += int(isz * 1.2)
        if y <= SAFE_BOT:
            break
    else:
        raise ValueError("list too long to fit the safe area; cut items")
    fh2 = _font("Inter-SemiBold.otf", 28)
    d.text((x0, SAFE_BOT + 8), HANDLE[brand], font=fh2, fill=(255, 255, 255, 210), stroke_width=3, stroke_fill=(0, 0, 0, 200))
    shadow = shadow.filter(ImageFilter.GaussianBlur(4))
    return Image.alpha_composite(shadow, img)


def native_list(make_file, brand, clip, hook, items, kicker="", cta="", seconds=11, numbered=True,
                darken=0.42, keep_clip=False, note="", **kw):
    here = os.path.dirname(os.path.abspath(make_file))
    clip = clip if os.path.isabs(clip) else os.path.join(here, clip)
    png = os.path.join(here, "_overlay.png")
    overlay(brand, hook, items, kicker, cta, numbered, note=note, **kw).save(png)
    out, cover = os.path.join(here, "reel.mp4"), os.path.join(here, "cover.jpg")
    # cover-crop the clip to 9:16, loop it if short, darken so white text reads, overlay the list
    vf = (f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps=30,setsar=1,"
          f"eq=brightness=-0.04:saturation=0.92,"
          f"drawbox=x=0:y=0:w={W}:h={H}:color=black@{darken}:t=fill[bg];[bg][1:v]overlay=0:0,format=yuv420p[v]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-stream_loop", "-1", "-i", clip, "-loop", "1", "-i", png,
                    "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=48000",
                    "-filter_complex", vf, "-map", "[v]", "-map", "2:a", "-t", str(seconds),
                    "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-profile:v", "high", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", "-shortest", out], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "0.3", "-i", out, "-frames:v", "1", "-q:v", "2", cover], check=True)
    os.remove(png)
    if not keep_clip and os.path.exists(clip):
        os.remove(clip)
    print("wrote", out)
