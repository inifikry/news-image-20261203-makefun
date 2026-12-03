#!/usr/bin/env python3
"""Draw the 3 December 2026 world-news front page (1024x1024 PNG).

Fresh artwork drawn with PIL for bounty news-image-20261203.
Stories were verified by web search on 3 Dec 2026 (WIB):
  1. Russia strikes Ukraine, 24 killed, German embassy in Kyiv damaged
  2. US Senate passes Epstein files bill, heads to Trump's desk
  3. Kim Jong Un's Beijing state visit ends (first in 44 years)
  4. UN investigators: Israel committed war crimes in Lebanon
  5. California storm floods, one feared dead near Los Angeles
  6. Gukesh draws Game 7, World Chess Championship vs Sindarov
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (26, 26, 26)
NAVY = (20, 33, 61)
RED = (185, 28, 28)
GOLD = (212, 160, 23)
BLUE = (37, 99, 235)
SKY = (44, 62, 96)
WHITE = (255, 255, 255)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = ImageFont.truetype(FONT_DIR + "DejaVuSerif-Bold.ttf", 58)
SERIF_BIG = ImageFont.truetype(FONT_DIR + "DejaVuSerif-Bold.ttf", 34)
SANS_B = ImageFont.truetype(FONT_DIR + "DejaVuSans-Bold.ttf", 30)
SANS_B_22 = ImageFont.truetype(FONT_DIR + "DejaVuSans-Bold.ttf", 22)
SANS_B_SM = ImageFont.truetype(FONT_DIR + "DejaVuSans-Bold.ttf", 24)
SANS_B_XS = ImageFont.truetype(FONT_DIR + "DejaVuSans-Bold.ttf", 20)
SANS = ImageFont.truetype(FONT_DIR + "DejaVuSans.ttf", 19)
SANS_SM = ImageFont.truetype(FONT_DIR + "DejaVuSans.ttf", 17)
KICK = ImageFont.truetype(FONT_DIR + "DejaVuSans-Bold.ttf", 17)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def wrap_text(text, font, max_w):
    """Wrap text to fit max_w pixels, return list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w_ in words:
        trial = (cur + " " + w_).strip()
        if d.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def panel(x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=WHITE, outline=INK, width=2)


def story_text(x0, y0, x1, kicker, headline, sub, hfont=SANS_B, max_lines=3,
               subfont=SANS):
    """Kicker + headline + sub inside a panel text zone."""
    tx = x0 + 14
    tw = x1 - x0 - 28
    d.text((tx, y0 + 8), kicker, font=KICK, fill=RED)
    lines = wrap_text(headline, hfont, tw)[:max_lines]
    y = y0 + 34
    for ln in lines:
        d.text((tx, y), ln, font=hfont, fill=INK)
        y += hfont.size + 4
    sub_lines = wrap_text(sub, subfont, tw)
    y += 2
    for ln in sub_lines:
        d.text((tx, y), ln, font=subfont, fill=(60, 60, 60))
        y += subfont.size + 5


# ---------- masthead ----------
d.rectangle([0, 0, W, 132], fill=NAVY)
title = "THE WORLD IN ONE DAY"
tw = d.textlength(title, font=SERIF_B)
d.text(((W - tw) / 2, 14), title, font=SERIF_B, fill=WHITE)
date = "THURSDAY, 3 DECEMBER 2026"
tw = d.textlength(date, font=SERIF_BIG)
d.text(((W - tw) / 2, 82), date, font=SERIF_BIG, fill=GOLD)

# ---------- lead: Ukraine skyline with explosion ----------
x0, y0, x1, y1 = 24, 148, 632, 452
panel(x0, y0, x1, y1)
ix0, iy0, ix1, iy1 = x0 + 2, y0 + 2, x1 - 2, y0 + 178
d.rectangle([ix0, iy0, ix1, iy1], fill=SKY)
# buildings
buildings = [(ix0 + 8, 60, 46, 120), (ix0 + 60, 30, 40, 150),
             (ix0 + 106, 70, 52, 110), (ix0 + 164, 40, 38, 140),
             (ix0 + 208, 78, 60, 102), (ix0 + 274, 48, 44, 132),
             (ix0 + 324, 66, 50, 114), (ix0 + 380, 36, 42, 144),
             (ix0 + 428, 72, 56, 108), (ix0 + 490, 44, 46, 136),
             (ix0 + 542, 68, 54, 112)]
for bx, bh, bw, _ in buildings:
    d.rectangle([bx, iy1 - bh, bx + bw, iy1], fill=(18, 24, 40))
# windows
for bx, bh, bw, _ in buildings:
    for wy in range(iy1 - bh + 8, iy1 - 8, 16):
        for wx in range(bx + 6, bx + bw - 6, 14):
            d.rectangle([wx, wy, wx + 5, wy + 7], fill=(255, 214, 110))
# explosion burst
cx, cy = ix0 + 470, iy0 + 62
for r, col in [(64, (255, 120, 20)), (48, (255, 170, 40)),
               (30, (255, 220, 90))]:
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
for ang in range(0, 360, 30):
    import math
    x2 = cx + 78 * math.cos(math.radians(ang))
    y2 = cy + 78 * math.sin(math.radians(ang))
    d.line([cx, cy, x2, y2], fill=(255, 170, 40), width=5)
# smoke
for sx, sy, sr in [(ix0 + 120, iy0 + 40, 22), (ix0 + 150, iy0 + 28, 16),
                   (ix0 + 95, iy0 + 26, 13)]:
    d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(120, 120, 125))
story_text(x0, y0 + 178, x1, "WAR IN EUROPE  -  LEAD STORY",
           "RUSSIA STRIKES UKRAINE",
           "24 killed in overnight attacks; German embassy in Kyiv damaged.")

# ---------- Epstein: Capitol dome ----------
x0, y0, x1, y1 = 648, 148, 1000, 452
panel(x0, y0, x1, y1)
ix0, iy0, ix1, iy1 = x0 + 2, y0 + 2, x1 - 2, y0 + 178
d.rectangle([ix0, iy0, ix1, iy1], fill=(214, 226, 240))
cx = (ix0 + ix1) // 2
d.rectangle([cx - 90, iy1 - 46, cx + 90, iy1], fill=WHITE, outline=INK, width=2)
for i in range(-4, 5):
    px = cx + i * 20
    d.rectangle([px - 5, iy1 - 40, px + 5, iy1 - 8], fill=(180, 190, 205))
d.rectangle([cx - 100, iy1 - 52, cx + 100, iy1 - 44], fill=WHITE,
            outline=INK, width=2)
d.pieslice([cx - 52, iy1 - 118, cx + 52, iy1 - 46], 180, 360,
           fill=WHITE, outline=INK, width=2)
d.rectangle([cx - 6, iy1 - 138, cx + 6, iy1 - 112], fill=WHITE, outline=INK)
d.ellipse([cx - 8, iy1 - 146, cx + 8, iy1 - 132], fill=GOLD)
d.rectangle([ix0, iy1 - 8, ix1, iy1], fill=(90, 120, 70))
story_text(x0, y0 + 178, x1, "UNITED STATES",
           "EPSTEIN FILES BILL PASSES SENATE",
           "Bill heads to Trump's desk.",
           hfont=SANS_B_SM, subfont=SANS_SM)

# ---------- row 2: Kim / UN Lebanon / California ----------
# Kim: train + flags
x0, y0, x1, y1 = 24, 468, 344, 748
panel(x0, y0, x1, y1)
ix0, iy0, ix1, iy1 = x0 + 2, y0 + 2, x1 - 2, y0 + 132
d.rectangle([ix0, iy0, ix1, iy1], fill=(232, 236, 242))
# flags
d.rectangle([ix0 + 30, iy0 + 18, ix0 + 86, iy0 + 48], fill=(222, 41, 16))
d.polygon([(ix0 + 52, iy0 + 24), (ix0 + 58, iy0 + 36), (ix0 + 46, iy0 + 36)],
          fill=(255, 222, 0))
d.rectangle([ix1 - 86, iy0 + 18, ix1 - 30, iy0 + 48], fill=(36, 64, 142))
d.rectangle([ix1 - 86, iy0 + 28, ix1 - 30, iy0 + 38], fill=(222, 41, 16))
# train
d.rectangle([ix0 + 16, iy0 + 66, ix1 - 16, iy0 + 102], fill=(150, 30, 30),
            outline=INK, width=2)
for i in range(4):
    wx = ix0 + 34 + i * 68
    d.rectangle([wx, iy0 + 74, wx + 44, iy0 + 92], fill=(180, 220, 240),
                outline=INK, width=2)
d.line([ix0 + 8, iy0 + 114, ix1 - 8, iy0 + 114], fill=INK, width=4)
for tx_ in range(ix0 + 20, ix1 - 10, 26):
    d.line([tx_, iy0 + 114, tx_ - 8, iy0 + 124], fill=INK, width=3)
story_text(x0, y0 + 132, x1, "ASIA",
           "KIM'S BEIJING VISIT ENDS",
           "First N. Korean state visit to China in 44 years.",
           hfont=SANS_B_22, subfont=SANS_SM)

# UN Lebanon: scales of justice on UN blue
x0, y0, x1, y1 = 352, 468, 672, 748
panel(x0, y0, x1, y1)
ix0, iy0, ix1, iy1 = x0 + 2, y0 + 2, x1 - 2, y0 + 132
d.rectangle([ix0, iy0, ix1, iy1], fill=(0, 120, 200))
cx = (ix0 + ix1) // 2
cy = iy0 + 74
d.line([cx, iy0 + 18, cx, iy1 - 14], fill=WHITE, width=5)
d.line([cx - 62, iy0 + 30, cx + 62, iy0 + 30], fill=WHITE, width=5)
d.line([cx - 62, iy0 + 30, cx - 62, iy0 + 56], fill=WHITE, width=3)
d.line([cx + 62, iy0 + 30, cx + 62, iy0 + 56], fill=WHITE, width=3)
d.pieslice([cx - 86, iy0 + 52, cx - 38, iy0 + 84], 0, 180, fill=WHITE)
d.pieslice([cx + 38, iy0 + 52, cx + 86, iy0 + 84], 0, 180, fill=WHITE)
d.rectangle([cx - 34, iy1 - 14, cx + 34, iy1 - 6], fill=WHITE)
story_text(x0, y0 + 132, x1, "MIDDLE EAST",
           "UN: ISRAEL COMMITTED WAR CRIMES IN LEBANON",
           "UN investigators cite violations.",
           hfont=SANS_B_XS, subfont=SANS_SM)

# California: storm cloud and flood
x0, y0, x1, y1 = 680, 468, 1000, 748
panel(x0, y0, x1, y1)
ix0, iy0, ix1, iy1 = x0 + 2, y0 + 2, x1 - 2, y0 + 132
d.rectangle([ix0, iy0, ix1, iy1], fill=(70, 85, 110))
cx = (ix0 + ix1) // 2
for ox, oy, r in [(-70, 0, 42), (-20, -14, 52), (36, -4, 46), (78, 6, 36)]:
    d.ellipse([cx + ox - r, iy0 + 40 + oy - r, cx + ox + r, iy0 + 40 + oy + r],
              fill=(52, 58, 74))
for rx in range(ix0 + 30, ix1 - 20, 34):
    d.line([rx, iy0 + 88, rx - 10, iy0 + 106], fill=(140, 190, 235), width=4)
for wy in (iy1 - 22, iy1 - 12):
    for wx in range(ix0 + 10, ix1 - 10, 46):
        d.arc([wx, wy - 8, wx + 40, wy + 8], 0, 180, fill=(140, 190, 235),
              width=4)
story_text(x0, y0 + 132, x1, "UNITED STATES",
           "CALIFORNIA STORM FLOODS",
           "One feared dead in Los Angeles flash floods.",
           hfont=SANS_B_22, subfont=SANS_SM)

# ---------- bottom: chess ----------
x0, y0, x1, y1 = 24, 764, 1000, 968
panel(x0, y0, x1, y1)
bx0, by0 = x0 + 16, y0 + 16
cell = 22
for r in range(8):
    for c in range(8):
        col = WHITE if (r + c) % 2 == 0 else INK
        d.rectangle([bx0 + c * cell, by0 + r * cell,
                     bx0 + (c + 1) * cell, by0 + (r + 1) * cell], fill=col)
d.rectangle([bx0, by0, bx0 + 8 * cell, by0 + 8 * cell], outline=INK, width=2)
# pieces: white king e1, black king e8, white knight, black queen
piece_font = ImageFont.truetype(FONT_DIR + "DejaVuSans-Bold.ttf", 18)
for (r, c, ch, col) in [(7, 4, "K", WHITE), (0, 4, "K", (255, 90, 90)),
                        (7, 1, "N", WHITE), (0, 3, "Q", (255, 90, 90))]:
    d.text((bx0 + c * cell + 5, by0 + r * cell + 1), ch, font=piece_font,
           fill=col)
tx = bx0 + 8 * cell + 24
d.text((tx, y0 + 18), "SPORT", font=KICK, fill=RED)
d.text((tx, y0 + 46), "GUKESH DRAWS GAME 7", font=SANS_B, fill=INK)
sub_lines = wrap_text(
    "World Chess Championship vs Sindarov stays level; Sindarov still leads the match.",
    SANS, x1 - tx - 20)
y = y0 + 92
for ln in sub_lines:
    d.text((tx, y), ln, font=SANS, fill=(60, 60, 60))
    y += 24
d.text((tx, y + 8), "Game 7 ends in a draw on 3 December.",
       font=SANS_SM, fill=(90, 90, 90))

# ---------- footer ----------
foot = "Six stories that defined Thursday, 3 December 2026  -  drawn from the day's reporting"
tw = d.textlength(foot, font=SANS_SM)
d.text(((W - tw) / 2, 982), foot, font=SANS_SM, fill=(90, 90, 90))

img.save("/home/hatch/workspace/makefun/small/news-image-20261203/image.png",
         optimize=True)
print("saved")
