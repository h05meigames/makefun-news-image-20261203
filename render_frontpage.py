#!/usr/bin/env python3
"""Draw the front page for the news-image-20261203 bounty.

A 1024x1024 newspaper front page summing up Thursday 3 December 2026:
the daytime drone barrage on Kyiv, the tanker hit leaving the Strait of
Hormuz as Brent tops $96, the Epstein files bill clearing Congress, Kim
Jong Un's first state visit to China in 44 years, and the deaths of
Warren Buffett (96) and Michael Caine (93). Everything is drawn with
Pillow: no network access, no random numbers, no timestamps, so repeated
runs write identical PNG bytes.

The news behind the page (verified by web search on 3 Dec 2026):
- Kyiv: a rare daytime barrage of jet-powered drones and missiles hits
  the capital, killing 10 and wounding 50+; a fire near the Opera House
  damages the German embassy a day after shrapnel hit the British
  ambassador's residence; six die at a Kharkiv bus station.
- Hormuz: an LNG carrier is hit by an unknown projectile leaving the
  Gulf through the Strait; Iran says another tanker caught fire on a sea
  mine; Brent crude climbs past $96.
- Washington: the Epstein Files Transparency Act II passes the House
  419-4 and the Senate by unanimous consent; survivors, state attorneys
  general and Congress may now sue the Justice Department for withheld
  files. The bill goes to President Trump.
- Beijing: Kim Jong Un ends his first state visit to China in 44 years
  after a second meeting with Xi Jinping.
- Obituaries: Warren Buffett dies at 96; Michael Caine dies at 93.
- Also today: Spain's Feijoo vows to govern; India approves expanding
  parliament to 816 seats; the Pentagon confirms China's orbital weapon
  test; Chinese cuisine joins UNESCO's heritage list; 224 migrants die
  off Mauritania; a storm floods Southern California; a Russian corn
  ship sinks in the Caspian, 15 missing.
"""

import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

# --------------------------------------------------------------------------
# Page geometry and palette
# --------------------------------------------------------------------------
PAGE_W = 1024
PAGE_H = 1024
EDGE = 36                 # left/right margin
FAR = PAGE_W - EDGE       # right text edge
COL_W = 464               # width of each half-page column

PAPER = (248, 244, 234)
INK = (17, 17, 17)
KICKER_RED = (166, 25, 46)
SEA_BLUE = (28, 78, 122)
DUSK = (38, 52, 84)
NIGHT = (16, 22, 40)
SAND = (217, 196, 143)
MUTED = (90, 90, 90)
SOFT = (60, 60, 60)
PANEL_BEIGE = (232, 226, 208)
LIT_WINDOW = (255, 200, 90)
SKY_BAND = (64, 74, 110)
DOME_GREY = (120, 120, 128)
COLUMN_GREY = (150, 150, 158)

FONT_DIR = "/usr/share/fonts/truetype/liberation/"


def _typeface(filename, size):
    return ImageFont.truetype(FONT_DIR + filename, size)


def serif_bold(size):
    return _typeface("LiberationSerif-Bold.ttf", size)


def serif(size):
    return _typeface("LiberationSerif-Regular.ttf", size)


def serif_italic(size):
    return _typeface("LiberationSerif-Italic.ttf", size)


def sans_bold(size):
    return _typeface("LiberationSans-Bold.ttf", size)


def sans(size):
    return _typeface("LiberationSans-Regular.ttf", size)


# --------------------------------------------------------------------------
# Page helper: drawing surface plus text flow
# --------------------------------------------------------------------------
class FrontPage:
    def __init__(self):
        self.image = Image.new("RGB", (PAGE_W, PAGE_H), PAPER)
        self.pen = ImageDraw.Draw(self.image)

    def text(self, xy, string, face, colour=INK, anchor=None):
        self.pen.text(xy, string, font=face, fill=colour, anchor=anchor)

    def hline(self, y, weight=1, x0=EDGE, x1=FAR, colour=INK):
        self.pen.line([(x0, y), (x1, y)], fill=colour, width=weight)

    def split_lines(self, string, face, width):
        """Greedy word wrap: pack as many words per line as fit."""
        lines = []
        current = ""
        for word in string.split():
            trial = (current + " " + word).strip()
            if self.pen.textlength(trial, font=face) <= width:
                current = trial
            else:
                if current:
                    lines.append(current)
                current = word
        if current:
            lines.append(current)
        return lines

    def paragraph(self, string, face, x, y, width, leading, colour=INK):
        """Draw a wrapped paragraph; return the y just below its last line."""
        for line in self.split_lines(string, face, width):
            self.pen.text((x, y), line, font=face, fill=colour)
            y += leading
        return y

    def save(self, path):
        self.image.save(path)


# --------------------------------------------------------------------------
# Small reusable drawings
# --------------------------------------------------------------------------
def explosion(pen, cx, cy, scale=1.0):
    """Orange fireball with grey smoke puffs above it."""
    flames = [
        (0, 0, 20, (255, 140, 0)),
        (-13, 7, 12, (255, 190, 0)),
        (13, 7, 12, (255, 190, 0)),
        (0, -13, 11, (255, 210, 60)),
        (-9, -6, 8, (255, 220, 90)),
        (10, -6, 8, (255, 220, 90)),
    ]
    for dx, dy, radius, colour in flames:
        pen.ellipse(
            [
                cx + dx * scale - radius * scale,
                cy + dy * scale - radius * scale,
                cx + dx * scale + radius * scale,
                cy + dy * scale + radius * scale,
            ],
            fill=colour,
        )
    smoke = [(-28, -34, 7), (-12, -42, 10), (4, -38, 8), (18, -46, 6)]
    for dx, dy, radius in smoke:
        pen.ellipse(
            [
                cx + dx * scale - radius * scale,
                cy + dy * scale - radius * scale,
                cx + dx * scale + radius * scale,
                cy + dy * scale + radius * scale,
            ],
            fill=(110, 110, 110),
        )


def horizontal_stripes(pen, x, y, width, stripe_height, colours):
    """Stack of horizontal bands, one rectangle per colour."""
    for i, colour in enumerate(colours):
        top = y + i * stripe_height
        pen.rectangle([x, top, x + width, top + stripe_height], fill=colour)


def five_point_star(pen, cx, cy, outer, inner, colour):
    points = []
    for i in range(10):
        radius = outer if i % 2 == 0 else inner
        angle = -math.pi / 2 + i * math.pi / 5
        points.append((cx + radius * math.cos(angle), cy + radius * math.sin(angle)))
    pen.polygon(points, fill=colour)


# --------------------------------------------------------------------------
# Sections
# --------------------------------------------------------------------------
def masthead(page):
    page.text((PAGE_W // 2, 18), "THE WORLD", serif_bold(84), anchor="ma")
    page.text(
        (PAGE_W // 2, 104),
        "The day's news in one page",
        serif_italic(19),
        colour=MUTED,
        anchor="ma",
    )
    page.hline(134, weight=3)
    page.hline(139, weight=1)
    page.text((EDGE, 146), "THURSDAY, 3 DECEMBER 2026", sans_bold(18), colour=KICKER_RED)
    page.text(
        (FAR, 146), "WORLD NEWS  •  ONE IMAGE", sans_bold(18), anchor="ra"
    )
    page.hline(172, weight=1)
    return 184


def kyiv_skyline(page, panel_x, panel_y, panel_w, panel_h):
    """Night skyline with lit windows, opera-house dome, flags, blast."""
    pen = page.pen
    pen.rectangle(
        [panel_x, panel_y, panel_x + panel_w, panel_y + panel_h], fill=DUSK
    )
    pen.rectangle(
        [panel_x, panel_y, panel_x + panel_w, panel_y + 26], fill=SKY_BAND
    )
    # Building silhouettes, each with a grid of lit windows.
    towers = [
        (0, 90, 52), (100, 60, 70), (170, 80, 46), (260, 55, 78),
        (325, 95, 58), (430, 70, 84), (510, 85, 50), (605, 60, 72),
        (675, 95, 56), (780, 70, 80), (860, 92, 48),
    ]
    for offset, width, height in towers:
        left = panel_x + offset
        top = panel_y + panel_h - height
        pen.rectangle([left, top, left + width, panel_y + panel_h], fill=NIGHT)
        row = top + 8
        while row < panel_y + panel_h - 6:
            col = left + 8
            while col < left + width - 6:
                pen.rectangle([col, row, col + 4, row + 5], fill=LIT_WINDOW)
                col += 16
            row += 14
    # Opera-house dome on the left.
    pen.pieslice(
        [panel_x + 120, panel_y + 54, panel_x + 180, panel_y + 102],
        180, 360, fill=(200, 190, 160),
    )
    pen.rectangle(
        [panel_x + 116, panel_y + 86, panel_x + 184, panel_y + panel_h],
        fill=(200, 190, 160),
    )
    # German flag on a pole beside the dome.
    pen.line(
        [(panel_x + 210, panel_y + 44), (panel_x + 210, panel_y + 96)],
        fill=(220, 220, 220), width=3,
    )
    horizontal_stripes(
        pen, panel_x + 210, panel_y + 44, 40, 8,
        [(0, 0, 0), (221, 0, 0), (255, 206, 0)],
    )
    page.text(
        (panel_x + 256, panel_y + 52), "GERMAN EMBASSY",
        sans_bold(13), colour=(255, 255, 255),
    )
    # Ukrainian flag on the right.
    horizontal_stripes(
        pen, panel_x + panel_w - 150, panel_y + 44, 54, 9,
        [(0, 91, 187), (255, 213, 0)],
    )
    page.text(
        (panel_x + panel_w - 90, panel_y + 50), "KYIV",
        sans_bold(13), colour=(255, 255, 255),
    )
    # Blast over the skyline with an arc of incoming drones.
    explosion(pen, panel_x + 620, panel_y + 62, 0.9)
    start_x, start_y = panel_x + 700, panel_y + 30
    end_x, end_y = panel_x + 620, panel_y + 62
    for step in range(12):
        t = step / 11
        px = start_x + (end_x - start_x) * t
        py = start_y + (end_y - start_y) * t - 22 * 4 * t * (1 - t)
        pen.ellipse([px - 2, py - 2, px + 2, py + 2], fill=(255, 90, 60))
    # Solid caption band across the bottom so the caption stays legible.
    pen.rectangle(
        [panel_x, panel_y + panel_h - 22, panel_x + panel_w, panel_y + panel_h],
        fill=NIGHT,
    )
    page.text(
        (panel_x + 14, panel_y + panel_h - 18),
        "DAY TWO OF STRIKES  •  KHARKIV BUS STATION HIT TOO",
        sans_bold(13), colour=(255, 255, 255),
    )


def lead_story(page, top):
    page.text((EDGE, top), "KYIV  —  UNDER FIRE AGAIN", sans_bold(19), colour=KICKER_RED)
    y = page.paragraph(
        "Russian drones hit Kyiv in daylight: German embassy damaged, 10 killed",
        serif_bold(42), EDGE, top + 24, FAR - EDGE, 48,
    )
    y += 2
    y = page.paragraph(
        "A rare daytime barrage of jet-powered drones and missiles strikes "
        "the capital a day after shrapnel hit the British ambassador's residence.",
        serif_italic(20), EDGE, y, FAR - EDGE, 26, colour=SOFT,
    )
    y += 6
    panel_h = 110
    kyiv_skyline(page, EDGE, y, FAR - EDGE, panel_h)
    y = y + panel_h + 8
    y = page.paragraph(
        "Ten people are killed and more than 50 wounded in Kyiv; six die at "
        "a bus station in Kharkiv. Moscow's daytime attack — about 35 "
        "jet-powered drones over the capital — comes as the U.S. warns the "
        "war could spread and Kyiv rations air-defence interceptors.",
        serif(18), EDGE, y, FAR - EDGE, 24,
    )
    y += 4
    page.hline(y, weight=1)
    return y + 8


def hormuz_panel(page, x, top):
    page.text((x, top), "THE GULF  —  HORMUZ", sans_bold(15), colour=KICKER_RED)
    y = page.paragraph(
        "Tanker hit leaving the Strait as oil tops $96",
        serif_bold(28), x, top + 22, COL_W, 32,
    )
    y += 4
    pen = page.pen
    panel_h = 74
    pen.rectangle([x, y, x + COL_W, y + panel_h], fill=SEA_BLUE)
    # Sandy shores: Iran top-left, Oman bottom-right.
    pen.polygon(
        [(x, y), (x + 200, y), (x + 170, y + 22), (x, y + 18)], fill=SAND
    )
    pen.polygon(
        [
            (x + COL_W, y + panel_h), (x + COL_W - 220, y + panel_h),
            (x + COL_W - 190, y + panel_h - 20), (x + COL_W, y + panel_h - 16),
        ],
        fill=SAND,
    )
    page.text((x + 12, y + 4), "IRAN", sans_bold(13), colour=(90, 60, 20))
    page.text(
        (x + COL_W - 12, y + panel_h - 20), "OMAN",
        sans_bold(13), colour=(90, 60, 20), anchor="ra",
    )
    # Tanker mid-channel: hull, stern castle, three containers.
    pen.rectangle([x + 150, y + 38, x + 330, y + 52], fill=(30, 30, 34))
    pen.rectangle([x + 330, y + 30, x + 348, y + 52], fill=(30, 30, 34))
    container_colours = [(200, 60, 40), (40, 120, 180), (220, 180, 40)]
    for i, colour in enumerate(container_colours):
        pen.rectangle(
            [x + 165 + i * 52, y + 24, x + 210 + i * 52, y + 38], fill=colour
        )
    explosion(pen, x + 398, y + 48, 0.5)
    page.text(
        (x + 12, y + panel_h - 22), "STRAIT OF HORMUZ",
        sans_bold(13), colour=(255, 255, 255),
    )
    page.text(
        (x + COL_W - 12, y + 6), "BRENT > $96",
        sans_bold(14), colour=(255, 220, 90), anchor="ra",
    )
    return page.paragraph(
        "An LNG carrier is hit by an unknown projectile as it leaves the "
        "Gulf; Iran says another tanker caught fire on a sea mine. "
        "Shipping attacks push oil up about 1%.",
        serif(17), x, y + panel_h + 6, COL_W, 22,
    )


def capitol_dome(pen, x, y):
    """Small grey Capitol dome: cupola, dome, drum, columns, base."""
    pen.rectangle([x + 226, y + 2, x + 238, y + 12], fill=DOME_GREY)
    pen.pieslice([x + 176, y + 8, x + 288, y + 52], 180, 360, fill=DOME_GREY)
    pen.rectangle([x + 176, y + 50, x + 288, y + 58], fill=DOME_GREY)
    col = x + 184
    while col < x + 288:
        pen.rectangle([col, y + 58, col + 8, y + 74], fill=COLUMN_GREY)
        col += 18
    pen.rectangle([x + 170, y + 72, x + 294, y + 74], fill=DOME_GREY)


def washington_panel(page, x, top):
    page.text((x, top), "WASHINGTON  —  THE FILES", sans_bold(15), colour=KICKER_RED)
    y = page.paragraph(
        "Epstein files bill clears Congress, goes to Trump",
        serif_bold(28), x, top + 22, COL_W, 32,
    )
    y += 4
    panel_h = 74
    page.pen.rectangle([x, y, x + COL_W, y + panel_h], fill=PANEL_BEIGE)
    capitol_dome(page.pen, x, y)
    page.text((x + 12, y + 6), "419–4", sans_bold(15), colour=KICKER_RED)
    page.text((x + 12, y + 26), "HOUSE", sans_bold(12), colour=MUTED)
    page.text(
        (x + COL_W - 12, y + 6), "SENATE: UNANIMOUS",
        sans_bold(13), anchor="ra",
    )
    page.text(
        (x + COL_W - 12, y + 26), "NOW ON TRUMP'S DESK",
        sans_bold(12), colour=MUTED, anchor="ra",
    )
    return page.paragraph(
        "The House votes 419–4 and the Senate agrees without a vote: "
        "survivors, state attorneys general and Congress may now sue the "
        "Justice Department for withheld Epstein files.",
        serif(17), x, y + panel_h + 6, COL_W, 22,
    )


def beijing_icon(pen, cx, cy):
    """China and North Korea flags side by side."""
    pen.rectangle([cx - 20, cy - 12, cx - 2, cy + 12], fill=(222, 41, 16))
    pen.text((cx - 17, cy - 11), "\u2605", font=sans_bold(13), fill=(255, 220, 0))
    pen.rectangle(
        [cx + 2, cy - 12, cx + 20, cy + 12],
        fill=(255, 255, 255), outline=(150, 150, 150),
    )
    pen.rectangle([cx + 2, cy - 4, cx + 20, cy + 4], fill=(0, 74, 173))
    pen.ellipse([cx + 8, cy - 5, cx + 14, cy + 5], fill=(237, 28, 36))


def obituary_icon(pen, cx, cy):
    """Gold film star with three rising chart bars beside it."""
    five_point_star(pen, cx - 10, cy, 11, 5, (220, 180, 40))
    for i, height in enumerate([7, 11, 15]):
        pen.rectangle(
            [cx + 4 + i * 6, cy + 11 - height, cx + 8 + i * 6, cy + 11],
            fill=SEA_BLUE,
        )


def short_item(page, x, y, kicker, headline, body, icon):
    text_x = x + 44
    top = y
    page.text((text_x, top), kicker, sans_bold(13), colour=KICKER_RED)
    y = page.paragraph(headline, sans_bold(19), text_x, top + 16, COL_W - 44, 23)
    icon(page.pen, x + 20, top + 26)
    return page.paragraph(body, serif(16), text_x, y + 2, COL_W - 44, 21)


def also_today(page, y):
    page.text((EDGE, y), "ALSO TODAY", sans_bold(15), colour=KICKER_RED)
    y = page.paragraph(
        "Spain's Feijoo vows to govern after the PP-Vox majority  ·  India "
        "approves expanding parliament to 816 seats, a third for women  ·  "
        "Pentagon confirms China tested an orbital weapon in October  ·  "
        "Chinese cuisine joins UNESCO's heritage list  ·  224 migrants die "
        "as a boat capsizes off Mauritania  ·  Storm floods Southern "
        "California  ·  Russian corn ship sinks in the Caspian, 15 missing",
        sans(15), EDGE + 118, y, FAR - EDGE - 118, 20, colour=SOFT,
    )
    y += 4
    page.hline(y, weight=1)
    page.text(
        (PAGE_W // 2, y + 5),
        "Compiled from the day's reporting  •  3 December 2026",
        sans(13), colour=MUTED, anchor="ma",
    )
    return y


def main():
    page = FrontPage()
    y = masthead(page)
    y = lead_story(page, y)
    left_end = hormuz_panel(page, EDGE, y)
    right_end = washington_panel(page, FAR - COL_W, y)
    y = max(left_end, right_end) + 6
    page.hline(y, weight=1)
    y += 8
    beijing_end = short_item(
        page, EDGE, y, "BEIJING",
        "Kim ends first state visit to China in 44 years",
        "After a second meeting with Xi, North Korea's leader heads home; "
        "KCNA calls boosting ties with China Pyongyang's top strategic task.",
        beijing_icon,
    )
    obit_end = short_item(
        page, FAR - COL_W, y, "OBITUARIES",
        "Buffett dies at 96; Michael Caine dies at 93",
        "The 'Oracle of Omaha' built Berkshire Hathaway over 80 years of "
        "investing; the British star of Alfie and The Italian Job dies at "
        "home in London.",
        obituary_icon,
    )
    y = max(beijing_end, obit_end) + 6
    page.hline(y, weight=1)
    y += 6
    y = also_today(page, y)
    out_path = Path(__file__).resolve().parent / "entry.png"
    page.save(out_path)
    print("saved entry.png; final y =", y)


if __name__ == "__main__":
    main()
