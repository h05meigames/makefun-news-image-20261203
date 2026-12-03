#!/usr/bin/env python3
"""Render the news-image-20261203 front page: a 1024x1024 newspaper page
summing up Thursday 3 December 2026, drawn with PIL (no network, no
randomness — the same script always writes the same bytes).

Verified by web search on 3 Dec 2026 (Reuters via devdiscourse, BBC via
sumi.news, CNN, The Times, Kyiv Independent via ww3live, Guardian live
blog, MacroShed, PrismaNews):
- Kyiv, 2 Dec: Russia fires a rare daytime barrage of drones and missiles
  at the Ukrainian capital — about 35 jet-powered drones at Kyiv alone —
  killing 10 people and wounding 50+. A fire near the Opera House damages
  the German embassy, a day after shrapnel hit the British ambassador's
  residence; a strike on a Kharkiv bus station kills 6. (First reported
  widely on 3 Dec in Asia-Pacific time zones; the German-embassy damage
  was confirmed on the evening of 2 Dec UTC.)
- Strait of Hormuz, 2 Dec: an LNG carrier is hit by an unknown projectile
  while leaving the Gulf through the Strait (UKMTO); Iran says a tanker
  caught fire after hitting a sea mine; Brent crude climbs past $96.
- Washington: the Epstein Files Transparency Act II passes the House 419-4
  on 1 Dec and the Senate by unanimous consent on 2 Dec (3 Dec in Asia);
  the bill lets survivors, state attorneys general and members of Congress
  sue the Justice Department for withheld Epstein files. It now goes to
  President Trump, who is expected to sign it.
- Beijing: Kim Jong Un ends his first state visit to China in 44 years
  after a second meeting with Xi Jinping; KCNA says boosting ties with
  China is Pyongyang's top strategic task.
- Obituaries: Warren Buffett, the "Oracle of Omaha", dies at 96
  (announced 1 Dec); British film star Michael Caine dies at 93
  (announced 2 Dec).
- Also today: Spain's Feijoo vows to govern after the PP-Vox majority;
  India's lower house approves expanding parliament from 543 to 816 seats
  with a third reserved for women; the Pentagon confirms China tested an
  orbital weapon in October; UNESCO lists Chinese cuisine as intangible
  heritage; 224 migrants die as a boat capsizes off Mauritania; a powerful
  storm floods Southern California; a cargo ship carrying Russian corn
  sinks off Iran's Caspian port of Anzali, 15 sailors missing; a Thai
  court clears Thaksin Shinawatra of lese-majeste charges.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 234)
INK = (17, 17, 17)
RED = (166, 25, 46)
BLUE = (28, 78, 122)
SAND = (217, 196, 143)
GRAY = (90, 90, 90)

F = "/usr/share/fonts/truetype/liberation/"
def font(name, size):
    return ImageFont.truetype(F + name, size)

SERIF_B = lambda s: font("LiberationSerif-Bold.ttf", s)
SERIF = lambda s: font("LiberationSerif-Regular.ttf", s)
SERIF_I = lambda s: font("LiberationSerif-Italic.ttf", s)
SANS_B = lambda s: font("LiberationSans-Bold.ttf", s)
SANS = lambda s: font("LiberationSans-Regular.ttf", s)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def wrap(text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def para(text, f, x, y, maxw, leading, fill=INK):
    for line in wrap(text, f, maxw):
        d.text((x, y), line, font=f, fill=fill)
        y += leading
    return y

def rule(x0, y, x1, w=2, fill=INK):
    d.line([(x0, y), (x1, y)], fill=fill, width=w)

def burst(cx, cy, s=1.0):
    for (dx, dy, rr, c) in [(0, 0, 20, (255, 140, 0)), (-13, 7, 12, (255, 190, 0)),
                            (13, 7, 12, (255, 190, 0)), (0, -13, 11, (255, 210, 60)),
                            (-9, -6, 8, (255, 220, 90)), (10, -6, 8, (255, 220, 90))]:
        d.ellipse([cx + dx * s - rr * s, cy + dy * s - rr * s,
                   cx + dx * s + rr * s, cy + dy * s + rr * s], fill=c)
    for (dx, dy, r) in [(-28, -34, 7), (-12, -42, 10), (4, -38, 8), (18, -46, 6)]:
        d.ellipse([cx + dx * s - r * s, cy + dy * s - r * s,
                   cx + dx * s + r * s, cy + dy * s + r * s], fill=(110, 110, 110))

MX = 36
RX = W - MX

# ---------- masthead ----------
d.text((W // 2, 18), "THE WORLD", font=SERIF_B(84), fill=INK, anchor="ma")
d.text((W // 2, 104), "The day's news in one page", font=SERIF_I(19), fill=GRAY, anchor="ma")
rule(MX, 134, RX, 3)
rule(MX, 139, RX, 1)
d.text((MX, 146), "THURSDAY, 3 DECEMBER 2026", font=SANS_B(18), fill=RED)
d.text((RX, 146), "WORLD NEWS  •  ONE IMAGE", font=SANS_B(18), fill=INK, anchor="ra")
rule(MX, 172, RX, 1)

# ---------- lead story: Kyiv ----------
y = 184
d.text((MX, y), "KYIV  —  UNDER FIRE AGAIN", font=SANS_B(19), fill=RED)
y = 208
y = para("Russian drones hit Kyiv in daylight: German embassy damaged, 10 killed",
         SERIF_B(42), MX, y, RX - MX, 48)
y += 2
y = para("A rare daytime barrage of jet-powered drones and missiles strikes the "
         "capital a day after shrapnel hit the British ambassador's residence.",
         SERIF_I(20), MX, y, RX - MX, 26, fill=(60, 60, 60))
y += 6
PX, PY, PW, PH = MX, y, RX - MX, 110
d.rectangle([PX, PY, PX + PW, PY + PH], fill=(38, 52, 84))
# dusk sky band + skyline silhouettes
d.rectangle([PX, PY, PX + PW, PY + 26], fill=(64, 74, 110))
for (bx, bw, bh) in [(0, 90, 52), (100, 60, 70), (170, 80, 46), (260, 55, 78),
                     (325, 95, 58), (430, 70, 84), (510, 85, 50), (605, 60, 72),
                     (675, 95, 56), (780, 70, 80), (860, 92, 48)]:
    d.rectangle([PX + bx, PY + PH - bh, PX + bx + bw, PY + PH], fill=(16, 22, 40))
    for wy in range(PY + PH - bh + 8, PY + PH - 6, 14):
        for wx in range(PX + bx + 8, PX + bx + bw - 6, 16):
            d.rectangle([wx, wy, wx + 4, wy + 5], fill=(255, 200, 90))
# opera house dome (left) + embassy marker
d.pieslice([PX + 120, PY + 54, PX + 180, PY + 102], 180, 360, fill=(200, 190, 160))
d.rectangle([PX + 116, PY + 86, PX + 184, PY + PH], fill=(200, 190, 160))
# German flag on a pole by the opera house
d.line([(PX + 210, PY + 44), (PX + 210, PY + 96)], fill=(220, 220, 220), width=3)
for i, c in enumerate([(0, 0, 0), (221, 0, 0), (255, 206, 0)]):
    d.rectangle([PX + 210, PY + 44 + i * 8, PX + 250, PY + 52 + i * 8], fill=c)
d.text((PX + 256, PY + 52), "GERMAN EMBASSY", font=SANS_B(13), fill=(255, 255, 255))
# Ukrainian flag (right)
for i, c in enumerate([(0, 91, 187), (255, 213, 0)]):
    d.rectangle([PX + PW - 150, PY + 44 + i * 9, PX + PW - 96, PY + 53 + i * 9], fill=c)
d.text((PX + PW - 90, PY + 50), "KYIV", font=SANS_B(13), fill=(255, 255, 255))
# explosion over the skyline (centre-right) + drone dots arcing in
burst(PX + 620, PY + 62, 0.9)
for i in range(12):
    t = i / 11
    x = PX + 700 + (PX + 620 - (PX + 700)) * t
    yy = PY + 30 + (PY + 62 - (PY + 30)) * t - 22 * 4 * t * (1 - t)
    d.ellipse([x - 2, yy - 2, x + 2, yy + 2], fill=(255, 90, 60))
# caption band across the panel bottom so the caption stays legible
d.rectangle([PX, PY + PH - 22, PX + PW, PY + PH], fill=(16, 22, 40))
d.text((PX + 14, PY + PH - 18), "DAY TWO OF STRIKES  •  KHARKIV BUS STATION HIT TOO",
       font=SANS_B(13), fill=(255, 255, 255))
y = PY + PH + 8
y = para("Ten people are killed and more than 50 wounded in Kyiv; six die at a "
         "bus station in Kharkiv. Moscow's daytime attack — about 35 "
         "jet-powered drones over the capital — comes as the U.S. warns the "
         "war could spread and Kyiv rations air-defence interceptors.",
         SERIF(18), MX, y, RX - MX, 24)
y += 4
rule(MX, y, RX, 1)
y += 8

# ---------- row 2: two columns ----------
COLW = 464
CY = y
# left: Hormuz
x = MX
d.text((x, CY), "THE GULF  —  HORMUZ", font=SANS_B(15), fill=RED)
yy = para("Tanker hit leaving the Strait as oil tops $96", SERIF_B(28),
          x, CY + 22, COLW, 32)
yy += 4
FX, FY, FW, FH = x, yy, COLW, 74
d.rectangle([FX, FY, FX + FW, FY + FH], fill=(28, 78, 122))
d.polygon([(FX, FY), (FX + 200, FY), (FX + 170, FY + 22), (FX, FY + 18)], fill=SAND)
d.polygon([(FX + FW, FY + FH), (FX + FW - 220, FY + FH),
           (FX + FW - 190, FY + FH - 20), (FX + FW, FY + FH - 16)], fill=SAND)
d.text((FX + 12, FY + 4), "IRAN", font=SANS_B(13), fill=(90, 60, 20))
d.text((FX + FW - 12, FY + FH - 20), "OMAN", font=SANS_B(13), fill=(90, 60, 20), anchor="ra")
# tanker: hull + containers, mid-channel
d.rectangle([FX + 150, FY + 38, FX + 330, FY + 52], fill=(30, 30, 34))
d.rectangle([FX + 330, FY + 30, FX + 348, FY + 52], fill=(30, 30, 34))
for i, c in enumerate([(200, 60, 40), (40, 120, 180), (220, 180, 40)]):
    d.rectangle([FX + 165 + i * 52, FY + 24, FX + 210 + i * 52, FY + 38], fill=c)
burst(FX + 398, FY + 48, 0.5)
d.text((FX + 12, FY + FH - 22), "STRAIT OF HORMUZ", font=SANS_B(13), fill=(255, 255, 255))
d.text((FX + FW - 12, FY + 6), "BRENT > $96", font=SANS_B(14), fill=(255, 220, 90), anchor="ra")
yy = FY + FH + 6
y_left = para("An LNG carrier is hit by an unknown projectile as it leaves the "
              "Gulf; Iran says another tanker caught fire on a sea mine. "
              "Shipping attacks push oil up about 1%.", SERIF(17), x, yy, COLW, 22)
# right: Washington / Epstein
x = RX - COLW
d.text((x, CY), "WASHINGTON  —  THE FILES", font=SANS_B(15), fill=RED)
yy = para("Epstein files bill clears Congress, goes to Trump", SERIF_B(28),
          x, CY + 22, COLW, 32)
yy += 4
BX, BY, BW, BH = x, yy, COLW, 74
d.rectangle([BX, BY, BX + BW, BY + BH], fill=(232, 226, 208))
# capitol dome: dome + drum + columns + base
d.pieslice([BX + 176, BY + 8, BX + 288, BY + 52], 180, 360, fill=(120, 120, 128))
d.rectangle([BX + 226, BY + 2, BX + 238, BY + 12], fill=(120, 120, 128))
d.rectangle([BX + 176, BY + 50, BX + 288, BY + 58], fill=(120, 120, 128))
for cx in range(BX + 184, BX + 288, 18):
    d.rectangle([cx, BY + 58, cx + 8, BY + 74], fill=(150, 150, 158))
d.rectangle([BX + 170, BY + 72, BX + 294, BY + 74], fill=(120, 120, 128))
d.text((BX + 12, BY + 6), "419–4", font=SANS_B(15), fill=RED)
d.text((BX + 12, BY + 26), "HOUSE", font=SANS_B(12), fill=GRAY)
d.text((BX + BW - 12, BY + 6), "SENATE: UNANIMOUS", font=SANS_B(13), fill=INK, anchor="ra")
d.text((BX + BW - 12, BY + 26), "NOW ON TRUMP'S DESK", font=SANS_B(12), fill=GRAY, anchor="ra")
yy = BY + BH + 6
y_right = para("The House votes 419–4 and the Senate agrees without a vote: "
               "survivors, state attorneys general and Congress may now sue "
               "the Justice Department for withheld Epstein files.",
               SERIF(17), x, yy, COLW, 22)
y = max(y_left, y_right) + 6
rule(MX, y, RX, 1)
y += 8

# ---------- row 3: two short items ----------
def icon_flags(cx, cy):
    # China flag + North Korea flag side by side
    d.rectangle([cx - 20, cy - 12, cx - 2, cy + 12], fill=(222, 41, 16))
    d.text((cx - 17, cy - 11), "\u2605", font=SANS_B(13), fill=(255, 220, 0))
    d.rectangle([cx + 2, cy - 12, cx + 20, cy + 12], fill=(255, 255, 255), outline=(150, 150, 150))
    d.rectangle([cx + 2, cy - 4, cx + 20, cy + 4], fill=(0, 74, 173))
    d.ellipse([cx + 8, cy - 5, cx + 14, cy + 5], fill=(237, 28, 36))

def icon_star(cx, cy):
    # film star + chart bars: two obituaries in one icon, kept left of x+44
    pts = []
    import math as _m
    for i in range(10):
        r = 11 if i % 2 == 0 else 5
        a = -_m.pi / 2 + i * _m.pi / 5
        pts.append((cx - 10 + r * _m.cos(a), cy + r * _m.sin(a)))
    d.polygon(pts, fill=(220, 180, 40))
    for i, h in enumerate([7, 11, 15]):
        d.rectangle([cx + 4 + i * 6, cy + 11 - h, cx + 8 + i * 6, cy + 11], fill=(28, 78, 122))

def short_item(x, kicker, head, body, icon):
    d.text((x + 44, y), kicker, font=SANS_B(13), fill=RED)
    yy = para(head, SANS_B(19), x + 44, y + 16, COLW - 44, 23)
    icon(x + 20, y + 26)
    return para(body, SERIF(16), x + 44, yy + 2, COLW - 44, 21)

y2 = short_item(MX, "BEIJING", "Kim ends first state visit to China in 44 years",
                "After a second meeting with Xi, North Korea's leader heads "
                "home; KCNA calls boosting ties with China Pyongyang's top "
                "strategic task.", icon_flags)
y3 = short_item(RX - COLW, "OBITUARIES", "Buffett dies at 96; Michael Caine dies at 93",
                "The 'Oracle of Omaha' built Berkshire Hathaway over 80 years "
                "of investing; the British star of Alfie and The Italian Job "
                "dies at home in London.", icon_star)
y = max(y2, y3) + 6
rule(MX, y, RX, 1)
y += 6
# ---------- also today strip ----------
d.text((MX, y), "ALSO TODAY", font=SANS_B(15), fill=RED)
y = para("Spain's Feijoo vows to govern after the PP-Vox majority  ·  India "
         "approves expanding parliament to 816 seats, a third for women  ·  "
         "Pentagon confirms China tested an orbital weapon in October  ·  "
         "Chinese cuisine joins UNESCO's heritage list  ·  224 migrants die "
         "as a boat capsizes off Mauritania  ·  Storm floods Southern "
         "California  ·  Russian corn ship sinks in the Caspian, 15 missing",
         SANS(15), MX + 118, y, RX - MX - 118, 20, fill=(60, 60, 60))
y += 4
rule(MX, y, RX, 1)
d.text((W // 2, y + 5), "Compiled from the day's reporting  •  3 December 2026",
       font=SANS(13), fill=GRAY, anchor="ma")

img.save("entry.png")
print("saved; final y =", y)
