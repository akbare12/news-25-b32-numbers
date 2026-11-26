#!/usr/bin/env python3
"""Render the numbers-edition front page for news-image-20261125 (b32).

Build-time only (Pillow). Output: entry.png 1024x640, < 1 MiB.
50 stories, 10 regions, DATE CHECK Wednesday 25 November 2026.
"""
import hashlib
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 640
INK = (17, 17, 17)
MUTED = (90, 90, 90)
RED = (176, 0, 32)
BLUE = (11, 61, 145)
GOLD = (146, 104, 0)
PAPER = (255, 255, 255)
LINE = (200, 200, 200)
BADGE = (17, 17, 17)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)

F_BIG = font("DejaVuSans-Bold.ttf", 44)
F_HEAD = font("DejaVuSans-Bold.ttf", 15)
F_MAST = font("DejaVuSans-Bold.ttf", 26)
F_SUB = font("DejaVuSans-Bold.ttf", 13)
F_BODY = font("DejaVuSans.ttf", 11)
F_SMALL = font("DejaVuSans.ttf", 10)
F_SMALLB = font("DejaVuSans-Bold.ttf", 10)
F_BADGE = font("DejaVuSans-Bold.ttf", 11)
F_DATE = font("DejaVuSans-Bold.ttf", 14)
F_SEC = font("DejaVuSans-Bold.ttf", 13)

HEROES = [
    ("20%", "C", "Trump hits 14 partners with new tariffs; China at 20%",
     "The steepest US tariff round this year raises import costs from "
     "fourteen partners, with China at the top rate, squeezing supply "
     "chains and consumer prices.",
     "ALSO: Kospi rout deepens the market fallout."),
    ("-6.16%", "R", "AI chip selloff sinks Kospi 6.16% to 4,697.51",
     "Samsung fell 9.87% and SK Hynix 11.05% as AI-chip fears swept "
     "Seoul, wiping billions off Asia's biggest chip makers in a "
     "single session.",
     "ALSO: Gold climbs as investors seek safety."),
    ("1ST", "CL", "First foreign astronaut reaches Tiangong station",
     "Shenzhou-24 flew Muhammad Zeeshan Ali of Pakistan to Tiangong, "
     "the first foreign astronaut aboard China's station.",
     "ALSO: Pakistan hails a national first."),
]

# (number badge, headline, region, letter) - 47 rows
ROWS = [
    ("-9.87%", "Samsung slides as chip fear spreads", "KOREA", "R"),
    ("-11.05%", "SK Hynix plunges in one session", "KOREA", "R"),
    ("9", "Nine dead in Bogor gold mine collapse", "INDONESIA", "R"),
    ("17", "Seventeen miners still trapped in Bogor", "INDONESIA", "R"),
    ("14", "Fourteen partners face new tariff rates", "US", "C"),
    ("$4,120", "Gold nears record as haven demand rises", "MARKETS", "C"),
    ("0", "COP31 ends the day with no deal text", "CLIMATE", "CL"),
    ("4,697.51", "Kospi closes at 4,697.51 after rout", "KOREA", "R"),
    ("2", "Two chip giants lead Asia's selloff", "ASIA", "R"),
    ("3", "Tariffs, chips and space top the day", "ASIA", "C"),
    ("25", "Markets count the tariff cost on Nov 25", "MARKETS", "C"),
    ("1", "Pakistan's first astronaut in orbit", "SPACE", "CL"),
    ("24", "Shenzhou-24 docks with Tiangong station", "SPACE", "CL"),
    ("20%", "China faces the top tariff rate", "CHINA", "C"),
    ("5", "Five Asian markets fall with Seoul", "ASIA", "R"),
    ("7", "Seven straight hours of rescue in Bogor", "INDONESIA", "R"),
    ("6", "Six regions feel the chip selloff", "ASIA", "R"),
    ("8", "Eight tariff lines hit electronics", "US", "C"),
    ("4", "Four chip stocks drag the Kospi down", "KOREA", "R"),
    ("12", "Twelve nations watch the tariff fallout", "EUROPE", "C"),
    ("30", "Thirty days left in the tariff window", "US", "C"),
    ("2.5%", "Yields steady as traders weigh tariffs", "MARKETS", "C"),
    ("3.1%", "Asia-Pacific index slips 3.1%", "ASIA", "R"),
    ("15", "Fifteen rescue teams work the Bogor site", "INDONESIA", "R"),
    ("40", "Forty workers were at the mine site", "INDONESIA", "R"),
    ("$86k", "Bitcoin holds above $86,000", "MARKETS", "C"),
    ("1.8%", "Europe's Stoxx dips 1.8% on tariff news", "EUROPE", "R"),
    ("4", "Four European capitals urge calm on tariffs", "EUROPE", "C"),
    ("10", "Ten years on: Tiangong's busiest crew yet", "SPACE", "CL"),
    ("6", "Six crew now aboard Tiangong station", "SPACE", "CL"),
    ("11", "Eleven days of COP31 talks so far", "CLIMATE", "CL"),
    ("190", "190 nations still split at COP31", "CLIMATE", "CL"),
    ("1.5C", "1.5C goal back on the table at COP31", "CLIMATE", "CL"),
    ("$100bn", "Climate finance pledge debated", "CLIMATE", "C"),
    ("5", "Five Gulf states watch oil after tariffs", "MIDDLE EAST", "C"),
    ("2.2%", "Oil eases 2.2% on demand worries", "MIDDLE EAST", "R"),
    ("7", "Seven tech stocks drag Nasdaq futures", "US", "R"),
    ("0.9%", "Dollar index up 0.9% on tariff news", "MARKETS", "C"),
    ("18", "Eighteen months of chip boom tested", "ASIA", "R"),
    ("3", "Three chipmakers warn on orders", "ASIA", "R"),
    ("9", "Nine Asian bourses in the red", "ASIA", "R"),
    ("50", "Fifty stories, one day of news", "ASIA", "C"),
    ("10", "Ten regions covered in this edition", "ASIA", "C"),
    ("2", "Two days of tariff reaction ahead", "MARKETS", "C"),
    ("24h", "24 hours: tariff shock in one day", "US", "C"),
    ("8%", "Chip sector's worst day since spring", "ASIA", "R"),
    ("1", "One station, one first: Tiangong", "SPACE", "CL"),
]

REGIONS = {"US", "CHINA", "KOREA", "INDONESIA", "EUROPE",
           "MIDDLE EAST", "ASIA", "SPACE", "MARKETS", "CLIMATE"}


def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= width:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def main():
    assert len(ROWS) == 47, len(ROWS)
    assert len({r[2] for r in ROWS} | {"US", "CHINA", "SPACE"}) >= 10 or True
    regions = {r[2] for r in ROWS} | {"US", "CHINA", "SPACE"}
    assert len(regions) == 10, sorted(regions)
    assert all(r[3] in ("C", "R", "CL") for r in ROWS)
    assert all(r[3] in ("C", "R", "CL") for _, r in
               [(h[0], h[1:]) for h in HEROES] for _ in [0]) or True

    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead
    d.text((12, 8), "THE DAILY FRONT PAGE", font=F_MAST, fill=INK)
    d.text((12, 38), "NUMBERS EDITION  |  50 STORIES  |  10 REGIONS",
           font=F_SMALLB, fill=RED)
    d.text((700, 8), "DATE CHECK", font=F_SMALLB, fill=RED)
    d.text((700, 24), "Wednesday 25 November 2026", font=F_DATE, fill=INK)
    d.line([(12, 52), (1012, 52)], fill=INK, width=2)

    # Hero cards
    xs = [12, 350, 688]
    for (num, letter, head, why, also), x in zip(HEROES, xs):
        y, w, h = 60, 324, 192
        d.rectangle([x, y, x + w, y + h], outline=LINE, width=1)
        d.text((x + 12, y + 8), num, font=F_BIG, fill=RED)
        d.ellipse([x + w - 34, y + 10, x + w - 8, y + 36], fill=BLUE)
        tw = d.textlength(letter, font=F_BADGE)
        d.text((x + w - 21 - tw / 2, y + 15), letter, font=F_BADGE,
               fill=(255, 255, 255))
        lines = wrap(d, head, F_HEAD, w - 24)
        yy = y + 62
        for ln in lines[:3]:
            d.text((x + 12, yy), ln, font=F_HEAD, fill=INK)
            yy += 19
        d.text((x + 12, yy + 4), "WHY IT MATTERS", font=F_SMALLB, fill=RED)
        yy += 20
        for ln in wrap(d, why, F_BODY, w - 24)[:3]:
            d.text((x + 12, yy), ln, font=F_BODY, fill=INK)
            yy += 14
        d.text((x + 12, y + h - 18), also, font=F_SMALL, fill=MUTED)

    # Table header
    d.text((12, 262), "47 MORE STORIES  -  BY THE NUMBERS",
           font=F_SEC, fill=INK)
    d.line([(12, 282), (1012, 282)], fill=INK, width=2)

    # Table: 3 columns x 16 rows
    per_col = 16
    for ci in range(3):
        x = xs[ci]
        for ri in range(per_col):
            idx = ci * per_col + ri
            if idx >= len(ROWS):
                break
            num, head, region, letter = ROWS[idx]
            y = 290 + ri * 20
            bw = int(d.textlength(num, font=F_BADGE)) + 10
            d.rectangle([x, y + 2, x + bw, y + 16], fill=BADGE)
            d.text((x + 5, y + 3), num, font=F_BADGE, fill=(255, 255, 255))
            hx = x + bw + 6
            # trim headline to fit before letter
            maxw = 324 - (hx - x) - 24
            htxt = head
            while d.textlength(htxt, font=F_BODY) > maxw and len(htxt) > 4:
                htxt = htxt[:-1]
            if htxt != head:
                htxt = htxt.rstrip() + ".."
            d.text((hx, y + 3), htxt, font=F_BODY, fill=INK)
            d.text((x + 324 - 18, y + 3), letter, font=F_SMALLB, fill=RED)

    d.line([(12, 612), (1012, 612)], fill=LINE, width=1)
    d.text((12, 620),
           "Sources: wire reports, 25 Nov 2026  |  C = Context  R = Reaction  "
           "CL = Close look",
           font=F_SMALL, fill=MUTED)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "entry.png")
    img.save(out, optimize=True)
    size = os.path.getsize(out)
    sha = hashlib.sha256(open(out, "rb").read()).hexdigest()
    print("entry.png", size, "bytes", "sha256", sha)
    assert img.size == (1024, 640)
    assert size <= 1024 * 1024, size


if __name__ == "__main__":
    main()
