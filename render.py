#!/usr/bin/env python3
"""Render the entry image procedurally with Pillow.

Scene: a tiny orange tabby kitten peeking out of a warm knitted basket,
front paws draped over the rim, a red ball of yarn beside it, golden
afternoon light. No text in the image. Output: entry.png, 1024x1024.
"""
import math
import random
from PIL import Image, ImageDraw, ImageFilter

W = H = 1024
OUT = "entry.png"
random.seed(7)

ORANGE = (232, 146, 74)
ORANGE_D = (206, 118, 48)
ORANGE_L = (246, 178, 110)
CREAM = (252, 236, 205)
PINK = (244, 164, 170)
PINK_D = (228, 120, 130)
BROWN = (146, 98, 58)
BROWN_D = (112, 74, 42)
TAN = (196, 148, 96)

img = Image.new("RGB", (W, H))
d = ImageDraw.Draw(img, "RGBA")

# ---------- background: warm vertical gradient + glow ----------
for y in range(H):
    t = y / H
    r = int(253 - 26 * t)
    g = int(226 - 52 * t)
    b = int(178 - 42 * t)
    d.line([(0, y), (W, y)], fill=(r, g, b))

# soft radial glow behind the kitten
glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.ellipse([212, 110, 812, 710], fill=(255, 244, 200, 150))
glow = glow.filter(ImageFilter.GaussianBlur(90))
img.paste(glow, (0, 0), glow)
d = ImageDraw.Draw(img, "RGBA")

# sun rays (very soft)
for ang in range(0, 360, 24):
    a = math.radians(ang)
    x1 = 512 + 90 * math.cos(a)
    y1 = 400 + 90 * math.sin(a)
    x2 = 512 + 620 * math.cos(a)
    y2 = 400 + 620 * math.sin(a)
    d.line([(x1, y1), (x2, y2)], fill=(255, 238, 180, 26), width=46)

# bokeh dots
for (x, y, r, a) in [(140, 170, 26, 60), (880, 130, 20, 50), (920, 300, 30, 45),
                     (90, 420, 18, 55), (150, 760, 22, 40), (900, 700, 16, 50),
                     (820, 880, 24, 38), (210, 920, 18, 42)]:
    d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 250, 225, a))

# ---------- basket ----------
# body: rounded trapezoid with weave
basket = Image.new("RGBA", (W, H), (0, 0, 0, 0))
bd = ImageDraw.Draw(basket)
bd.rounded_rectangle([150, 660, 874, 1010], radius=60, fill=(178, 128, 74, 255))
# weave: horizontal bands
for y in range(700, 1000, 44):
    bd.line([(158, y), (866, y)], fill=(146, 98, 58, 255), width=10)
    bd.line([(158, y + 22), (866, y + 22)], fill=(214, 168, 110, 255), width=6)
# weave: vertical strands
for x in range(190, 860, 52):
    bd.line([(x, 668), (x, 1004)], fill=(146, 98, 58, 255), width=8)
# rim
bd.ellipse([132, 620, 892, 730], fill=(196, 148, 96, 255))
bd.ellipse([132, 620, 892, 730], outline=(146, 98, 58, 255), width=8)
bd.ellipse([168, 648, 856, 706], fill=(120, 78, 44, 255))
basket = basket.filter(ImageFilter.GaussianBlur(1.2))
img.paste(basket, (0, 0), basket)
d = ImageDraw.Draw(img, "RGBA")

# ---------- kitten ----------
# helper: soft shadow under head
d.ellipse([330, 620, 700, 700], fill=(120, 78, 44, 60))

# ears (behind head) — big and clearly visible
def ear(cx, cy, flip):
    # outer triangle, slightly rounded via polygon + ellipse tip
    pts = [(cx - 96, cy + 46), (cx - 38, cy - 158), (cx + 80, cy + 22)]
    if flip:
        pts = [(cx + 96, cy + 46), (cx + 38, cy - 158), (cx - 80, cy + 22)]
    d.polygon(pts, fill=ORANGE_D)
    inner = [(cx - 58, cy + 22), (cx - 28, cy - 92), (cx + 44, cy + 8)]
    if flip:
        inner = [(cx + 58, cy + 22), (cx + 28, cy - 92), (cx - 44, cy + 8)]
    d.polygon(inner, fill=PINK)

ear(380, 330, False)
ear(644, 330, True)

# little fur tuft between the ears
d.polygon([(500, 246), (512, 216), (524, 246)], fill=ORANGE_D)
d.polygon([(486, 250), (494, 224), (504, 250)], fill=ORANGE)

# head: big round shape
d.ellipse([288, 250, 736, 660], fill=ORANGE)
# cheeks fluff
d.ellipse([288, 470, 430, 620], fill=ORANGE_L)
d.ellipse([594, 470, 736, 620], fill=ORANGE_L)

# forehead tabby stripes (soft curved arcs)
for (x0, y0, x1, y1, s, e) in [(448, 272, 478, 332, 200, 340), (494, 260, 522, 324, 200, 340),
                              (540, 260, 568, 324, 200, 340), (584, 272, 614, 332, 200, 340)]:
    d.arc([x0, y0, x1, y1], start=s, end=e, fill=ORANGE_D, width=13)
# side stripes on head edges
for (x, y) in [(306, 380), (312, 430), (712, 380), (706, 430)]:
    d.line([(x, y), (x + 26, y + 8)], fill=ORANGE_D, width=10)

# fur texture: short strokes around head rim
for _ in range(260):
    ang = random.uniform(0, 2 * math.pi)
    # only near the rim of the head ellipse
    rx, ry = 224, 205
    x = 512 + rx * math.cos(ang) * random.uniform(0.86, 1.0)
    y = 455 + ry * math.sin(ang) * random.uniform(0.86, 1.0)
    ln = random.uniform(8, 18)
    col = random.choice([ORANGE_L, ORANGE_D, (250, 196, 130)])
    d.line([(x, y), (x + ln * math.cos(ang + 1.57), y + ln * math.sin(ang + 1.57))],
           fill=col, width=3)

# ---------- eyes: big, round, amber-green with highlights ----------
def eye(cx, cy):
    # white of eye (barely visible), iris, pupil, highlights
    d.ellipse([cx - 62, cy - 66, cx + 62, cy + 66], fill=(255, 248, 235))
    d.ellipse([cx - 52, cy - 56, cx + 52, cy + 56], fill=(126, 148, 62))  # green iris
    d.ellipse([cx - 52, cy - 56, cx + 52, cy + 56], outline=(90, 110, 40), width=4)
    # iris radial streaks
    for k in range(12):
        a = math.radians(k * 30)
        d.line([(cx + 14 * math.cos(a), cy + 14 * math.sin(a)),
                (cx + 48 * math.cos(a), cy + 48 * math.sin(a))],
               fill=(158, 178, 84), width=4)
    d.ellipse([cx - 26, cy - 30, cx + 26, cy + 30], fill=(30, 24, 18))  # pupil
    d.ellipse([cx - 26, cy - 30, cx + 26, cy + 30], outline=(20, 16, 12), width=3)
    d.ellipse([cx - 22, cy - 42, cx + 6, cy - 14], fill=(255, 255, 255))  # big highlight
    d.ellipse([cx + 14, cy + 18, cx + 30, cy + 34], fill=(255, 255, 255, 220))  # small highlight
    # upper lash line
    d.arc([cx - 62, cy - 66, cx + 62, cy + 66], start=180, end=360, fill=(90, 60, 30), width=7)

eye(408, 452)
eye(616, 452)

# ---------- nose, mouth, blush, whiskers ----------
# nose: small pink triangle
d.polygon([(512, 540), (486, 516), (538, 516)], fill=PINK_D)
d.polygon([(512, 540), (486, 516), (538, 516)], outline=(200, 90, 100), width=3)
# philtrum + mouth (omega shape)
d.line([(512, 540), (512, 566)], fill=(120, 70, 50), width=5)
d.arc([478, 556, 512, 592], start=0, end=180, fill=(120, 70, 50), width=5)
d.arc([512, 556, 546, 592], start=0, end=180, fill=(120, 70, 50), width=5)
# blush
d.ellipse([330, 540, 396, 578], fill=(244, 150, 140, 110))
d.ellipse([628, 540, 694, 578], fill=(244, 150, 140, 110))
# whiskers (shorter, gently angled)
for (sx, sy, ex, ey) in [(336, 522, 238, 500), (338, 550, 244, 552), (340, 576, 252, 600),
                         (688, 522, 786, 500), (686, 550, 780, 552), (684, 576, 772, 600)]:
    d.line([(sx, sy), (ex, ey)], fill=(255, 250, 240, 200), width=4)

# ---------- front paws draped over the basket rim ----------
def paw(cx, cy):
    d.ellipse([cx - 62, cy - 44, cx + 62, cy + 44], fill=ORANGE)
    d.ellipse([cx - 62, cy - 44, cx + 62, cy + 44], outline=ORANGE_D, width=4)
    # toe lines
    for dx in (-24, 0, 24):
        d.line([(cx + dx, cy + 6), (cx + dx, cy + 38)], fill=ORANGE_D, width=5)
    # pink toe beans hint
    d.ellipse([cx - 30, cy + 18, cx + 30, cy + 40], fill=(244, 164, 170, 90))

paw(392, 700)
paw(632, 700)

# ---------- yarn ball + loose strand ----------
# ball at right of basket
d.ellipse([790, 830, 950, 990], fill=(214, 72, 84))
for k in range(7):
    y = 850 + k * 20
    d.arc([790, y - 30, 950, y + 60], start=200, end=340, fill=(170, 40, 52), width=6)
    d.arc([790, y - 10, 950, y + 40], start=20, end=160, fill=(240, 120, 130), width=5)
d.ellipse([790, 830, 950, 990], outline=(170, 40, 52), width=5)
# loose yarn strand curling from ball to paw
pts = []
for t in range(0, 101):
    tt = t / 100
    x = 800 - 170 * tt + 30 * math.sin(tt * 9)
    y = 880 - 150 * tt + 26 * math.sin(tt * 7)
    pts.append((x, y))
d.line(pts, fill=(214, 72, 84), width=7)

# ---------- tiny butterfly above ear (fresh moment) ----------
bx, by = 760, 250
d.ellipse([bx - 34, by - 18, bx - 4, by + 14], fill=(126, 148, 220))
d.ellipse([bx + 4, by - 18, bx + 34, by + 14], fill=(126, 148, 220))
d.ellipse([bx - 26, by + 8, bx - 4, by + 30], fill=(150, 170, 235))
d.ellipse([bx + 4, by + 8, bx + 26, by + 30], fill=(150, 170, 235))
d.line([(bx, by - 8), (bx, by + 26)], fill=(60, 50, 40), width=4)

# ---------- gentle vignette + final soften ----------
img = img.filter(ImageFilter.GaussianBlur(0.4))
vig = Image.new("L", (W, H), 0)
vd = ImageDraw.Draw(vig)
vd.ellipse([-140, -140, W + 140, H + 140], fill=255)
vig = vig.filter(ImageFilter.GaussianBlur(120))
dark = Image.new("RGB", (W, H), (120, 70, 30))
img = Image.composite(img, dark, vig.point(lambda p: 255 - int((255 - p) * 0.18)))

img.save(OUT, "PNG", optimize=True)
print("saved", OUT, img.size)
