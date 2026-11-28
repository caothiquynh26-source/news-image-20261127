#!/usr/bin/env python3
"""Draw the front page of 27 November 2026 as one 1024x1024 PNG.

Meridian Press style: a cream broadsheet with a navy masthead, a big lead
story, seven more panels and an "ALSO TODAY" footer strip. Every picture is
drawn in code with PIL primitives; every headline was verified against two
or more news sources for Friday 27 November 2026.

Scenes are drawn in normalised coordinates (0..1 across their box) so each
one fits whatever space its panel leaves for it.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (26, 26, 26)
NAVY = (30, 58, 95)
RED = (185, 28, 28)
RULE = (180, 172, 155)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def vgrad(draw, box, top, bottom):
    """Vertical gradient inside box (x0, y0, x1, y1)."""
    x0, y0, x1, y1 = box
    span = max(1, y1 - y0)
    for i in range(span):
        t = i / span
        c = tuple(int(top[k] + (bottom[k] - top[k]) * t) for k in range(3))
        draw.line([(x0, y0 + i), (x1, y0 + i)], fill=c)


def wrap(draw, text, fnt, width):
    """Greedy word wrap returning a list of lines fitting width pixels."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def panel(draw, x, y, w, h, tag, headline, deck, hsize=25, dsize=15,
          max_deck=3):
    """One story panel: tag, headline, deck, then a scene in the space left.

    Returns the scene box so the caller can draw into it.
    """
    draw.rectangle([x, y, x + w, y + h], outline=RULE, width=1)
    draw.rectangle([x, y, x + w, y + 22], fill=NAVY)
    draw.text((x + 8, y + 4), tag, font=SANS_B(12), fill=(255, 255, 255))
    hf = SANS_B(hsize)
    lines = wrap(draw, headline, hf, w - 16)
    ty = y + 28
    for ln in lines:
        draw.text((x + 8, ty), ln, font=hf, fill=INK)
        ty += hsize + 3
    df = SANS(dsize)
    dlines = wrap(draw, deck, df, w - 16)[:max_deck]
    for ln in dlines:
        draw.text((x + 8, ty), ln, font=df, fill=(60, 60, 60))
        ty += dsize + 4
    return (x + 1, ty + 4, x + w - 1, y + h - 1)


def uv(box):
    """Return (X, Y) mappers from unit coordinates to pixels in box."""
    x0, y0, x1, y1 = box
    bw, bh = x1 - x0, y1 - y0
    return (lambda u: x0 + u * bw), (lambda v: y0 + v * bh)


def star_ring(draw, box, cx, cy, r, n=12, color=(255, 204, 0), size=0.05):
    """Ring of round stars; radius and size are fractions of the box's
    short side so the ring stays circular in wide, short boxes."""
    X, Y = uv(box)
    m = min(box[2] - box[0], box[3] - box[1])
    ccx, ccy = X(cx), Y(cy)
    for i in range(n):
        a = -math.pi / 2 + 2 * math.pi * i / n
        px, py = ccx + r * m * math.cos(a), ccy + r * m * math.sin(a)
        s = size * m
        draw.ellipse([px - s, py - s, px + s, py + s], fill=color)


def eu_scene(draw, box):
    vgrad(draw, box, (28, 52, 110), (70, 110, 170))
    star_ring(draw, box, 0.5, 0.38, 0.24)
    X, Y = uv(box)
    draw.rectangle([X(0), Y(0.78), X(1), Y(1)], fill=(60, 42, 28))
    for cx in (0.22, 0.5, 0.78):
        draw.ellipse([X(cx - 0.035), Y(0.52), X(cx + 0.035), Y(0.62)],
                     fill=(235, 210, 180))
        draw.polygon([(X(cx - 0.06), Y(0.78)), (X(cx - 0.035), Y(0.62)),
                      (X(cx + 0.035), Y(0.62)), (X(cx + 0.06), Y(0.78))],
                     fill=(70, 80, 110))
    draw.text((X(0.03), Y(0.84)), "BRUSSELS", font=SANS_B(13),
              fill=(255, 255, 255))


def drone_scene(draw, box):
    vgrad(draw, box, (12, 16, 40), (48, 32, 70))
    X, Y = uv(box)
    for cx, cy, r in [(0.22, 0.34, 0.24), (0.60, 0.46, 0.16), (0.85, 0.26, 0.12)]:
        m = min(box[2] - box[0], box[3] - box[1])
        px, py = X(cx), Y(cy)
        draw.ellipse([px - r * m, py - r * m, px + r * m, py + r * m],
                     fill=(255, 140, 40))
        draw.ellipse([px - r * m / 2, py - r * m / 2, px + r * m / 2,
                      py + r * m / 2], fill=(255, 210, 90))
    for cx, cy in [(0.42, 0.18), (0.72, 0.55), (0.12, 0.62)]:
        s = 0.03 * (box[2] - box[0])
        draw.line([(X(cx) - s, Y(cy)), (X(cx) + s, Y(cy))], fill=(220, 220, 220),
                  width=2)
        draw.line([(X(cx), Y(cy) - s), (X(cx), Y(cy) + s)], fill=(220, 220, 220),
                  width=2)
    draw.rectangle([X(0), Y(0.82), X(1), Y(1)], fill=(20, 20, 26))
    for i in range(6):
        bx = 0.02 + i * 0.16
        bh = 0.10 + (i % 3) * 0.04
        draw.rectangle([X(bx), Y(0.82 - bh), X(bx + 0.11), Y(0.82)],
                       fill=(38, 38, 48))


def storm_scene(draw, box):
    vgrad(draw, box, (70, 84, 100), (130, 140, 150))
    X, Y = uv(box)
    draw.polygon([(X(0.38), Y(0.06)), (X(0.30), Y(0.42)), (X(0.38), Y(0.42)),
                  (X(0.28), Y(0.88)), (X(0.46), Y(0.36)), (X(0.38), Y(0.36))],
                 fill=(255, 220, 60))
    for i in range(12):
        rx = 0.04 + i * 0.08
        draw.line([(X(rx), Y(0.04)), (X(rx - 0.03), Y(0.40))],
                  fill=(200, 210, 220), width=2)
    draw.rectangle([X(0), Y(0.86), X(1), Y(1)], fill=(40, 44, 52))
    for i in range(4):
        bx = 0.03 + i * 0.24
        draw.polygon([(X(bx), Y(0.86)), (X(bx + 0.09), Y(0.58)),
                      (X(bx + 0.18), Y(0.86))], fill=(24, 26, 34))


def nz_scene(draw, box):
    vgrad(draw, box, (120, 170, 220), (210, 230, 240))
    X, Y = uv(box)
    draw.ellipse([X(0.66), Y(0.06), X(0.82), Y(0.28)], fill=(255, 236, 150))
    draw.polygon([(X(0), Y(0.72)), (X(0.28), Y(0.42)), (X(0.62), Y(0.62)),
                  (X(1), Y(0.40)), (X(1), Y(1)), (X(0), Y(1))], fill=(90, 150, 80))
    draw.rectangle([X(0.28), Y(0.52), X(0.44), Y(0.86)], fill=(235, 235, 228))
    draw.ellipse([X(0.28), Y(0.40), X(0.44), Y(0.54)], fill=(200, 200, 190))
    draw.rectangle([X(0.62), Y(0.62), X(0.84), Y(0.86)], fill=(185, 40, 40))
    draw.text((X(0.65), Y(0.68)), "65 / 130", font=SANS_B(13),
              fill=(255, 255, 255))


def norse_scene(draw, box):
    vgrad(draw, box, (170, 200, 230), (225, 235, 242))
    X, Y = uv(box)
    draw.ellipse([X(0.08), Y(0.10), X(0.34), Y(0.30)], fill=(255, 255, 255))
    draw.ellipse([X(0.58), Y(0.20), X(0.80), Y(0.36)], fill=(255, 255, 255))
    cx, cy = 0.5, 0.52
    draw.ellipse([X(cx - 0.34), Y(cy - 0.10), X(cx + 0.34), Y(cy + 0.10)],
                 fill=(70, 80, 95))
    draw.polygon([(X(cx + 0.12), Y(cy - 0.08)), (X(cx + 0.24), Y(cy - 0.34)),
                  (X(cx + 0.30), Y(cy - 0.34)), (X(cx + 0.20), Y(cy - 0.06))],
                 fill=(70, 80, 95))
    draw.polygon([(X(cx - 0.10), Y(cy + 0.08)), (X(cx - 0.22), Y(cy + 0.30)),
                  (X(cx - 0.14), Y(cy + 0.30)), (X(cx - 0.03), Y(cy + 0.10))],
                 fill=(70, 80, 95))
    s = 0.05 * (box[2] - box[0])
    draw.line([(X(cx - 0.40), Y(cy - 0.38)), (X(cx - 0.24), Y(cy + 0.02))],
              fill=RED, width=7)
    draw.line([(X(cx - 0.24), Y(cy - 0.38)), (X(cx - 0.40), Y(cy + 0.02))],
              fill=RED, width=7)
    draw.rectangle([X(0), Y(0.88), X(1), Y(1)], fill=(110, 120, 110))


def karachi_scene(draw, box):
    vgrad(draw, box, (200, 190, 170), (150, 140, 128))
    X, Y = uv(box)
    blocks = [(0.03, 0.52, 0.28, 0.30), (0.24, 0.64, 0.34, 0.26),
              (0.56, 0.56, 0.26, 0.28), (0.10, 0.78, 0.38, 0.20)]
    for i, (bx, by, bw, bh) in enumerate(blocks):
        g = 120 - i * 8
        draw.rectangle([X(bx), Y(by), X(bx + bw), Y(by + bh)], fill=(g, g - 8, g - 16))
    draw.line([(X(0.82), Y(0.04)), (X(0.82), Y(0.78))], fill=(90, 70, 40), width=5)
    draw.line([(X(0.82), Y(0.04)), (X(0.50), Y(0.16))], fill=(90, 70, 40), width=4)
    draw.line([(X(0.50), Y(0.16)), (X(0.50), Y(0.36))], fill=(60, 50, 40), width=3)
    draw.ellipse([X(0.47), Y(0.36), X(0.53), Y(0.44)], fill=(255, 200, 60))
    draw.rectangle([X(0), Y(0.88), X(1), Y(1)], fill=(96, 88, 80))


def trump_scene(draw, box):
    X, Y = uv(box)
    for i in range(7):
        draw.rectangle([X(0), Y(i / 7 * 0.82), X(0.5), Y((i + 1) / 7 * 0.82)],
                       fill=(178, 34, 52) if i % 2 == 0 else (255, 255, 255))
    draw.rectangle([X(0), Y(0), X(0.20), Y(0.36)], fill=(30, 58, 95))
    for r in range(3):
        for c in range(4):
            px, py = X(0.025 + c * 0.05), Y(0.06 + r * 0.11)
            draw.ellipse([px - 2, py - 2, px + 2, py + 2], fill=(255, 255, 255))
    draw.rectangle([X(0.5), Y(0), X(1), Y(0.82)], fill=(20, 60, 140))
    star_ring(draw, box, 0.75, 0.41, 0.34, color=(255, 255, 255), size=0.06)
    draw.rectangle([X(0), Y(0.82), X(1), Y(1)], fill=(60, 42, 28))
    draw.rectangle([X(0.42), Y(0.52), X(0.58), Y(0.82)], fill=(90, 64, 40))


def brent_scene(draw, box):
    vgrad(draw, box, (255, 170, 60), (200, 80, 40))
    X, Y = uv(box)
    draw.line([(X(0.22), Y(0.94)), (X(0.30), Y(0.30))], fill=(30, 30, 30), width=6)
    draw.line([(X(0.42), Y(0.94)), (X(0.34), Y(0.30))], fill=(30, 30, 30), width=6)
    for v in (0.44, 0.60, 0.76):
        draw.line([(X(0.22 + (0.42 - 0.22) * (v - 0.30) / 0.64), Y(v)),
                   (X(0.42 - (0.42 - 0.22) * (v - 0.30) / 0.64), Y(v))],
                  fill=(30, 30, 30), width=4)
    draw.rectangle([X(0.06), Y(0.86), X(0.16), Y(0.94)], fill=(40, 40, 40))
    draw.polygon([(X(0.68), Y(0.90)), (X(0.78), Y(0.52)), (X(0.88), Y(0.90))],
                 fill=(34, 139, 34))
    draw.line([(X(0.78), Y(0.52)), (X(0.78), Y(0.30))], fill=(34, 139, 34), width=5)
    draw.line([(X(0.70), Y(0.30)), (X(0.86), Y(0.30))], fill=(34, 139, 34), width=5)
    draw.text((X(0.04), Y(0.06)), "$95.44", font=SANS_B(26), fill=(255, 255, 255))


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead
    d.rectangle([0, 0, W, 112], fill=NAVY)
    d.text((W // 2, 12), "THE WORLD IN ONE DAY", font=SERIF_B(52),
           fill=(255, 255, 255), anchor="ma")
    d.text((W // 2, 76), "FRIDAY  •  27 NOVEMBER 2026  •  EIGHT STORIES, ONE DAY",
           font=SANS_B(17), fill=(255, 204, 0), anchor="ma")
    d.line([(24, 120), (W - 24, 120)], fill=RED, width=3)

    # Lead story: EU summit
    box = panel(d, 24, 132, 620, 330, "EUROPE  •  LEAD",
                "EU summit ends with no deal",
                "After a 12-hour night in Brussels, leaders leave without a "
                "2028–34 budget — and the €45bn Ukraine loan still unsettled. "
                "24 states back the loan; talks resume in December.",
                hsize=38, dsize=16)
    eu_scene(d, box)

    # Right column: drones, then storms
    box = panel(d, 668, 132, 332, 162, "WAR IN UKRAINE",
                "155 drones in one night",
                "83 of them jet-powered Shaheds. 110 downed; strikes hit 27 "
                "sites and cut power in six regions.", hsize=24, dsize=14,
                max_deck=2)
    drone_scene(d, box)
    box = panel(d, 668, 302, 332, 162, "UNITED STATES",
                "700,000 still in the dark",
                "Thanksgiving storms keep homes powerless into Friday across "
                "the US east coast; 400 flights cancelled.", hsize=24, dsize=14,
                max_deck=2)
    storm_scene(d, box)

    # Middle row: NZ, Norse, Karachi
    box = panel(d, 24, 482, 320, 248, "NEW ZEALAND",
                "One seat short of power",
                "Final count leaves Luxon's coalition on 65 of 130 seats. The "
                "centrist Opportunity Party, with 7, holds the balance.",
                hsize=24, dsize=14)
    nz_scene(d, box)
    box = panel(d, 352, 482, 320, 248, "AVIATION",
                "Norse Atlantic goes bust",
                "Budget carrier files for bankruptcy and grounds every flight, "
                "stranding travellers; fuel costs blamed.", hsize=24, dsize=14)
    norse_scene(d, box)
    box = panel(d, 680, 482, 320, 248, "PAKISTAN",
                "Toll reaches 8 in Karachi",
                "A man is pulled alive from the rubble 54 hours after a "
                "six-storey block fell; about 10 still missing.", hsize=24, dsize=14)
    karachi_scene(d, box)

    # Bottom row: Trump, Brent
    box = panel(d, 24, 750, 488, 168, "WASHINGTON",
                "Trump rewrites the NATO line",
                "He softens a joint statement to name Ukraine too, says he "
                "asked Putin to pull back — and welcomes him to the G20.",
                hsize=24, dsize=14, max_deck=2)
    trump_scene(d, box)
    box = panel(d, 536, 750, 464, 168, "MARKETS",
                "Oil's first weekly gain in a month",
                "Brent settles at $95.44, up about 3% on the week, as tanker "
                "attacks and strikes on Saudi refineries jolt supply.",
                hsize=24, dsize=14, max_deck=2)
    brent_scene(d, box)

    # Footer strip
    d.rectangle([24, 934, W - 24, 1004], fill=(238, 232, 218), outline=RULE, width=1)
    d.text((36, 942), "ALSO TODAY", font=SANS_B(15), fill=RED)
    foot = ("Spain votes Sunday as conservatives lead  •  US Army's first "
            "Dark Eagle hypersonic battery combat-ready  •  UN warns hunger "
            "will worsen in 16 hotspots")
    fy = 964
    for ln in wrap(d, foot, SANS(14), W - 72)[:2]:
        d.text((36, fy), ln, font=SANS(14), fill=INK)
        fy += 18
    d.text((W // 2, 1012), "Drawn from the day's reporting — Reuters, AP, AFP, Xinhua, Kyiv Post",
           font=SANS(11), fill=(120, 114, 100), anchor="ma")
    return img


if __name__ == "__main__":
    out = os.environ.get("ENTRY_OUT", "entry.png")
    build().save(out, optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")
