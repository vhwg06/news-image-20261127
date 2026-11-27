#!/usr/bin/env python3
"""Render the make.fun news-image entry for Friday 27 November 2026.

Deterministic 1024x1024 PNG infographic built only from the story data
embedded below (36 verified stories from news-2026-11-27.md). No network,
no downloaded assets: the world map is hand-drawn polygon data.
Run: python3 generate_image.py  ->  writes entry.png next to this file.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


# ---------------------------------------------------------------- data
# (region, colour, [(headline, ...), ...]) -- headlines <= ~12 words,
# taken only from ~/workspace/make-money/makefun/news-2026-11-27.md.
REGIONS_LEFT = [
    ("NORTH AMERICA", "#C0392B", [
        "Thanksgiving storm leaves 900,000 without power",
        "Black Friday opens; holiday spending to top $1tn",
        "Trump's Thanksgiving post lashes out at critics",
    ]),
    ("LATIN AMERICA", "#D35400", [
        "Venezuela to repeal ban on opposition candidates",
        "Exiled leader Gonzalez to return to Venezuela",
        "Eni nears $51bn Argentina LNG investment call",
    ]),
    ("EUROPE", "#2471A3", [
        "EU leaders fail to agree budget, Ukraine loan",
        "De Cos chosen as next ECB president",
        "Spain heads to snap election on Sunday",
        "Marseille fan violence condemned by France, Bulgaria",
    ]),
    ("UNITED KINGDOM", "#6C3483", [
        "DWP cyber incident takes benefits services offline",
        "UK net migration falls to lowest since 1997",
        "Britain contacts 100,000 veterans over readiness",
    ]),
    ("MIDDLE EAST", "#117A65", [
        "Kuwait drone attack kills two Italian technicians",
        "Houthi strike hits Saudi refinery, kills worker",
        "Israeli strikes kill 10 in Gaza",
        "Erdogan ratifies Mecca defence pact",
    ]),
]
REGIONS_RIGHT = [
    ("AFRICA", "#B7950B", [
        "Congo Ebola cases pass 12,000 as fighting disrupts aid",
        "Militants kill 13 soldiers in southwest Niger",
        "Cairo fuel tanker fire kills 31 people",
    ]),
    ("SOUTH ASIA", "#A93226", [
        "Karachi building collapse toll rises to seven",
        "Brands shift $254m orders from Bangladesh to India",
        "Hasina return plan puts Bangladesh on edge",
    ]),
    ("EAST ASIA", "#1A5276", [
        "China stocks surge most in two years",
        "China, Japan clash over disputed islands",
        "North Korea reportedly suspends military aid to Russia",
    ]),
    ("SE ASIA / OCEANIA", "#2E86C1", [
        "New Zealand coalition falls one seat short",
        "Duterte ICC trial starts on Monday",
        "CPTPP to start accession talks with three states",
    ]),
    ("GLOBAL / TECH / SPORT", "#2C3E50", [
        "Trump unveils new tariffs on 14 trading partners",
        "Nvidia pauses AI server shipments to SE Asia",
        "Huawei guilty of trade-secrets theft in US",
        "FCC approves SpaceX million-satellite network",
        "UN warns hunger will worsen in 16 hotspots",
        "UN forecasts zero growth in maritime trade",
        "England thrash Australia in third T20",
    ]),
]

KEY_NUMBERS = [
    ("Brent crude", "~$97.62 a barrel"),
    ("Shanghai Composite", "+3.7% to 3,606.49"),
    ("NZ coalition", "65 of 130 seats - one short"),
]

TIMELINE = [
    ("08:11 UTC", "DWP cyber incident statement published"),
    ("09:25 UTC", "CPTPP accession talks announced"),
    ("11:39 UTC", "England win third T20 at the Gabba"),
    ("11:49 UTC", "Niger attack reported: 13 soldiers killed"),
    ("15:01 UTC", "10 Things daily briefing crawled"),
    ("Evening", "US markets reopen, shortened session"),
]

# Hand-drawn simplified continent outlines, (lon, lat) points.
CONTINENTS = [
    # North America
    [(-168, 66), (-140, 70), (-125, 71), (-110, 68), (-95, 69), (-85, 66),
     (-80, 73), (-65, 60), (-55, 47), (-70, 42), (-75, 35), (-80, 26),
     (-90, 21), (-97, 16), (-105, 20), (-115, 28), (-125, 40), (-125, 49),
     (-140, 60), (-155, 58)],
    # Greenland
    [(-58, 64), (-45, 60), (-32, 68), (-22, 70), (-30, 76), (-50, 76), (-58, 70)],
    # South America
    [(-80, 10), (-72, 12), (-62, 10), (-52, 5), (-40, -5), (-35, -8),
     (-40, -20), (-48, -28), (-58, -35), (-65, -41), (-70, -50), (-73, -54),
     (-70, -30), (-70, -18), (-77, -12), (-80, -5)],
    # Africa
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (30, 31), (35, 28),
     (43, 12), (51, 11), (48, 0), (40, -10), (35, -20), (32, -29), (20, -35),
     (15, -30), (12, -18), (9, -1), (9, 4), (-8, 5)],
    # Eurasia
    [(-10, 36), (-9, 43), (-2, 48), (5, 53), (8, 58), (18, 56), (24, 59),
     (30, 70), (45, 68), (60, 69), (70, 72), (90, 75), (110, 74), (130, 72),
     (150, 70), (170, 66), (178, 65), (170, 60), (162, 56), (156, 51),
     (142, 50), (140, 40), (130, 35), (127, 35), (122, 30), (120, 25),
     (110, 20), (105, 10), (100, 8), (97, 15), (92, 21), (88, 22), (80, 15),
     (77, 8), (72, 20), (66, 25), (60, 25), (57, 26), (52, 28), (48, 30),
     (44, 29), (40, 36), (36, 36), (30, 36), (26, 38), (22, 37), (18, 40),
     (12, 44), (8, 44), (3, 43), (-2, 37), (-9, 37)],
    # Australia
    [(114, -22), (114, -32), (124, -33), (130, -32), (137, -35), (140, -38),
     (147, -39), (150, -37), (153, -27), (146, -19), (142, -11), (136, -12),
     (132, -11), (126, -14), (122, -17)],
    # Japan
    [(130, 31), (133, 34), (137, 35), (140, 38), (141, 42), (144, 44),
     (141, 40), (138, 36), (132, 33)],
    # New Zealand
    [(167, -45), (170, -41), (174, -38), (178, -38), (175, -41), (168, -46)],
    # UK
    [(-5, 50), (-3, 50), (-1, 52), (0, 53), (-2, 56), (-4, 58), (-6, 55), (-5, 52)],
    # Indonesia islands (rough blobs as small polygons)
    [(95, 5), (100, 0), (105, -3), (110, -6), (115, -8), (120, -9), (125, -9),
     (130, -4), (135, -3), (140, -4), (138, -1), (130, 1), (120, 2), (110, 4),
     (100, 5)],
]
# (code, lon, lat, colour) region markers on the map
MARKERS = [
    ("NA", -100, 50, "#C0392B"), ("LA", -60, -12, "#D35400"),
    ("EU", 18, 48, "#2471A3"), ("UK", -12, 56, "#6C3483"),
    ("ME", 44, 28, "#117A65"), ("AF", 18, 3, "#B7950B"),
    ("SA", 78, 22, "#A93226"), ("EA", 118, 34, "#1A5276"),
    ("OC", 135, -25, "#2E86C1"), ("GL", -40, -35, "#2C3E50"),
]

NAVY = (15, 42, 68)
INK = (26, 26, 26)
MUTED = (90, 90, 90)
PAPER = (253, 251, 247)
GOLD = (212, 172, 13)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines fitting max_w."""
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_region_column(draw, regions, x0, x1, y, y_limit):
    """Draw region groups; returns y after the last story. Raises if overflow."""
    f_head = font(BOLD, 16)
    f_body = font(REG, 15)
    for name, colour, stories in regions:
        head = "%s  (%d)" % (name, len(stories))
        draw.text((x0, y), head, font=f_head, fill=colour)
        draw.line([(x0, y + 21), (x1, y + 21)], fill=colour, width=2)
        y += 26
        for s in stories:
            lines = wrap(draw, s, f_body, x1 - (x0 + 16))
            for i, ln in enumerate(lines):
                if i == 0:
                    draw.text((x0, y), "\u2022", font=f_body, fill=colour)
                draw.text((x0 + 16, y), ln, font=f_body, fill=INK)
                y += 18
            y += 4  # gap between stories
        y += 5  # gap between regions
    if y > y_limit + 6:
        raise SystemExit("OVERFLOW: region column ends at y=%d, limit %d" % (y, y_limit))
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- header band -------------------------------------------------
    d.rectangle([0, 0, W, 104], fill=NAVY)
    d.rectangle([0, 104, W, 108], fill=GOLD)
    d.text((16, 12), "THE WORLD IN ONE DAY  \u00b7  36 STORIES  \u00b7  10 REGIONS",
           font=font(BOLD, 15), fill=(212, 172, 13))
    d.text((16, 34), "Friday 27 November 2026", font=font(BOLD, 46), fill=(255, 255, 255))
    d.text((16, 82), "All stories happened or were first reported on this day",
           font=font(REG, 15), fill=(200, 210, 220))
    # date-check badge, top right
    bx0, by0, bx1, by1 = 776, 14, 1008, 92
    d.rounded_rectangle([bx0, by0, bx1, by1], radius=8, outline=(212, 172, 13), width=2)
    d.text((bx0 + 14, by0 + 10), "DATE CHECK \u2713", font=font(BOLD, 16), fill=(212, 172, 13))
    d.text((bx0 + 14, by0 + 38), "Friday 27 Nov 2026", font=font(BOLD, 17), fill=(255, 255, 255))

    # ---- key numbers strip -------------------------------------------
    f_lab = font(BOLD, 14)
    f_val = font(REG, 15)
    bw, gap = 322, 10
    for i, (lab, val) in enumerate(KEY_NUMBERS):
        x0 = 14 + i * (bw + gap)
        d.rounded_rectangle([x0, 116, x0 + bw, 148], radius=6,
                            fill=(255, 255, 255), outline=(200, 200, 200), width=1)
        d.text((x0 + 10, 124), lab + ":", font=f_lab, fill=NAVY)
        tw = d.textlength(lab + ": ", font=f_lab)
        d.text((x0 + 10 + tw, 124), val, font=f_val, fill=INK)

    # ---- left story column -------------------------------------------
    body_top, body_bottom = 158, 864
    left_end = draw_region_column(d, REGIONS_LEFT, 14, 500, body_top, body_bottom)

    # ---- dates-to-watch panel (fills the left column's lower space) ---
    COMING_UP = [
        ("Sun 29 Nov", "Spain snap election"),
        ("Mon 30 Nov", "Duterte ICC trial opens"),
        ("Mon", "Eni decision on $51bn Argentina LNG"),
        ("14 Sep 2027", "Huawei sentencing"),
    ]
    py0 = left_end + 10
    d.rounded_rectangle([14, py0, 500, 864], radius=8, fill=(255, 255, 255),
                        outline=(200, 200, 200), width=1)
    d.text((28, py0 + 10), "COMING UP \u2014 DATES TO WATCH",
           font=font(BOLD, 15), fill=NAVY)
    cy = py0 + 38
    for when, what in COMING_UP:
        d.text((28, cy), when, font=font(BOLD, 15), fill=(192, 57, 43))
        tw = d.textlength(when + "  ", font=font(BOLD, 15))
        d.text((28 + tw, cy), what, font=font(REG, 15), fill=INK)
        cy += 26

    # ---- world map panel (right column, top) --------------------------
    mx0, my0, mx1, my1 = 516, 158, 1010, 288
    d.rounded_rectangle([mx0, my0, mx1, my1], radius=8, fill=(232, 240, 246),
                        outline=(180, 190, 200), width=1)
    d.text((mx0 + 10, my0 + 6), "WORLD MAP \u2014 WHERE THE NEWS HAPPENED",
           font=font(BOLD, 14), fill=NAVY)
    px0, py0, px1, py1 = mx0 + 6, my0 + 26, mx1 - 6, my1 - 6

    def ll(lon, lat):
        x = px0 + (lon + 180.0) / 360.0 * (px1 - px0)
        y = py0 + (75.0 - lat) / 130.0 * (py1 - py0)
        return (x, y)

    for poly in CONTINENTS:
        d.polygon([ll(lo, la) for lo, la in poly], fill=(170, 196, 210),
                  outline=(120, 150, 170))
    for code, lon, lat, colour in MARKERS:
        cx, cy = ll(lon, lat)
        r = 10
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=colour,
                  outline=(255, 255, 255), width=2)
        tw = d.textlength(code, font=font(BOLD, 11))
        d.text((cx - tw / 2, cy - 8), code, font=font(BOLD, 11), fill=(255, 255, 255))

    # ---- right story column ------------------------------------------
    draw_region_column(d, REGIONS_RIGHT, 516, 1010, 296, body_bottom)

    # ---- UTC timeline strip -------------------------------------------
    ty0, ty1 = 872, 984
    d.rounded_rectangle([14, ty0, 1010, ty1], radius=8, fill=(15, 42, 68))
    d.text((28, ty0 + 8), "FRIDAY 27 NOVEMBER 2026 \u2014 UTC TIMELINE",
           font=font(BOLD, 15), fill=(212, 172, 13))
    f_time = font(BOLD, 15)
    f_tl = font(REG, 15)
    cell_w = (1010 - 28 - 14) / 3.0
    for i, (t, txt) in enumerate(TIMELINE):
        row, col = divmod(i, 3)
        cx = 28 + col * cell_w
        cy = ty0 + 34 + row * 40
        d.text((cx, cy), t, font=f_time, fill=(255, 255, 255))
        tw = d.textlength(t + "  ", font=f_time)
        lines = wrap(d, txt, f_tl, cell_w - tw - 12)
        for j, ln in enumerate(lines[:2]):
            d.text((cx + tw, cy + j * 18), ln, font=f_tl, fill=(215, 222, 230))

    # ---- footer --------------------------------------------------------
    d.text((14, 994),
           "All 36 stories happened or were first reported on Friday 27 November 2026.",
           font=font(REG, 15), fill=INK)
    d.text((14, 994), "", font=font(REG, 15), fill=INK)
    src = "Sources: BBC, Reuters, AP, Al Jazeera, Euronews, CNA"
    sw = d.textlength(src, font=font(REG, 13))
    d.text((1010 - sw, 996), src, font=font(REG, 13), fill=MUTED)

    img.save(OUT, format="PNG", optimize=True)
    print("wrote %s %dx%d %d bytes" % (OUT, W, H, os.path.getsize(OUT)))


if __name__ == "__main__":
    main()
