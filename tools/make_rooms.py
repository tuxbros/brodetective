#!/usr/bin/python3
"""Build the pixel-art home rooms for BroDetective 1.5 (dev tool, needs Pillow).

Input: for each home stage a generated "full" room (all five shop items) and a
"base" room (same picture with the items painted out), 1280x720. Output, in
data/home/: room-N.jpg (the base) and room-N-<item>.png (one transparent layer
per item, same size), so the game shows an item only after it is bought.

    python3 tools/make_rooms.py SRC_DIR
SRC_DIR holds room0-full.jpg, room0-base.jpg, room1-full.jpg ... room2-base.jpg.
"""
import os
import sys

from PIL import Image, ImageChops, ImageDraw, ImageFilter

OUT_SIZE = (960, 540)
# boxes in 1024x576 coordinates (scaled to the source size below)
BOXES = {
    0: {"hat": (618, 50, 712, 175), "lamp": (330, 128, 598, 348),
        "plant": (595, 205, 676, 314), "poster": (886, 38, 1012, 212),
        "cat": (696, 422, 858, 538)},
    1: {"hat": (553, 38, 642, 168), "lamp": (300, 128, 540, 332),
        "plant": (533, 193, 607, 292), "poster": (783, 43, 892, 197),
        "cat": (618, 405, 764, 508)},
    2: {"hat": (536, 38, 617, 162), "lamp": (285, 135, 518, 332),
        "plant": (513, 193, 592, 292), "poster": (756, 48, 867, 197),
        "cat": (632, 405, 774, 508)},
}
# parts of the full picture that belong in every room (the pilot's Lupe)
ALWAYS = {0: [(478, 288, 562, 350)]}


def scaled(box, size):
    fx, fy = size[0] / 1024, size[1] / 576
    return (int(box[0] * fx), int(box[1] * fy), int(box[2] * fx), int(box[3] * fy))


def box_mask(size, box, feather):
    m = Image.new("L", size, 0)
    ImageDraw.Draw(m).rectangle(box, fill=255)
    return m.filter(ImageFilter.GaussianBlur(feather))


def build(src, out, stage):
    full = Image.open(os.path.join(src, "room%d-full.jpg" % stage)).convert("RGB")
    base = Image.open(os.path.join(src, "room%d-base.jpg" % stage)).convert("RGB")
    base = base.resize(full.size, Image.LANCZOS)
    for b in ALWAYS.get(stage, []):
        base = Image.composite(full, base, box_mask(full.size, scaled(b, full.size), 3))
    diff = ImageChops.difference(full, base).convert("L")
    base.resize(OUT_SIZE, Image.LANCZOS).save(
        os.path.join(out, "room-%d.jpg" % stage), quality=90)
    for item, b in BOXES[stage].items():
        box = scaled(b, full.size)
        changed = diff.point(lambda v: 255 if v > 16 else 0).filter(ImageFilter.MaxFilter(9))
        if item == "lamp":   # the glow fades out, so keep every soft change
            soft = diff.point(lambda v: min(255, v * 10))
            changed = ImageChops.lighter(changed, soft)
        changed = changed.filter(ImageFilter.GaussianBlur(3))
        alpha = ImageChops.multiply(changed, box_mask(full.size, box, 10 if item == "lamp" else 4))
        layer = full.copy()
        layer.putalpha(alpha)
        layer.resize(OUT_SIZE, Image.LANCZOS).save(
            os.path.join(out, "room-%d-%s.png" % (stage, item)), optimize=True)


def main():
    src = sys.argv[1]
    out = os.path.join(os.path.dirname(__file__), "..", "data", "home")
    for stage in BOXES:
        build(src, out, stage)
        print("room", stage, "done")


if __name__ == "__main__":
    main()
