#!/usr/bin/python3
"""Build-time helper: draws the flat pictures and the coin icon (needs Pillow).

The app itself only loads the finished PNGs, so it needs no drawing library.
Copyright (c) 2026 Tux Bros — MIT
"""
import os
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
S = 3  # supersampling
W, H = 360, 260


def flat(lamp, hat):
    im = Image.new("RGBA", (W * S, H * S))
    d = ImageDraw.Draw(im, "RGBA")
    s = lambda *v: [int(x * S) for x in v]
    wall = (204, 179, 140) if lamp else (54, 48, 61)
    floor = (133, 92, 56) if lamp else (43, 31, 26)
    d.rectangle(s(0, 0, W, H * 0.72), fill=wall)
    d.rectangle(s(0, H * 0.72, W, H), fill=floor)
    # window with moon
    wx, wy, ww, wh = W * .06, H * .10, W * .22, H * .36
    d.rectangle(s(wx, wy, wx + ww, wy + wh), fill=(26, 36, 77))
    mx, my, mr = wx + ww * .65, wy + wh * .32, ww * .14
    d.ellipse(s(mx - mr, my - mr, mx + mr, my + mr), fill=(242, 237, 199))
    fr = (89, 64, 41)
    d.rectangle(s(wx, wy, wx + ww, wy + wh), outline=fr, width=4 * S)
    d.line(s(wx + ww / 2, wy, wx + ww / 2, wy + wh), fill=fr, width=3 * S)
    # desk
    dx, dy, dw = W * .56, H * .62, W * .38
    desk = (115, 77, 46) if lamp else (56, 38, 26)
    d.rectangle(s(dx, dy, dx + dw, dy + H * .06), fill=desk)
    d.rectangle(s(dx + 6, dy + H * .06, dx + 14, dy + H * .28), fill=desk)
    d.rectangle(s(dx + dw - 14, dy + H * .06, dx + dw - 6, dy + H * .28), fill=desk)
    d.rectangle(s(dx + dw * .12, dy - H * .045, dx + dw * .40, dy), fill=(77, 115, 166))
    if lamp:
        lx = dx + dw * .72
        glow = Image.new("RGBA", im.size)
        gd = ImageDraw.Draw(glow)
        r = H * .20
        gd.ellipse(s(lx - r, dy - H * .16 - r, lx + r, dy - H * .16 + r), fill=(255, 217, 102, 70))
        im.alpha_composite(glow)
        d = ImageDraw.Draw(im, "RGBA")
        d.rectangle(s(lx - 2, dy - H * .14, lx + 2, dy), fill=(64, 51, 38))
        d.polygon(s(lx - 20, dy - H * .12, lx + 20, dy - H * .12, lx + 11, dy - H * .27, lx - 11, dy - H * .27),
                  fill=(242, 199, 77))
    # portrait
    cx, cy, r = W * .31, H * .60, 62
    av = Image.open(os.path.join(DATA, "detective.jpg")).convert("RGBA").resize((r * 2 * S, r * 2 * S))
    mask = Image.new("L", av.size, 0)
    ImageDraw.Draw(mask).ellipse((0, 0, av.size[0] - 1, av.size[1] - 1), fill=255)
    im.paste(av, (int((cx - r) * S), int((cy - r) * S)), mask)
    d = ImageDraw.Draw(im, "RGBA")
    d.ellipse(s(cx - r, cy - r, cx + r, cy + r), outline=(125, 92, 255), width=3 * S)
    if hat:
        top, wd = cy - r + 2, 100
        crown, dark = (102, 69, 41), (31, 23, 18)
        d.pieslice(s(cx - wd * .33, top - wd * .40, cx + wd * .33, top + wd * .20), 180, 360, fill=crown)
        d.rectangle(s(cx - wd * .33, top - wd * .10, cx + wd * .33, top), fill=crown)
        d.rectangle(s(cx - wd * .33, top - wd * .07, cx + wd * .33, top + wd * .01), fill=dark)
        d.ellipse(s(cx - wd * .60, top - wd * .03, cx + wd * .60, top + wd * .17), fill=(77, 51, 31))
    if not lamp:
        im.alpha_composite(Image.new("RGBA", im.size, (0, 0, 0, 46)))
    return im.resize((W, H), Image.LANCZOS).convert("RGB")


def coin():
    n = 18 * 4
    im = Image.new("RGBA", (n, n))
    d = ImageDraw.Draw(im)
    d.ellipse((4, 4, n - 4, n - 4), fill=(240, 191, 64))
    d.ellipse((16, 16, n - 16, n - 16), outline=(189, 140, 31), width=6)
    return im.resize((18, 18), Image.LANCZOS)


def overlay(kind):
    """Transparent 360x260 layers drawn over the flat for the 1.1 cosmetics."""
    im = Image.new("RGBA", (W * S, H * S))
    d = ImageDraw.Draw(im, "RGBA")
    s = lambda *v: [int(x * S) for x in v]
    if kind == "poster":           # gym poster on the wall: a dumbbell
        d.rectangle(s(182, 16, 230, 84), fill=(236, 226, 205), outline=(89, 64, 41), width=2 * S)
        d.rectangle(s(186, 20, 226, 80), fill=(125, 92, 255))
        d.rectangle(s(194, 47, 218, 53), fill=(240, 240, 240))
        for x in (190, 214):
            d.rectangle(s(x, 40, x + 8, 60), fill=(240, 240, 240))
    elif kind == "plant":          # a plant in a pot on the floor
        d.polygon(s(12, 222, 46, 222, 41, 252, 17, 252), fill=(176, 98, 58))
        for cx, cy, r in ((29, 196, 16), (18, 208, 11), (40, 206, 12), (29, 180, 10)):
            d.ellipse(s(cx - r, cy - r, cx + r, cy + r), fill=(77, 140, 77))
        d.line(s(29, 222, 29, 186), fill=(52, 99, 52), width=2 * S)
    elif kind == "cat":            # a sleeping cat under the desk
        d.ellipse(s(262, 226, 310, 250), fill=(64, 58, 66))
        d.ellipse(s(296, 220, 318, 240), fill=(64, 58, 66))
        d.polygon(s(299, 224, 302, 213, 307, 222), fill=(64, 58, 66))
        d.polygon(s(309, 222, 314, 212, 316, 225), fill=(64, 58, 66))
        d.arc(s(250, 230, 276, 252), 90, 250, fill=(64, 58, 66), width=4 * S)
        d.line(s(303, 231, 307, 231), fill=(240, 220, 120), width=1 * S)
        d.line(s(310, 231, 314, 231), fill=(240, 220, 120), width=1 * S)
    return im.resize((W, H), Image.LANCZOS)


def lock():
    n = 48 * 4
    im = Image.new("RGBA", (n, n))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((36, 84, n - 36, n - 20), radius=18, fill=(240, 192, 64))
    d.arc((60, 20, n - 60, 130), 180, 360, fill=(240, 192, 64), width=18)
    d.line((60, 76, 60, 90), fill=(240, 192, 64), width=18)
    d.line((n - 61, 76, n - 61, 90), fill=(240, 192, 64), width=18)
    d.ellipse((n / 2 - 14, 112, n / 2 + 14, 140), fill=(60, 44, 20))
    d.rectangle((n / 2 - 6, 130, n / 2 + 6, 156), fill=(60, 44, 20))
    return im.resize((48, 48), Image.LANCZOS)


if __name__ == "__main__":
    for kind in ("poster", "plant", "cat"):
        overlay(kind).save(os.path.join(DATA, "flat-%s.png" % kind), optimize=True)
    lock().save(os.path.join(DATA, "lock.png"))
    for lamp in (0, 1):
        for hat in (0, 1):
            flat(lamp, hat).save(os.path.join(DATA, "flat-%d%d.png" % (lamp, hat)), optimize=True)
    coin().save(os.path.join(DATA, "coin.png"))
