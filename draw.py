#!/usr/bin/env python3
"""Draw the front page for Wednesday 25 November 2026.

Deterministic: fixed story data, no randomness, no timestamps, no network.
Run:  python3 draw.py   -> writes entry.png (1024x1024, < 1 MiB).
"""
import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (246, 241, 229)
INK = (26, 26, 26)
RED = (160, 30, 30)
BLUE = (31, 58, 95)
GRAY = (107, 107, 107)
LIGHT = (231, 224, 207)
FAINT = (214, 205, 186)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def wrap(text, fnt, max_w):
    """Greedy word wrap to a pixel width; returns a list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if fnt.getlength(trial) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_center(d, y, text, fnt, color=INK, x0=0, x1=W):
    w = fnt.getlength(text)
    d.text(((x0 + x1 - w) / 2, y), text, font=fnt, fill=color)


def rule(d, y, x0, x1, color=INK, width=1):
    d.line([(x0, y), (x1, y)], fill=color, width=width)


# ---------------------------------------------------------------- data
LEAD_HEAD = "U.S. PROPOSES NEW TARIFFS ON 14 PARTNERS"
LEAD_SUB = "China hit hardest: +20% on top of about 25% already in place, USTR says"
LEAD_BODY = ("Washington unveils new duties on 14 trading partners on Wednesday, "
             "the sharpest tariff escalation this year. Markets slide as firms "
             "brace for higher costs.")

BIG = [
    ("MINES IN THE HORMUZ: TWO TANKERS BURN",
     "Iran's Revolutionary Guard says two oil tankers struck naval mines in "
     "the Strait of Hormuz and caught fire, as Houthi fighters hit Saudi "
     "Arabia's Ras Tanura refinery.", "tanker"),
    ("SHENZHOU-24 LIFTS PAKISTAN'S FIRST ASTRONAUT TO TIANGONG",
     "Three crew - Tang Hongbo, Wu Yi and Pakistan's Muhammad Zeeshan Ali - "
     "launch at 00:18 UTC and dock 11:56 Beijing time, the first foreign "
     "astronaut aboard China's station.", "rocket"),
]

FEATURED = [
    ("GAZA STRIKE KILLS HAMAS SECURITY CHIEF",
     "Abuelouf, his wife and two children die in a strike on al-Shati camp."),
    ("UKRAINE HITS AIRBASE, FIVE JETS DAMAGED",
     "Savasleyka strike damages three MiG-31s and two Su-34s, Kyiv says."),
    ("ZAPORIZHZHIA PLANT LOSES POWER",
     "Europe's largest nuclear plant runs on diesel generators, IAEA says."),
    ("112 DRONES IN ONE NIGHT; SEVEN KILLED",
     "Russia's overnight barrage hits six regions; Kyiv flats catch fire."),
    ("TWO SAMARA REFINERIES ABLAZE",
     "Ukrainian drones strike Syzran and Kuibyshev overnight; fires reported."),
    ("NORTH KOREA EXPELS SWISS ENVOY",
     "Pyongyang orders diplomat Sylvain Astier out; office shut in 48 hours."),
    ("COLOMBIA FREES ALL HOSTAGES",
     "Cartagena supermarket siege ends in the early hours; 1 captor killed."),
    ("EGYPT FUEL-TRUCK FIRE KILLS 21",
     "A petroleum vehicle overturns and burns; 15 injured, ministry says."),
    ("MILITANTS KILL 30 IN NIGERIA",
     "Suspected gunmen attack villages in Niger state and burn homes."),
    ("RSF DRONES KILL 19 IN SUDAN",
     "Strikes on Damazin kill 19 civilians, wound 20; five more in Roseires."),
    ("SOLOMONS SIGN NO-BASE TREATY",
     "Australia and Solomon Islands agree to bar any foreign military base."),
    ("MERZ: RUSSIA IS 'ESCALATING'",
     "Germany's chancellor warns of growing threats to Europe in Bundestag."),
    ("POPE: COP31 TALKS FAIL",
     "Leo XIV voices concern as UN climate talks end without agreement."),
]

TICKERS = [
    ("AFRICA", "Libya vows revenge over warship hit that killed 2 officers"),
    ("EUROPE", "Italy: Ukraine wrong to hit Russian ships in Libyan waters"),
    ("AFRICA", "Saudi national kidnapped by suspected IS in Niger"),
    ("MIDEAST", "IS attack kills 2 Syrian security men in Hasaka"),
    ("ASIA", "China presses Netherlands over Nexperia chip dispute"),
    ("ASIA", "India bars 'cockroach' leader Das from using passport"),
    ("MARKETS", "Nvidia slides 3.9%; S&P puts rating on watch"),
    ("MIDEAST", "Kushner presses Netanyahu on Gaza plan (reported today)"),
    ("MIDEAST", "1 killed in drone strike on al-Karama camp, Gaza"),
    ("EUROPE", "Malyn strike kills 1, wounds 5 in Zhytomyr"),
    ("EUROPE", "Russian strikes cut power in 5 Ukrainian regions"),
    ("EUROPE", "Odesa strike kills 2, wounds 3 incl. a child"),
    ("EUROPE", "BBC: 490,334 Russian soldiers dead since 2022"),
    ("SPORT", "Champions League: Barca 4-1, Liverpool 3-0, Roma hold PSG 2-2"),
    ("EUROPE", "German defence chiefs meet on US pullback from Europe"),
    ("AMERICAS", "US pauses joint military operations with Ecuador"),
    ("ASIA", "Norway-Vietnam mark 55 years of diplomatic relations"),
    ("MIDEAST", "Iran VP: US naval blockade no worry"),
    ("MIDEAST", "Saudi defences down 4 drones over Ras Tanura"),
    ("TECH", "AI staff: unreleased models too risky to ship (reported today)"),
    ("MARKETS", "IMF: Gulf economies to shrink 4.8% in 2026 as war bites"),
    ("SPORT", "Qatar F1 Grand Prix goes ahead this weekend despite war"),
]

TIMELINE = [
    ("00:18", "Shenzhou-24 launches"),
    ("03:56", "Docks at Tiangong"),
    ("06:30", "Cartagena hostages freed"),
    ("11:53", "Saudi kidnapping reported"),
    ("14:32", "India bars Das passport"),
    ("18:40", "30 killed in Nigeria"),
]

NUMBERS = [
    ("14", "partners tariffed"),
    ("112", "drones in one night"),
    ("5", "jets damaged"),
    ("490,334", "Russian dead (BBC)"),
    ("21", "killed in Egypt"),
    ("30", "killed in Nigeria"),
    ("19", "killed in Sudan"),
    ("2", "tankers mined"),
]


# ---------------------------------------------------------------- icons
def icon_tanker(d, x, y, s):
    d.polygon([(x, y + s * 0.55), (x + s, y + s * 0.55), (x + s * 0.92, y + s * 0.85),
               (x + s * 0.08, y + s * 0.85)], fill=(60, 60, 60))
    d.rectangle([x + s * 0.62, y + s * 0.30, x + s * 0.88, y + s * 0.55], fill=(60, 60, 60))
    d.rectangle([x + s * 0.10, y + s * 0.38, x + s * 0.58, y + s * 0.55], fill=RED)
    d.line([(x, y + s * 0.92), (x + s, y + s * 0.92)], fill=BLUE, width=2)
    # mine: spiky circle
    import math
    cx, cy, r = x + s * 0.20, y + s * 0.16, s * 0.07
    for ang in range(0, 360, 45):
        a = math.radians(ang)
        d.line([(cx + r * 0.7 * math.cos(a), cy + r * 0.7 * math.sin(a)),
                (cx + r * 1.5 * math.cos(a), cy + r * 1.5 * math.sin(a))],
               fill=INK, width=2)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=INK)
    # flame
    d.polygon([(x + s * 0.38, y + s * 0.30), (x + s * 0.46, y + s * 0.08),
               (x + s * 0.54, y + s * 0.30)], fill=(214, 120, 20))


def icon_rocket(d, x, y, s):
    d.polygon([(x + s * 0.42, y + s * 0.05), (x + s * 0.58, y + s * 0.05),
               (x + s * 0.62, y + s * 0.45), (x + s * 0.38, y + s * 0.45)],
              fill=(200, 200, 200), outline=INK)
    d.polygon([(x + s * 0.38, y + s * 0.45), (x + s * 0.22, y + s * 0.70),
               (x + s * 0.38, y + s * 0.60)], fill=RED)
    d.polygon([(x + s * 0.62, y + s * 0.45), (x + s * 0.78, y + s * 0.70),
               (x + s * 0.62, y + s * 0.60)], fill=RED)
    d.ellipse([x + s * 0.44, y + s * 0.16, x + s * 0.56, y + s * 0.30], fill=BLUE)
    d.polygon([(x + s * 0.44, y + s * 0.62), (x + s * 0.56, y + s * 0.62),
               (x + s * 0.50, y + s * 0.85)], fill=(214, 120, 20))
    # small stars: 4-point diamonds
    for sx, sy, r in [(x + s * 0.12, y + s * 0.18, 3), (x + s * 0.88, y + s * 0.22, 3),
                      (x + s * 0.86, y + s * 0.82, 2)]:
        d.polygon([(sx, sy - r), (sx + r, sy), (sx, sy + r), (sx - r, sy)], fill=INK)


def icon_jet(d, x, y, s):
    d.polygon([(x + s * 0.08, y + s * 0.55), (x + s * 0.85, y + s * 0.40),
               (x + s * 0.95, y + s * 0.48), (x + s * 0.55, y + s * 0.62),
               (x + s * 0.30, y + s * 0.75), (x + s * 0.22, y + s * 0.62)],
              fill=(70, 70, 70))
    d.polygon([(x + s * 0.45, y + s * 0.30), (x + s * 0.55, y + s * 0.48),
               (x + s * 0.40, y + s * 0.50)], fill=(70, 70, 70))


def icon_tower(d, x, y, s):
    d.polygon([(x + s * 0.28, y + s * 0.12), (x + s * 0.72, y + s * 0.12),
               (x + s * 0.62, y + s * 0.88), (x + s * 0.38, y + s * 0.88)],
              outline=INK, width=2)
    d.line([(x + s * 0.35, y + s * 0.05), (x + s * 0.30, y - s * 0.06)], fill=GRAY, width=2)
    d.line([(x + s * 0.50, y + s * 0.02), (x + s * 0.50, y - s * 0.08)], fill=GRAY, width=2)
    d.line([(x + s * 0.65, y + s * 0.05), (x + s * 0.70, y - s * 0.06)], fill=GRAY, width=2)


def icon_flame(d, x, y, s):
    d.polygon([(x + s * 0.50, y + s * 0.02), (x + s * 0.80, y + s * 0.45),
               (x + s * 0.68, y + s * 0.85), (x + s * 0.32, y + s * 0.85),
               (x + s * 0.20, y + s * 0.45)], fill=(214, 120, 20))
    d.polygon([(x + s * 0.50, y + s * 0.35), (x + s * 0.64, y + s * 0.60),
               (x + s * 0.36, y + s * 0.60)], fill=(240, 200, 40))


def icon_embassy(d, x, y, s):
    d.rectangle([x + s * 0.15, y + s * 0.30, x + s * 0.85, y + s * 0.88], outline=INK, width=2)
    d.polygon([(x + s * 0.08, y + s * 0.30), (x + s * 0.50, y + s * 0.08),
               (x + s * 0.92, y + s * 0.30)], fill=INK)
    for cx in (0.30, 0.50, 0.70):
        d.line([(x + s * cx, y + s * 0.38), (x + s * cx, y + s * 0.80)], fill=INK, width=2)
    d.line([(x + s * 0.50, y + s * 0.08), (x + s * 0.50, y - s * 0.08)], fill=INK, width=2)
    d.polygon([(x + s * 0.50, y - s * 0.08), (x + s * 0.72, y - s * 0.02),
               (x + s * 0.50, y + s * 0.04)], fill=RED)


def icon_globe(d, x, y, s):
    cx, cy, r = x + s / 2, y + s / 2, s * 0.44
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=BLUE, width=2)
    d.ellipse([cx - r * 0.45, cy - r, cx + r * 0.45, cy + r], outline=BLUE, width=1)
    d.line([(cx - r, cy), (cx + r, cy)], fill=BLUE, width=1)
    d.arc([cx - r, cy - r * 0.55, cx + r, cy + r * 0.55], 0, 360, fill=BLUE, width=1)


def icon_ball(d, x, y, s):
    import math
    cx, cy, r = x + s / 2, y + s / 2, s * 0.42
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=INK, width=2)
    d.polygon([(cx, cy - r * 0.35), (cx + r * 0.33, cy - r * 0.11),
               (cx + r * 0.20, cy + r * 0.28), (cx - r * 0.20, cy + r * 0.28),
               (cx - r * 0.33, cy - r * 0.11)], fill=INK)
    for ang in (90, 210, 330):
        a = math.radians(ang)
        d.line([(cx + r * 0.35 * math.cos(a), cy - r * 0.35 * math.sin(a)),
                (cx + r * 0.9 * math.cos(a), cy - r * 0.9 * math.sin(a))],
               fill=INK, width=1)


ICONS = {"tanker": icon_tanker, "rocket": icon_rocket, "jet": icon_jet,
         "tower": icon_tower, "flame": icon_flame, "embassy": icon_embassy,
         "globe": icon_globe, "ball": icon_ball}

# small icon per featured story index (None = no icon)
FEATURE_ICONS = [None, "jet", "tower", None, None, "embassy", None,
                 "flame", None, None, None, None, None]


# ---------------------------------------------------------------- page
def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 16  # outer margin
    d.rectangle([4, 4, W - 5, H - 5], outline=INK, width=2)
    d.rectangle([9, 9, W - 10, H - 10], outline=INK, width=1)

    # ---- masthead (14-136)
    draw_center(d, 16, "THE WORLD TODAY", SERIF_B(58), INK)
    rule(d, 86, M, W - M, INK, 2)
    draw_center(d, 92, "WEDNESDAY, 25 NOVEMBER 2026", SANS_B(17), RED)
    d.text((M, 94), "38 STORIES", font=SANS_B(11), fill=GRAY)
    r = "8 REGIONS"
    d.text((W - M - SANS_B(11).getlength(r), 94), r, font=SANS_B(11), fill=GRAY)
    rule(d, 114, M, W - M, INK, 1)

    # ---- date-check strip (118-134)
    strip = "EVERY STORY BELOW HAPPENED - OR WAS FIRST REPORTED - ON THIS DAY"
    draw_center(d, 120, strip, SANS_B(11), BLUE)

    # ---- lead (138-246)
    y = 138
    rule(d, y, M, W - M, RED, 3)
    d.text((M, y + 6), "LEAD", font=SANS_B(11), fill=RED)
    d.text((M, y + 22), LEAD_HEAD, font=SERIF_B(25), fill=INK)
    d.text((M, y + 54), LEAD_SUB, font=SANS_B(13), fill=BLUE)
    body_lines = wrap(LEAD_BODY, SERIF(13), 700)
    yy = y + 74
    for ln in body_lines:
        d.text((M, yy), ln, font=SERIF(13), fill=INK)
        yy += 16
    # stacked tariff bar, right side
    bx, by, bw = 748, y + 22, 244
    d.text((bx, by), "CHINA TARIFFS, % OF VALUE", font=SANS_B(10), fill=GRAY)
    bar_y = by + 18
    d.rectangle([bx, bar_y, bx + bw, bar_y + 18], fill=(200, 200, 200))
    d.rectangle([bx, bar_y, bx + int(bw * 25 / 50), bar_y + 18], fill=GRAY)
    d.rectangle([bx + int(bw * 25 / 50), bar_y, bx + int(bw * 45 / 50), bar_y + 18], fill=RED)
    d.text((bx, bar_y + 22), "existing ~25%", font=SANS(10), fill=INK)
    d.text((bx + int(bw * 25 / 50) + 2, bar_y + 22), "new +20%", font=SANS_B(10), fill=RED)
    d.text((bx, bar_y + 38), "Total about 45% on Chinese goods", font=SANS(10), fill=INK)

    # ---- two big stories (250-388)
    y = 250
    rule(d, y, M, W - M, INK, 1)
    col_w = (W - 2 * M - 12) // 2
    for i, (head, body, icon) in enumerate(BIG):
        x0 = M + i * (col_w + 12)
        d.text((x0, y + 8), "TOP STORY", font=SANS_B(10), fill=RED)
        ICONS[icon](d, x0 + col_w - 52, y + 6, 48)
        hl = wrap(head, SERIF_B(16), col_w - 56)
        yy = y + 26
        for ln in hl:
            d.text((x0, yy), ln, font=SERIF_B(16), fill=INK)
            yy += 20
        bl = wrap(body, SANS(11), col_w - 8)
        yy += 2
        for ln in bl:
            d.text((x0, yy), ln, font=SANS(11), fill=INK)
            yy += 14
    rule(d, 388, M, W - M, INK, 1)

    # ---- featured grid (396-663)
    y = 396
    d.text((M, y), "MORE FROM AROUND THE WORLD", font=SANS_B(11), fill=RED)
    d.text((W - M - SANS(10).getlength("13 featured stories"), y + 1),
           "13 featured stories", font=SANS(10), fill=GRAY)
    grid_y = y + 18
    row_h = 35
    for idx, (head, body) in enumerate(FEATURED):
        r_idx, c_idx = divmod(idx, 2)
        x0 = M + c_idx * (col_w + 12)
        yy = grid_y + r_idx * row_h
        icon = FEATURE_ICONS[idx]
        tx = x0
        if icon:
            ICONS[icon](d, x0, yy + 2, 26)
            tx = x0 + 32
        d.text((tx, yy), head, font=SANS_B(12), fill=INK)
        bl = wrap(body, SANS(10), col_w - (32 if icon else 0) - 4)
        d.text((tx, yy + 15), bl[0] if bl else "", font=SANS(10), fill=(60, 60, 60))
        if r_idx < 6:
            d.line([(x0, yy + row_h - 5), (x0 + col_w, yy + row_h - 5)],
                   fill=FAINT, width=1)
    # date-check box in the 14th slot
    r_idx, c_idx = divmod(len(FEATURED), 2)
    x0 = M + c_idx * (col_w + 12)
    yy = grid_y + r_idx * row_h
    icon_globe(d, x0, yy + 2, 26)
    d.text((x0 + 32, yy), "DATE CHECK", font=SANS_B(12), fill=BLUE)
    d.text((x0 + 32, yy + 15), "Every story verified against a major outlet",
           font=SANS(10), fill=(60, 60, 60))
    d.text((x0 + 32, yy + 27), "for a 25 November 2026 date.",
           font=SANS(10), fill=(60, 60, 60))
    rule(d, grid_y + 7 * row_h + 4, M, W - M, INK, 1)

    # ---- ticker band (671-858)
    y = grid_y + 7 * row_h + 12
    d.text((M, y), "THE DAY IN BRIEF", font=SANS_B(11), fill=RED)
    d.text((W - M - SANS(10).getlength("22 more stories"), y + 1),
           "22 more stories", font=SANS(10), fill=GRAY)
    tick_y = y + 18
    tick_h = 15
    for idx, (tag, text) in enumerate(TICKERS):
        r_idx, c_idx = divmod(idx, 2)
        x0 = M + c_idx * (col_w + 12)
        yy = tick_y + r_idx * tick_h
        d.text((x0, yy), tag + " - ", font=SANS_B(10), fill=BLUE)
        tw = SANS_B(10).getlength(tag + " - ")
        d.text((x0 + tw, yy), text, font=SANS(10), fill=INK)
    rule(d, tick_y + 11 * tick_h + 4, M, W - M, INK, 1)

    # ---- UTC timeline (866-914)
    y = tick_y + 11 * tick_h + 12
    d.text((M, y), "THE DAY IN UTC", font=SANS_B(11), fill=RED)
    tl_y = y + 32
    rule(d, tl_y, M + 10, W - M - 10, INK, 1)
    n = len(TIMELINE)
    for i, (t, label) in enumerate(TIMELINE):
        cx = M + 30 + i * ((W - 2 * M - 60) // (n - 1))
        d.ellipse([cx - 4, tl_y - 4, cx + 4, tl_y + 4], fill=RED)
        tcx = min(max(cx, M + 30), W - M - 30)
        draw_center(d, tl_y - 20, t, SANS_B(11), INK, tcx - 30, tcx + 30)
        lcx = min(max(cx, M + 70), W - M - 70)
        draw_center(d, tl_y + 8, label, SANS(9), (60, 60, 60), lcx - 70, lcx + 70)
    rule(d, tl_y + 22, M, W - M, INK, 1)

    # ---- day in numbers (922-978)
    y = tl_y + 30
    d.text((M, y), "THE DAY IN NUMBERS", font=SANS_B(11), fill=RED)
    num_y = y + 18
    cell_w = (W - 2 * M) // len(NUMBERS)
    for i, (num, label) in enumerate(NUMBERS):
        x0 = M + i * cell_w
        draw_center(d, num_y, num, SANS_B(16), RED, x0, x0 + cell_w)
        draw_center(d, num_y + 20, label, SANS(9), (60, 60, 60), x0, x0 + cell_w)
        if i:
            d.line([(x0, num_y), (x0, num_y + 34)], fill=FAINT, width=1)
    rule(d, num_y + 38, M, W - M, INK, 2)

    # ---- footer
    foot = ("Sources: Reuters - AP - BBC - NYT - UEFA - IAEA - KCNA - POLITICO - Axios  |  "
            "All 38 stories happened or were first reported on 25 November 2026.")
    draw_center(d, num_y + 46, foot, SANS(9), GRAY)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, format="PNG")
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    build()
