#!/usr/bin/env python3
"""Draw entry.png for news-image-20261127 (Friday 27 November 2026).

Direct-draw with Python + Pillow: one structured STORIES list is the
single source of truth; masthead counts, region chips, the six-figure
strip and the map legend are all computed from the stories that are
actually shown. Layout solver: if the page overflows, ALSO items are
dropped from the bottom -- fonts never shrink below their floors.

Usage:  python3 draw.py            (reads stories.py in this directory)
        python3 draw.py out.png    (writes to a chosen path)
Deterministic: no clock, no randomness, no network.
"""

import os
import sys
from collections import Counter

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import stories as S

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (26, 26, 26)
RED = (179, 32, 42)
DARK = (32, 32, 40)
GREY = (110, 108, 100)
LIGHT_LINE = (205, 198, 185)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS_I = "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf"
DJ_SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
DJ_SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
DJ_SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

_font_cache = {}


def font(path, size):
    key = (path, size)
    if key not in _font_cache:
        try:
            _font_cache[key] = ImageFont.truetype(path, size)
        except OSError:
            alt = DJ_SERIF if "Serif" in path else (
                DJ_SANS_B if "Bold" in path else DJ_SANS)
            _font_cache[key] = ImageFont.truetype(alt, size)
    return _font_cache[key]


def F_serif(size):
    return font(SERIF, size)


def F_serif_r(size):
    return font(SERIF_R, size)


def F_sans(size):
    return font(SANS, size)


def F_sans_b(size):
    return font(SANS_B, size)


def F_sans_i(size):
    return font(SANS_I, size)


def wrap(dr, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if dr.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_lines(dr, text, fnt, max_w, max_lines):
    """Wrap text, then hard-truncate the last line with an ellipsis."""
    lines = wrap(dr, text, fnt, max_w)
    if len(lines) <= max_lines:
        return lines
    lines = lines[:max_lines]
    last = lines[-1]
    while last and dr.textlength(last + "\u2026", font=fnt) > max_w:
        last = last[:-1]
    lines[-1] = last + "\u2026"
    return lines


def trunc(dr, text, fnt, max_w):
    if dr.textlength(text, font=fnt) <= max_w:
        return text
    out = text
    while out and dr.textlength(out + "\u2026", font=fnt) > max_w:
        out = out[:-1]
    return out + "\u2026"


def rrect(dr, box, rad, fill=None, outline=None, width=1):
    dr.rounded_rectangle(box, radius=rad, fill=fill, outline=outline,
                         width=width)


# ---------------------------------------------------------------- scenes
# Each painter draws a full scene into (x, y, w, h) using normalised
# coordinates u in 0..242, v in 0..66 (ala jolly-condor draw.py).

def _sky(dr, x, y, w, h, top, bottom):
    for i in range(h):
        t = i / max(1, h - 1)
        c = tuple(int(top[k] + (bottom[k] - top[k]) * t) for k in range(3))
        dr.line([(x, y + i), (x + w, y + i)], fill=c)


def _stars(dr, x, y, w, h, n=26, col=(255, 255, 255)):
    for i in range(n):
        sx = x + ((i * 67 + 11) % max(1, w - 4)) + 2
        sy = y + ((i * 37 + 5) % max(1, h // 2))
        r = 1 if i % 3 else 2
        dr.ellipse([sx - r, sy - r, sx + r, sy + r], fill=col)


def _burst(dr, cx, cy, r, col=(255, 170, 40)):
    for k in range(10):
        ang = k * 36.28
        import math
        dx = math.cos(math.radians(ang)) * r
        dy = math.sin(math.radians(ang)) * r
        dr.line([(cx, cy), (cx + dx, cy + dy)], fill=col, width=3)
    dr.ellipse([cx - r // 2, cy - r // 2, cx + r // 2, cy + r // 2],
               fill=(255, 220, 90))
    dr.ellipse([cx - r // 4, cy - r // 4, cx + r // 4, cy + r // 4],
               fill=(255, 255, 255))


def _building(dr, x, y, w, h, col, lit=(255, 200, 90)):
    x, y, w, h = int(x), int(y), int(w), int(h)
    dr.rectangle([x, y, x + w, y + h], fill=col)
    for r in range(2, h - 4, 7):
        for c in range(3, w - 3, 7):
            if (r * 7 + c * 13) % 5:
                dr.rectangle([x + c, y + r, x + c + 3, y + r + 4],
                             fill=lit)


def _smoke(dr, x, y, w, h, col=(150, 148, 145)):
    for i, (dx, dy, r) in enumerate([(0, 0, 9), (8, -8, 12), (18, -16, 15),
                                     (30, -24, 12), (40, -30, 9)]):
        dr.ellipse([x + dx - r, y + dy - r, x + dx + r, y + dy + r],
                   fill=col)


def scene_gaza(dr, x, y, w, h):
    _sky(dr, x, y, w, h, (38, 42, 66), (120, 70, 60))
    _stars(dr, x, y, w, h)
    _building(dr, x + w * 0.04, y + h * 0.42, w * 0.22, h * 0.58,
              (24, 24, 30))
    _building(dr, x + w * 0.30, y + h * 0.30, w * 0.26, h * 0.70,
              (18, 18, 24))
    _building(dr, x + w * 0.60, y + h * 0.48, w * 0.20, h * 0.52,
              (28, 28, 36))
    _building(dr, x + w * 0.84, y + h * 0.38, w * 0.14, h * 0.62,
              (22, 22, 28))
    _smoke(dr, x + w * 0.36, y + h * 0.30, 10, 10)
    _burst(dr, x + w * 0.44, y + h * 0.34, 14)
    # drone silhouette top right
    dx, dy = x + w * 0.78, y + h * 0.14
    dr.ellipse([dx - 12, dy - 3, dx + 12, dy + 3], fill=(10, 10, 14))
    dr.line([(dx - 18, dy - 5), (dx + 18, dy - 5)], fill=(10, 10, 14),
            width=2)
    dr.line([(dx - 18, dy + 5), (dx + 18, dy + 5)], fill=(10, 10, 14),
            width=2)
    dr.line([(dx, dy + 3), (dx, dy + 12)], fill=(10, 10, 14), width=2)


def scene_storm(dr, x, y, w, h):
    _sky(dr, x, y, w, h, (52, 66, 84), (96, 104, 116))
    # parade balloon top right
    bx, by = x + w * 0.72, y + h * 0.20
    dr.ellipse([bx - 26, by - 20, bx + 26, by + 20], fill=(214, 48, 64))
    dr.polygon([(bx - 8, by + 18), (bx + 8, by + 18), (bx, by + 30)],
               fill=(214, 48, 64))
    dr.line([(bx, by + 30), (bx, y + h * 0.62)], fill=(60, 60, 60), width=1)
    # dark houses
    _building(dr, x + w * 0.05, y + h * 0.45, w * 0.24, h * 0.30,
              (20, 22, 30), lit=(40, 40, 40))
    _building(dr, x + w * 0.33, y + h * 0.52, w * 0.20, h * 0.23,
              (24, 26, 34), lit=(40, 40, 40))
    dr.rectangle([x + w * 0.05, y + h * 0.45, x + w * 0.29, y + h * 0.75],
                 outline=(255, 200, 90), width=1)
    # flooded street
    dr.rectangle([x, y + h * 0.75, x + w, y + h], fill=(70, 95, 125))
    for i in range(8):
        rx = x + ((i * 53 + 9) % int(w - 20)) + 10
        ry = y + h * 0.80 + (i % 3) * h * 0.06
        dr.line([(rx, ry), (rx + 22, ry)], fill=(180, 205, 230), width=2)
    # rain streaks
    for i in range(24):
        rx = x + ((i * 41 + 7) % int(w))
        ry = y + ((i * 29 + 3) % int(h * 0.7))
        dr.line([(rx, ry), (rx - 3, ry + 9)], fill=(190, 200, 215), width=1)


def scene_marquez(dr, x, y, w, h):
    _sky(dr, x, y, w, h, (240, 120, 60), (250, 200, 120))
    # grandstand
    dr.rectangle([x, y + h * 0.10, x + w, y + h * 0.34], fill=(60, 60, 70))
    for i in range(14):
        dr.ellipse([x + 8 + i * (w - 16) // 14, y + h * 0.16, x + 16 + i *
                    (w - 16) // 14, y + h * 0.24], fill=(230, 230, 230))
    # track
    dr.rectangle([x, y + h * 0.55, x + w, y + h], fill=(48, 48, 52))
    dr.line([(x, y + h * 0.72), (x + w, y + h * 0.72)], fill=(255, 255, 255),
            width=2)
    # leaning bike + rider (bigger, centred)
    cx, cy = x + w * 0.42, y + h * 0.60
    dr.ellipse([cx - 38, cy - 6, cx + 38, cy + 8], fill=(200, 20, 30))
    dr.ellipse([cx - 44, cy + 2, cx - 20, cy + 16], fill=(20, 20, 20))
    dr.ellipse([cx + 20, cy + 2, cx + 44, cy + 16], fill=(20, 20, 20))
    dr.polygon([(cx - 8, cy - 6), (cx + 14, cy - 36), (cx + 26, cy - 30),
                (cx + 10, cy - 4)], fill=(255, 255, 255))
    dr.ellipse([cx + 8, cy - 44, cx + 22, cy - 30], fill=(200, 20, 30))
    # farewell cards on pit wall (right)
    for i, col in enumerate([(255, 255, 255), (255, 220, 90),
                             (255, 255, 255)]):
        dr.rectangle([x + w * 0.76 + i * w * 0.07, y + h * 0.38,
                      x + w * 0.82 + i * w * 0.07, y + h * 0.52], fill=col,
                     outline=(120, 120, 120))
    # checkered strip
    for i in range(12):
        col = (20, 20, 20) if i % 2 else (255, 255, 255)
        dr.rectangle([x + i * w // 12, y + h * 0.90,
                      x + (i + 1) * w // 12, y + h], fill=col)


def scene_tanker(dr, x, y, w, h):
    _sky(dr, x, y, w, h, (210, 110, 50), (240, 180, 100))
    dr.rectangle([x, y + h * 0.62, x + w, y + h], fill=(28, 52, 78))
    # tanker hull
    dr.polygon([(x + w * 0.08, y + h * 0.55), (x + w * 0.85, y + h * 0.55),
                (x + w * 0.78, y + h * 0.72), (x + w * 0.14, y + h * 0.72)],
               fill=(30, 30, 34))
    dr.rectangle([x + w * 0.14, y + h * 0.42, x + w * 0.80, y + h * 0.55],
                 fill=(150, 40, 30))
    for i, col in enumerate([(220, 120, 40), (60, 120, 180),
                             (200, 200, 200), (220, 120, 40)]):
        dr.rectangle([x + w * (0.16 + i * 0.16), y + h * 0.44,
                      x + w * (0.30 + i * 0.16), y + h * 0.53], fill=col)
    # mine (spiky circle) left
    mx, my = x + w * 0.14, y + h * 0.80
    for k in range(8):
        import math
        a = math.radians(k * 45)
        dr.line([(mx, my), (mx + math.cos(a) * 10, my + math.sin(a) * 10)],
                fill=(15, 15, 15), width=2)
    dr.ellipse([mx - 7, my - 7, mx + 7, my + 7], fill=(15, 15, 15))
    _burst(dr, x + w * 0.62, y + h * 0.42, 16)
    _smoke(dr, x + w * 0.66, y + h * 0.36, 10, 10, col=(90, 88, 86))


def scene_ship(dr, x, y, w, h):
    _sky(dr, x, y, w, h, (120, 160, 200), (200, 215, 230))
    dr.rectangle([x, y + h * 0.60, x + w, y + h], fill=(40, 80, 120))
    for i in range(6):
        wx = x + ((i * 61 + 5) % int(w - 30)) + 10
        wy = y + h * 0.66 + (i % 3) * h * 0.09
        dr.arc([wx, wy, wx + 34, wy + 10], 0, 180, fill=(200, 220, 240),
               width=2)
    # bulk carrier
    dr.polygon([(x + w * 0.10, y + h * 0.48), (x + w * 0.88, y + h * 0.48),
                (x + w * 0.82, y + h * 0.62), (x + w * 0.16, y + h * 0.62)],
               fill=(120, 40, 30))
    dr.rectangle([x + w * 0.66, y + h * 0.34, x + w * 0.80, y + h * 0.48],
                 fill=(230, 230, 230))
    dr.rectangle([x + w * 0.20, y + h * 0.40, x + w * 0.60, y + h * 0.48],
                 fill=(180, 160, 90))
    # aircraft above
    ax, ay = x + w * 0.30, y + h * 0.16
    dr.polygon([(ax - 22, ay), (ax + 22, ay), (ax + 26, ay + 4),
                (ax - 18, ay + 4)], fill=(40, 40, 44))
    dr.polygon([(ax - 4, ay - 8), (ax + 2, ay - 8), (ax + 2, ay + 4),
                (ax - 4, ay + 4)], fill=(40, 40, 44))
    dr.line([(ax - 26, ay + 2), (ax - 44, ay + 2)], fill=(220, 220, 220),
            width=2)


def scene_parliament(dr, x, y, w, h):
    _sky(dr, x, y, w, h, (140, 170, 210), (220, 225, 235))
    # Reichstag-like block + glass dome
    dr.rectangle([x + w * 0.12, y + h * 0.45, x + w * 0.88, y + h * 0.92],
                 fill=(200, 190, 170))
    for i in range(7):
        cx = x + w * (0.18 + i * 0.11)
        dr.rectangle([cx, y + h * 0.55, cx + w * 0.05, y + h * 0.92],
                     fill=(150, 140, 120))
    dr.rectangle([x + w * 0.12, y + h * 0.42, x + w * 0.88, y + h * 0.48],
                 fill=(170, 160, 140))
    dr.pieslice([x + w * 0.38, y + h * 0.08, x + w * 0.62, y + h * 0.48],
                180, 360, fill=(120, 180, 210))
    dr.line([(x + w * 0.38, y + h * 0.28), (x + w * 0.62, y + h * 0.28)],
            fill=(90, 140, 170), width=1)
    # flag
    dr.line([(x + w * 0.06, y + h * 0.30), (x + w * 0.06, y + h * 0.92)],
            fill=(40, 40, 40), width=2)
    dr.rectangle([x + w * 0.06, y + h * 0.30, x + w * 0.16, y + h * 0.38],
                 fill=(0, 0, 0))
    dr.rectangle([x + w * 0.06, y + h * 0.38, x + w * 0.16, y + h * 0.44],
                 fill=(200, 0, 0))
    dr.rectangle([x + w * 0.06, y + h * 0.44, x + w * 0.16, y + h * 0.50],
                 fill=(255, 210, 0))


def scene_scales(dr, x, y, w, h):
    _sky(dr, x, y, w, h, (60, 60, 74), (110, 105, 120))
    cx = x + w * 0.50
    # pillar
    dr.rectangle([cx - 3, y + h * 0.18, cx + 3, y + h * 0.88],
                 fill=(220, 190, 90))
    dr.ellipse([cx - 5, y + h * 0.12, cx + 5, y + h * 0.20],
               fill=(220, 190, 90))
    dr.rectangle([cx - 14, y + h * 0.86, cx + 14, y + h * 0.92],
                 fill=(220, 190, 90))
    # beam
    dr.line([(x + w * 0.14, y + h * 0.26), (x + w * 0.86, y + h * 0.26)],
            fill=(220, 190, 90), width=3)
    for side in (0.14, 0.86):
        px = x + w * side
        dr.line([(px, y + h * 0.26), (px - 12, y + h * 0.52)],
                fill=(200, 200, 200), width=1)
        dr.line([(px, y + h * 0.26), (px + 12, y + h * 0.52)],
                fill=(200, 200, 200), width=1)
        dr.pieslice([px - 16, y + h * 0.48, px + 16, y + h * 0.66], 0, 180,
                    fill=(240, 210, 110))
    dr.rectangle([x, y + h * 0.92, x + w, y + h], fill=(40, 40, 48))


def scene_skater(dr, x, y, w, h):
    _sky(dr, x, y, w, h, (30, 40, 70), (70, 90, 130))
    _stars(dr, x, y, w, h, n=18)
    # rink
    dr.rectangle([x, y + h * 0.62, x + w, y + h], fill=(190, 215, 235))
    dr.ellipse([x + w * 0.10, y + h * 0.66, x + w * 0.90, y + h * 0.96],
               outline=(255, 255, 255), width=2)
    # skater: leaning figure, one leg back, arms out
    cx, cy = x + w * 0.48, y + h * 0.50
    dr.line([(cx - 16, cy - 18), (cx + 16, cy - 10)], fill=(240, 240, 240),
            width=3)
    dr.line([(cx, cy - 14), (cx - 4, cy + 8)], fill=(30, 30, 40), width=5)
    dr.line([(cx - 4, cy + 8), (cx - 18, cy + 22)], fill=(30, 30, 40),
            width=4)
    dr.line([(cx - 4, cy + 8), (cx + 14, cy + 4)], fill=(30, 30, 40),
            width=4)
    dr.ellipse([cx - 2, cy - 24, cx + 8, cy - 14], fill=(240, 200, 160))
    # skate trail
    dr.arc([cx - 30, cy + 14, cx + 30, cy + 34], 200, 340,
           fill=(255, 255, 255), width=2)
    # sparkles
    for sx, sy in [(0.18, 0.25), (0.80, 0.30), (0.68, 0.62)]:
        _burst(dr, x + w * sx, y + h * sy, 6, col=(255, 220, 120))


def scene_court(dr, x, y, w, h):
    _sky(dr, x, y, w, h, (150, 160, 180), (215, 215, 220))
    # courthouse: pediment + columns + steps
    dr.polygon([(x + w * 0.10, y + h * 0.40), (x + w * 0.50, y + h * 0.18),
                (x + w * 0.90, y + h * 0.40)], fill=(190, 185, 175))
    dr.rectangle([x + w * 0.10, y + h * 0.40, x + w * 0.90, y + h * 0.82],
                 fill=(210, 205, 195))
    for i in range(5):
        cx = x + w * (0.18 + i * 0.16)
        dr.rectangle([cx, y + h * 0.42, cx + w * 0.06, y + h * 0.82],
                     fill=(245, 242, 235))
    dr.rectangle([x + w * 0.44, y + h * 0.60, x + w * 0.56, y + h * 0.82],
                 fill=(60, 55, 50))
    for i in range(3):
        dr.rectangle([x + w * 0.06, y + h * (0.82 + i * 0.05),
                      x + w * 0.94, y + h * (0.86 + i * 0.05)],
                     fill=(170, 165, 155))


def scene_airport(dr, x, y, w, h):
    _sky(dr, x, y, w, h, (90, 120, 160), (190, 205, 225))
    # departures board (left, dark, lines only -- no fake text)
    dr.rectangle([x + w * 0.06, y + h * 0.14, x + w * 0.44, y + h * 0.62],
                 fill=(20, 24, 30))
    for i in range(4):
        ry = y + h * (0.22 + i * 0.11)
        dr.rectangle([x + w * 0.09, ry, x + w * (0.20 + (i % 2) * 0.12),
                      ry + 4], fill=(255, 190, 60))
        dr.rectangle([x + w * 0.26, ry, x + w * 0.41, ry + 4],
                     fill=(120, 200, 120) if i % 2 else (230, 80, 70))
    # airplane silhouette (right)
    ax, ay = x + w * 0.68, y + h * 0.30
    dr.polygon([(ax - 30, ay), (ax + 30, ay), (ax + 36, ay + 5),
                (ax - 24, ay + 5)], fill=(240, 240, 240))
    dr.polygon([(ax - 6, ay - 12), (ax + 2, ay - 12), (ax + 2, ay + 5),
                (ax - 6, ay + 5)], fill=(240, 240, 240))
    dr.polygon([(ax - 24, ay + 5), (ax - 34, ay + 12), (ax - 26, ay + 12)],
               fill=(200, 200, 200))
    # runway
    dr.rectangle([x, y + h * 0.72, x + w, y + h], fill=(60, 60, 66))
    for i in range(6):
        dr.rectangle([x + w * (0.05 + i * 0.16), y + h * 0.84,
                      x + w * (0.13 + i * 0.16), y + h * 0.88],
                     fill=(255, 255, 255))


def scene_flags(dr, x, y, w, h):
    _sky(dr, x, y, w, h, (70, 90, 140), (160, 175, 200))
    # building silhouette
    dr.rectangle([x + w * 0.10, y + h * 0.45, x + w * 0.90, y + h * 0.92],
                 fill=(70, 75, 90))
    for i in range(8):
        dr.rectangle([x + w * (0.14 + i * 0.095), y + h * 0.52,
                      x + w * (0.19 + i * 0.095), y + h * 0.90],
                     fill=(255, 210, 90))
    # row of flags
    cols = [(0, 51, 153), (200, 30, 40), (255, 210, 0), (0, 120, 60),
            (240, 240, 240)]
    for i, col in enumerate(cols):
        fx = x + w * (0.12 + i * 0.18)
        dr.line([(fx, y + h * 0.12), (fx, y + h * 0.45)], fill=(40, 40, 40),
                width=2)
        dr.polygon([(fx, y + h * 0.12), (fx + w * 0.13, y + h * 0.17),
                    (fx, y + h * 0.24)], fill=col)


def scene_ballot(dr, x, y, w, h):
    _sky(dr, x, y, w, h, (40, 90, 70), (120, 170, 130))
    # ballot box
    dr.rectangle([x + w * 0.30, y + h * 0.42, x + w * 0.70, y + h * 0.88],
                 fill=(30, 70, 130))
    dr.rectangle([x + w * 0.30, y + h * 0.42, x + w * 0.70, y + h * 0.52],
                 fill=(20, 55, 105))
    dr.rectangle([x + w * 0.44, y + h * 0.46, x + w * 0.56, y + h * 0.49],
                 fill=(10, 10, 10))
    # paper going in
    dr.polygon([(x + w * 0.44, y + h * 0.20), (x + w * 0.58, y + h * 0.20),
                (x + w * 0.56, y + h * 0.46), (x + w * 0.46, y + h * 0.46)],
               fill=(255, 255, 255))
    dr.line([(x + w * 0.47, y + h * 0.28), (x + w * 0.55, y + h * 0.28)],
            fill=(180, 180, 180), width=1)
    dr.line([(x + w * 0.47, y + h * 0.34), (x + w * 0.55, y + h * 0.34)],
            fill=(180, 180, 180), width=1)
    # tick on the box
    dr.line([(x + w * 0.36, y + h * 0.66), (x + w * 0.44, y + h * 0.76),
             (x + w * 0.62, y + h * 0.56)], fill=(255, 255, 255), width=3)
    # small flags beside
    for i, col in enumerate([(200, 30, 40), (0, 51, 153)]):
        fx = x + w * (0.10 + i * 0.10)
        dr.line([(fx, y + h * 0.55), (fx, y + h * 0.88)], fill=(40, 40, 40),
                width=2)
        dr.rectangle([fx, y + h * 0.55, fx + w * 0.07, y + h * 0.65],
                     fill=col)


def scene_globe(dr, x, y, w, h):
    _sky(dr, x, y, w, h, (20, 40, 80), (50, 90, 140))
    _stars(dr, x, y, w, h, n=16)
    cx, cy, r = x + w * 0.42, y + h * 0.52, int(h * 0.36)
    dr.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(60, 130, 200))
    dr.ellipse([cx - r * 0.55, cy - r * 0.7, cx - r * 0.1, cy - r * 0.2],
               fill=(70, 160, 90))
    dr.ellipse([cx + r * 0.1, cy + r * 0.1, cx + r * 0.6, cy + r * 0.6],
               fill=(70, 160, 90))
    dr.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(200, 220, 240),
               width=2)
    # trade arrows + containers
    dr.line([(cx + r * 0.7, cy - r * 0.5), (x + w * 0.92, cy - r * 0.5)],
            fill=(255, 200, 60), width=2)
    dr.polygon([(x + w * 0.92, cy - r * 0.5), (x + w * 0.86, cy - r * 0.5 - 5),
                (x + w * 0.86, cy - r * 0.5 + 5)], fill=(255, 200, 60))
    for i, col in enumerate([(220, 120, 40), (60, 120, 180)]):
        dr.rectangle([x + w * (0.78 + i * 0.09), cy + r * 0.45,
                      x + w * (0.86 + i * 0.09), cy + r * 0.75], fill=col)


SCENES = {
    "gaza": scene_gaza, "storm": scene_storm, "marquez": scene_marquez,
    "tanker": scene_tanker, "ship": scene_ship,
    "parliament": scene_parliament, "scales": scene_scales,
    "skater": scene_skater, "court": scene_court,
    "airport": scene_airport, "flags": scene_flags,
    "ballot": scene_ballot, "globe": scene_globe,
}

REGION_COLORS = {
    "EUROPE": (0, 90, 160), "MIDDLE EAST": (179, 32, 42),
    "AFRICA": (200, 120, 20), "EAST ASIA": (190, 30, 90),
    "S & SE ASIA": (0, 130, 110), "SOUTH ASIA": (120, 70, 160),
    "N. AMERICA": (30, 110, 60), "LATIN AMERICA": (0, 140, 190),
    "OCEANIA": (230, 140, 0), "WORLD & SPACE": (90, 90, 110),
}

BADGE_COLORS = {
    "CONFIRMED": (30, 110, 60), "OFFICIAL": (0, 90, 160),
    "REPORTED": (176, 110, 0), "CLAIM": (179, 32, 42),
}

# Hand-written continent outlines (lon, lat), equirectangular.
CONTINENTS = [
    # North America
    [(-168, 66), (-156, 58), (-140, 60), (-135, 58), (-125, 49),
     (-124, 42), (-120, 34), (-114, 29), (-110, 24), (-105, 20),
     (-97, 16), (-92, 14), (-86, 12), (-83, 9), (-79, 9), (-80, 20),
     (-81, 25), (-80, 32), (-76, 35), (-74, 40), (-70, 42), (-68, 44),
     (-65, 44), (-60, 47), (-55, 47), (-59, 50), (-65, 58), (-68, 58),
     (-78, 62), (-85, 66), (-92, 66), (-95, 69), (-110, 68),
     (-125, 70), (-140, 70), (-155, 71), (-165, 68)],
    # South America
    [(-78, 7), (-77, 4), (-80, -3), (-81, -6), (-77, -12), (-72, -18),
     (-70, -23), (-70, -30), (-72, -37), (-73, -44), (-74, -50),
     (-70, -54), (-66, -55), (-65, -45), (-62, -41), (-58, -35),
     (-52, -33), (-48, -28), (-41, -23), (-35, -8), (-35, -6),
     (-44, -3), (-50, 0), (-52, 4), (-58, 6), (-62, 9), (-68, 11),
     (-72, 12), (-76, 10)],
    # Europe
    [(-10, 36), (-9, 38), (-9, 43), (-2, 44), (-1, 46), (-4, 48),
     (-2, 50), (2, 51), (4, 53), (8, 55), (8, 57), (10, 59), (5, 60),
     (5, 62), (12, 64), (18, 66), (21, 65), (24, 60), (24, 58),
     (28, 58), (30, 60), (28, 62), (30, 66), (30, 70), (24, 71),
     (18, 69), (14, 67), (12, 65), (10, 62), (6, 58), (0, 58),
     (-3, 58), (-5, 56), (-6, 54), (-10, 54), (-10, 50), (-9, 47),
     (-9, 43), (-10, 38)],
    # Africa
    [(-17, 15), (-16, 21), (-15, 27), (-10, 31), (-6, 34), (-1, 35),
     (10, 37), (11, 34), (20, 32), (25, 32), (32, 31), (34, 28),
     (35, 24), (37, 20), (39, 16), (43, 12), (48, 11), (51, 11),
     (51, 10), (46, 5), (41, 0), (40, -5), (39, -10), (36, -18),
     (33, -26), (28, -33), (20, -35), (17, -32), (14, -27), (12, -18),
     (13, -12), (9, -1), (9, 4), (-7, 5), (-13, 8), (-17, 12)],
    # Asia
    [(30, 36), (36, 36), (36, 41), (42, 41), (44, 39), (49, 38),
     (52, 37), (54, 27), (57, 26), (61, 25), (66, 25), (70, 24),
     (72, 21), (73, 16), (76, 10), (80, 7), (80, 13), (85, 19),
     (88, 22), (91, 22), (93, 17), (95, 16), (98, 14), (100, 8),
     (101, 3), (104, 2), (104, 9), (106, 11), (109, 13), (109, 18),
     (106, 20), (108, 21), (110, 20), (113, 22), (116, 23), (118, 25),
     (120, 28), (121, 31), (120, 34), (122, 37), (124, 40), (127, 40),
     (130, 42), (132, 43), (135, 44), (138, 46), (141, 50), (142, 54),
     (142, 59), (150, 60), (156, 59), (158, 56), (162, 56), (162, 60),
     (170, 60), (169, 66), (162, 68), (156, 69), (150, 70), (144, 72),
     (138, 72), (132, 72), (126, 73), (120, 73), (114, 74), (108, 74),
     (102, 76), (96, 76), (90, 75), (84, 74), (78, 73), (72, 72),
     (66, 69), (60, 69), (54, 68), (48, 68), (44, 68), (40, 67),
     (36, 66), (33, 65), (30, 64), (29, 60), (28, 55), (27, 50),
     (28, 45), (30, 44), (28, 42), (27, 40), (30, 38)],
    # Australia
    [(113, -22), (114, -28), (115, -32), (115, -35), (118, -35),
     (124, -33), (129, -32), (132, -32), (135, -35), (137, -35),
     (140, -38), (144, -38), (147, -39), (150, -37), (153, -32),
     (153, -27), (150, -23), (146, -19), (143, -15), (142, -11),
     (137, -12), (132, -12), (129, -14), (126, -14), (122, -17),
     (118, -20), (114, -22)],
    # Greenland
    [(-44, 60), (-42, 63), (-40, 65), (-32, 68), (-25, 70), (-20, 74),
     (-22, 76), (-30, 78), (-40, 80), (-50, 80), (-58, 76), (-58, 72),
     (-54, 70), (-53, 66), (-50, 64), (-47, 60)],
]

ISLANDS = [  # (lon, lat, rx, ry) in degrees
    (-1.5, 52.5, 2.5, 2.0), (139.0, 37.0, 2.0, 3.5),
    (141.0, 42.0, 2.5, 2.5), (174.0, -41.5, 1.5, 2.5),
    (167.0, -45.0, 1.0, 2.0), (47.0, -19.0, 1.5, 3.0),
    (103.0, -2.0, 3.0, 2.0), (113.0, -7.0, 4.0, 1.5),
    (120.0, -3.0, 2.0, 2.0), (95.0, 5.0, 2.0, 2.0),
    (55.0, -20.0, 0.8, 0.8), (18.0, -34.0, 1.0, 1.0),
]


def draw_map(dr, box, stories13):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    dr.rectangle(box, fill=(176, 205, 225))
    # graticule
    for lon in range(-150, 181, 30):
        gx = x0 + (lon + 170) / 360.0 * w
        dr.line([(gx, y0), (gx, y1)], fill=(200, 220, 232), width=1)
    for lat in range(-40, 81, 20):
        gy = y0 + (78 - lat) / 136.0 * h
        dr.line([(x0, gy), (x1, gy)], fill=(200, 220, 232), width=1)

    def px(lon, lat):
        return (x0 + (lon + 170) / 360.0 * w,
                y0 + (78 - lat) / 136.0 * h)

    for poly in CONTINENTS:
        pts = [px(lon, lat) for lon, lat in poly]
        dr.polygon(pts, fill=(238, 228, 205), outline=(150, 140, 120))
    for lon, lat, rx, ry in ISLANDS:
        cx, cy = px(lon, lat)
        sx = rx / 360.0 * w
        sy = ry / 136.0 * h
        dr.ellipse([cx - sx, cy - sy, cx + sx, cy + sy],
                   fill=(238, 228, 205), outline=(150, 140, 120))
    # pins + spiral labels
    placed = []
    for st in stories13:
        cx, cy = px(st["lon"], st["lat"])
        col = REGION_COLORS.get(st["region"], (90, 90, 110))
        dr.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=RED,
                   outline=(255, 255, 255))
        # spiral search for a label spot >=17px from others
        import math
        bx, by = cx + 12, cy - 14
        for radius in range(11, 46, 3):
            ok = False
            for ang in range(12):
                a = math.radians(ang * 30)
                tx = cx + math.cos(a) * radius
                ty = cy - 8 + math.sin(a) * radius
                if not (x0 + 8 <= tx <= x1 - 14 and y0 + 4 <= ty <= y1 - 14):
                    continue
                if all((tx - px2) ** 2 + (ty - py2) ** 2 >= 17 ** 2
                       for px2, py2 in placed):
                    bx, by = tx, ty
                    ok = True
                    break
            if ok:
                break
        placed.append((bx, by))
        dr.line([(cx, cy), (bx, by + 5)], fill=(60, 60, 60), width=1)
        dr.ellipse([bx - 7, by - 7, bx + 7, by + 7], fill=col,
                   outline=(255, 255, 255))
        f = F_sans_b(9)
        t = str(st["n"])
        tw = dr.textlength(t, font=f)
        dr.text((bx - tw / 2, by - 5), t, font=f, fill=(255, 255, 255))


def badge(dr, x, y, text, size=9):
    f = F_sans_b(size)
    tw = dr.textlength(text, font=f)
    pad = 5
    col = BADGE_COLORS.get(text, (90, 90, 90))
    rrect(dr, [x, y, x + tw + pad * 2, y + size + 7], 3, fill=col)
    dr.text((x + pad, y + 3), text, font=f, fill=(255, 255, 255))


def _scene_art(img, scene_fn, x, y, w, h):
    """Render a scene into an offscreen panel and paste it, so no
    scene element (e.g. smoke, burst) can spill past the panel edge
    into neighbouring text or the row above."""
    w, h = int(round(w)), int(round(h))
    art = Image.new("RGB", (w, h))
    adr = ImageDraw.Draw(art)
    scene_fn(adr, 0, 0, w, h)
    img.paste(art, (int(round(x)), int(round(y))))


def draw_lead(img, dr, box, st, idx):
    x0, y0, x1, y1 = box
    w = x1 - x0
    art_h = 96
    # art
    _scene_art(img, SCENES[st["scene"]], x0, y0, w, art_h)
    # banner strip on art
    dr.rectangle([x0, y0, x0 + w, y0 + 17], fill=DARK)
    bf = F_sans_b(11)
    dr.text((x0 + 6, y0 + 3), st["banner"], font=bf, fill=(255, 255, 255))
    sub = st.get("banner_sub", "")
    sf = F_sans(9)
    tw = dr.textlength(sub, font=sf)
    dr.text((x1 - tw - 6, y0 + 4), sub, font=sf, fill=(220, 220, 220))
    # badge top-right of art, below the banner
    badge(dr, x1 - 62, y0 + 20, st["badge"], size=8)
    # caption strip
    dr.rectangle([x0, y0 + art_h - 14, x0 + w, y0 + art_h],
                 fill=(0, 0, 0))
    cf = F_sans(8)
    dr.text((x0 + 5, y0 + art_h - 12), st["caption"], font=cf,
            fill=(200, 200, 200))
    # place + number line
    ty = y0 + art_h + 4
    pf = F_sans_b(10)
    dr.text((x0, ty), "%d \u00b7 %s" % (st["n"], st["place"]), font=pf,
            fill=RED)
    # headline (serif bold 24, max 2 lines)
    hy = ty + 14
    hf = F_serif(24)
    lines = fit_lines(dr, st["headline"], hf, w, 2)
    for i, ln in enumerate(lines):
        dr.text((x0, hy + i * 26), ln, font=hf, fill=INK)
    # detail (sans 13, max 2 lines)
    dy = hy + 52
    df = F_sans(13)
    for i, ln in enumerate(fit_lines(dr, st["detail"], df, w, 2)):
        dr.text((x0, dy + i * 15), ln, font=df, fill=(60, 60, 60))
    # WHY IT MATTERS (sans italic 11, max 2 lines)
    wy = dy + 30
    wf = F_sans_i(11)
    dr.text((x0, wy), "WHY IT MATTERS:", font=F_sans_b(10), fill=RED)
    for i, ln in enumerate(fit_lines(dr, st["why"], wf, w - 0, 2)):
        dr.text((x0, wy + 12 + i * 13), ln, font=wf, fill=(80, 80, 80))


def draw_card(img, dr, box, st):
    x0, y0, x1, y1 = box
    aw = 84
    # art panel
    _scene_art(img, SCENES[st["scene"]], x0, y0, aw, y1 - y0)
    dr.rectangle([x0, y0, x0 + aw, y0 + 12], fill=DARK)
    bf = F_sans_b(8)
    dr.text((x0 + 3, y0 + 2), trunc(dr, st["banner"], bf, aw - 6), font=bf,
            fill=(255, 255, 255))
    dr.rectangle([x0, y1 - 11, x0 + aw, y1], fill=(0, 0, 0))
    sf = F_sans(7)
    dr.text((x0 + 3, y1 - 10), trunc(dr, st["source"], sf, aw - 6), font=sf,
            fill=(200, 200, 200))
    # text
    tx = x0 + aw + 8
    tw = x1 - tx
    hf = F_sans_b(16)
    lines = fit_lines(dr, st["headline"], hf, tw, 2)
    for i, ln in enumerate(lines):
        dr.text((tx, y0 + 1 + i * 17), ln, font=hf, fill=INK)
    by = y0 + 1 + len(lines) * 17 + 1
    bf2 = F_sans(12)
    for i, ln in enumerate(fit_lines(dr, st["detail"], bf2, tw, 2)):
        dr.text((tx, by + i * 13), ln, font=bf2, fill=(60, 60, 60))


def build(out_path):
    img = Image.new("RGB", (W, H), PAPER)
    dr = ImageDraw.Draw(img)
    stories = S.STORIES
    leads = stories[:3]
    cards = stories[3:13]
    also_all = stories[13:]

    # ---- layout geometry
    MX = 8
    CW = W - 2 * MX
    # ALSO capacity: rows available in the map/ALSO block
    ALSO_TOP, ALSO_BOT, ALSO_PITCH = 719, 880, 14.5
    also_rows = int((ALSO_BOT - ALSO_TOP) // ALSO_PITCH)
    also_per_col = max(0, also_rows)
    also_shown_n = min(len(also_all), also_per_col * 2)
    shown = leads + cards + also_all[:also_shown_n]
    n_shown = len(shown)
    n_regions = len({s["region"] for s in shown})
    n_fields = len({s["field"] for s in shown})
    stats = [s["stat"] for s in shown if s.get("stat")][:6]

    # ---- masthead (0-86)
    tf = F_serif(22)
    title = "THE WORLD IN ONE DAY"
    tw = dr.textlength(title, font=tf)
    dr.text(((W - tw) / 2, 4), title, font=tf, fill=INK)
    dr.line([(MX, 30), (W - MX, 30)], fill=LIGHT_LINE, width=1)
    df = F_serif(32)
    dtw = dr.textlength(S.DAY_NAME, font=df)
    dr.text(((W - dtw) / 2, 32), S.DAY_NAME, font=df, fill=RED)
    dekf = F_sans(12)
    dkw = dr.textlength(S.DEK, font=dekf)
    dr.text(((W - dkw) / 2, 66), S.DEK, font=dekf, fill=(60, 60, 60))
    metaf = F_sans_b(10)
    meta = ("%d STORIES \u00b7 %d REGIONS \u00b7 %d FIELDS \u00b7 EVERY ONE "
            "FIRST REPORTED FRI 27 NOV 2026" % (n_shown, n_regions,
                                                 n_fields))
    mw = dr.textlength(meta, font=metaf)
    dr.text(((W - mw) / 2, 80), meta, font=metaf, fill=INK)

    # ---- six-figure strip (86-116)
    sy0, sy1 = 86, 116
    bw = CW / 6
    for i, (val, lab) in enumerate(stats):
        bx = MX + i * bw
        if i:
            dr.line([(bx, sy0 + 3), (bx, sy1 - 3)], fill=LIGHT_LINE, width=1)
        vf = F_sans_b(17)
        vw = dr.textlength(val, font=vf)
        dr.text((bx + (bw - vw) / 2, sy0 + 1), val, font=vf, fill=RED)
        lf = F_sans(8)
        lab2 = trunc(dr, lab, lf, bw - 10)
        lw = dr.textlength(lab2, font=lf)
        dr.text((bx + (bw - lw) / 2, sy0 + 19), lab2, font=lf,
                fill=(90, 90, 90))
    dr.line([(MX, sy1 + 2), (W - MX, sy1 + 2)], fill=LIGHT_LINE, width=1)

    # ---- region chips (121-137)
    counts = Counter(s["region"] for s in shown)
    order = ["EUROPE", "MIDDLE EAST", "AFRICA", "EAST ASIA",
             "S & SE ASIA", "SOUTH ASIA", "N. AMERICA", "LATIN AMERICA",
             "OCEANIA", "WORLD & SPACE"]
    short = {"MIDDLE EAST": "M. EAST", "EAST ASIA": "E. ASIA",
             "SOUTH ASIA": "S. ASIA", "N. AMERICA": "N. AMER.",
             "LATIN AMERICA": "LATAM"}
    chips = [(r, counts[r]) for r in order if counts.get(r)]
    cf = F_sans_b(10)
    total_w = 0
    widths = []
    for r, c in chips:
        t = "%s %d" % (short.get(r, r), c)
        wch = dr.textlength(t, font=cf) + 22
        widths.append(wch)
        total_w += wch + 6
    cx = (W - total_w) / 2
    for (r, c), wch in zip(chips, widths):
        col = REGION_COLORS[r]
        rrect(dr, [cx, 121, cx + wch, 137], 8, fill=col)
        dr.ellipse([cx + 5, 125, cx + 13, 133], fill=(255, 255, 255))
        dr.text((cx + 16, 124), "%s %d" % (short.get(r, r), c), font=cf,
                fill=(255, 255, 255))
        cx += wch + 6

    # ---- timeline (140-162)
    dr.text((MX, 140), "THE DAY IN UTC", font=F_sans_b(10), fill=RED)
    tl_x0, tl_x1 = MX + 110, W - MX
    tl_y = 151
    dr.line([(tl_x0, tl_y), (tl_x1, tl_y)], fill=(150, 145, 130), width=2)
    tf9 = F_sans(8)
    n_tl = len(S.TIMELINE)
    for i, (t, lab) in enumerate(S.TIMELINE):
        fx = tl_x0 + (tl_x1 - tl_x0) * i / max(1, n_tl - 1)
        dr.ellipse([fx - 3, tl_y - 3, fx + 3, tl_y + 3], fill=RED)
        lab2 = trunc(dr, lab, tf9, 96)
        lw = dr.textlength(lab2, font=tf9)
        lx = min(max(fx - lw / 2, tl_x0), tl_x1 - lw)
        dr.text((lx, 140), lab2, font=tf9, fill=(70, 70, 70))
        tw2 = dr.textlength(t, font=tf9)
        dr.text((fx - tw2 / 2, 154), t, font=tf9,
                fill=(110, 110, 110))

    # ---- leads (164-404)
    ly0, ly1 = 164, 404
    gap = 10
    lw3 = (CW - 2 * gap) / 3
    for i, st in enumerate(leads):
        x0 = MX + i * (lw3 + gap)
        draw_lead(img, dr, (x0, ly0, x0 + lw3, ly1), st, i)

    # ---- brief cards 4-13 (404-699): 2 cols x 5 rows
    by0 = 404
    row_h = 59
    col_w = (CW - gap) / 2
    for i, st in enumerate(cards):
        col = i % 2
        row = i // 2
        x0 = MX + col * (col_w + gap)
        y0 = by0 + row * row_h
        draw_card(img, dr, (x0, y0, x0 + col_w, y0 + row_h), st)
        if row < 4:
            dr.line([(x0, y0 + row_h - 1), (x0 + col_w, y0 + row_h - 1)],
                    fill=LIGHT_LINE, width=1)

    # ---- map + ALSO (699-880)
    dr.text((MX, 703), "WHERE IT HAPPENED \u00b7 STORIES 1\u201313 \u00b7 "
            "POSITIONS APPROXIMATE", font=F_sans_b(10), fill=RED)
    also_title = ("ALSO ON FRIDAY \u2014 %d MORE STORIES" %
                  len(also_all[:also_shown_n]))
    dr.text((344, 703), also_title, font=F_sans_b(10), fill=RED)
    draw_map(dr, (MX, 719, 336, 876), stories[:13])
    # ALSO two columns
    ax0, ax1 = 344, W - MX
    colw = (ax1 - ax0 - 12) / 2
    af = F_sans(12)
    abf = F_sans_b(12)
    rows = also_per_col
    for j, st in enumerate(also_all[:also_shown_n]):
        col = j // rows if rows else 0
        row = j % rows if rows else 0
        x0 = ax0 + col * (colw + 12)
        y0 = ALSO_TOP + row * ALSO_PITCH
        num = "%d." % st["n"]
        nw = dr.textlength(num, font=abf)
        dr.text((x0, y0), num, font=abf, fill=RED)
        place = st["place"].title()
        pw = dr.textlength(place + " ", font=abf)
        dr.text((x0 + nw + 3, y0), place, font=abf, fill=INK)
        rest_w = colw - nw - 3 - pw
        txt = trunc(dr, st["detail"] + " (" + st["source"] + ")", af,
                    rest_w)
        dr.text((x0 + nw + 3 + pw, y0), txt, font=af, fill=(60, 60, 60))

    # ---- DATE CHECK (880-968)
    dr.line([(MX, 882), (W - MX, 882)], fill=LIGHT_LINE, width=1)
    dr.text((MX, 886), "DATE CHECK \u2014 LEFT OUT AS OTHER DAYS' NEWS",
            font=F_sans_b(10), fill=RED)
    dc_items = ["%s (%s)" % (t, d) for t, d in S.DATE_CHECK]
    dc_text = " \u00b7 ".join(dc_items)
    dcf = F_sans(10)
    dlines = fit_lines(dr, dc_text, dcf, CW, 5)
    for i, ln in enumerate(dlines):
        dr.text((MX, 900 + i * 12), ln, font=dcf, fill=(70, 70, 70))
    ny = "Not yet: " + " \u00b7 ".join(S.NOT_YET)
    nyf = F_sans_i(10)
    dr.text((MX, 900 + len(dlines) * 12 + 1), trunc(dr, ny, nyf, CW),
            font=nyf, fill=(110, 110, 110))

    # ---- HOW SURE + footer (968-1024)
    dr.line([(MX, 972), (W - MX, 972)], fill=LIGHT_LINE, width=1)
    hs = ("HOW SURE:  OFFICIAL an authority's own word \u00b7 CONFIRMED "
          "two or more major outlets \u00b7 REPORTED one outlet's "
          "reporting \u00b7 CLAIM one side's account, unverified")
    hsf = F_sans(10)
    dr.text((MX, 978), trunc(dr, hs, hsf, CW), font=hsf, fill=(70, 70, 70))
    ff = F_sans_i(9)
    foot = ("Drawings original, made for this page. Sources named per "
            "story. Every story first reported Friday 27 November 2026.")
    dr.text((MX, 994), foot, font=ff, fill=(110, 110, 110))

    img.save(out_path, "PNG", optimize=True)
    return n_shown, also_shown_n


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    n, a = build(out)
    print("wrote %s  shown=%d stories (ALSO %d)" % (out, n, a))
