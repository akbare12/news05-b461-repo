#!/usr/bin/env python3
"""Render the Saturday 5 December 2026 front page (1024x1024)."""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
CREAM = (244, 236, 217)
INK = (24, 28, 38)
NAVY = (18, 32, 58)
RED = (178, 34, 44)
GOLD = (214, 164, 65)
TEAL = (18, 110, 108)
PAPER = (252, 249, 240)
GREY = (96, 100, 110)
GREEN = (28, 128, 74)
AMBER = (176, 106, 18)
PURPLE = (104, 62, 150)
SERIF = "/usr/share/fonts/truetype/noto/NotoSerifDisplay-Black.ttf"
SERIFB = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
MONOB = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, xy, text, fnt, fill, width, leading, max_lines=9):
    x, y = xy
    for line in wrap(draw, text, fnt, width)[:max_lines]:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def pill(draw, x, y, label):
    color = {"CONFIRMED": GREEN, "REPORTED": AMBER, "CLAIM": PURPLE}[label]
    fnt = font(SANSB, 10)
    w = int(draw.textlength(label, font=fnt)) + 12
    draw.rounded_rectangle([x, y, x + w, y + 16], 8, fill=color)
    draw.text((x + 6, y + 2), label, font=fnt, fill=(255, 255, 255))
    return x + w


def num_badge(draw, x, y, number, fill=RED):
    draw.ellipse([x, y, x + 30, y + 30], fill=fill, outline=(255, 255, 255), width=2)
    fnt = font(SANSB, 15)
    label = str(number)
    tw = draw.textlength(label, font=fnt)
    draw.text((x + 15 - tw / 2, y + 6), label, font=fnt, fill=(255, 255, 255))


def kicker(draw, x, y, text, fill=RED):
    draw.text((x, y), text, font=font(SANSB, 11), fill=fill)


def scene(draw, box, kind, sky, ground):
    ox, oy, ox1, oy1 = box
    base = draw._image
    sub = Image.new("RGB", (ox1 - ox, oy1 - oy), sky)
    draw = ImageDraw.Draw(sub)
    box = (0, 0, ox1 - ox, oy1 - oy)
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    draw.rectangle(box, fill=sky)
    draw.rectangle([x0, y1 - h // 4, x1, y1], fill=ground)
    cx, cy = x0 + w // 2, y0 + h // 2
    sun = (250, 205, 80)
    if kind == "ballot":
        draw.ellipse([cx - 52, cy - 42, cx + 52, cy + 62], fill=(238, 238, 232), outline=INK, width=3)
        draw.rectangle([cx - 34, cy - 8, cx + 34, cy + 2], fill=INK)
        for i, c in enumerate([RED, TEAL, GOLD, NAVY, GREEN]):
            px = x0 + 26 + i * (w - 52) // 4
            draw.ellipse([px - 11, y0 + 14, px + 11, y0 + 36], fill=c, outline=(255, 255, 255), width=2)
        draw.line([cx + 58, y0 + 18, cx + 18, cy - 12], fill=INK, width=5)
        draw.ellipse([cx + 52, y0 + 10, cx + 76, y0 + 34], fill=RED)
    elif kind == "barrage":
        draw.rectangle(box, fill=(26, 30, 52))
        for i in range(7):
            px = x0 + 22 + i * (w - 44) // 6
            py = y0 + 16 + (i * 23) % max(20, h // 3)
            draw.line([px, py, px + 34, py + 30], fill=(255, 176, 66), width=3)
            draw.ellipse([px - 4, py - 4, px + 4, py + 4], fill=(255, 230, 150))
        for i in range(6):
            bx = x0 + 14 + i * (w - 28) // 6
            bh = 26 + (i * 17) % 34
            draw.rectangle([bx, y1 - bh, bx + 34, y1], fill=(52, 62, 92))
            for wy in range(y1 - bh + 8, y1 - 8, 12):
                draw.rectangle([bx + 7, wy, bx + 13, wy + 6], fill=GOLD)
                draw.rectangle([bx + 20, wy, bx + 26, wy + 6], fill=(190, 220, 255))
    elif kind == "clock":
        draw.rectangle([x0 + 18, y0 + 16, x1 - 18, y1 - 12], fill=(210, 202, 188), outline=INK, width=2)
        for i in range(6):
            px = x0 + 34 + i * (w - 68) // 5
            draw.line([px, y0 + 18, px, y1 - 14], fill=(120, 116, 108), width=4)
        draw.ellipse([cx - 38, cy - 38, cx + 38, cy + 38], fill=PAPER, outline=INK, width=4)
        draw.line([cx, cy, cx, cy - 28], fill=RED, width=5)
        draw.line([cx, cy, cx + 20, cy + 8], fill=INK, width=5)
        draw.rectangle([cx - 34, y1 - 28, cx + 34, y1 - 8], fill=PAPER)
        draw.text((cx - 28, y1 - 26), "1pm CST", font=font(MONOB, 15), fill=RED)
    elif kind == "tunnel":
        draw.rectangle(box, fill=(58, 54, 60))
        draw.pieslice([cx - 92, y0 + 8, cx + 92, y1 + 66], 180, 360, fill=(16, 14, 18))
        draw.rectangle([cx - 92, cy + 4, cx + 92, y1], fill=(16, 14, 18))
        draw.rectangle([cx - 44, y1 - 42, cx + 30, y1 - 14], fill=(200, 70, 40))
        draw.rectangle([cx + 30, y1 - 36, cx + 58, y1 - 14], fill=(150, 52, 34))
        for i in range(5):
            fx = cx - 38 + i * 20
            draw.polygon([(fx, y1 - 40), (fx + 9, y1 - 72 - (i % 3) * 10), (fx + 18, y1 - 40)], fill=(255, 140, 40))
            draw.polygon([(fx + 4, y1 - 40), (fx + 9, y1 - 58), (fx + 14, y1 - 40)], fill=(255, 214, 90))
    elif kind == "shield":
        draw.ellipse([cx - 16, y0 + 10, cx + 16, y0 + 42], fill=sun)
        draw.polygon([(cx - 70, y0 + 22), (cx - 8, cy + 16), (cx - 26, cy + 28)], fill=RED)
        draw.arc([cx - 78, cy - 26, cx + 78, cy + 92], 200, 340, fill=TEAL, width=9)
        draw.arc([cx - 56, cy - 8, cx + 56, cy + 76], 200, 340, fill=GOLD, width=6)
        for i in range(5):
            bx = x0 + 20 + i * (w - 40) // 5
            draw.rectangle([bx, y1 - 34 - (i % 3) * 10, bx + 30, y1], fill=(224, 210, 182))
    elif kind == "jet":
        draw.rectangle([x0, y1 - h // 3, x1, y1], fill=(38, 104, 150))
        for i in range(6):
            wx = x0 + 12 + i * w // 6
            draw.arc([wx, y1 - 26, wx + 34, y1 - 4], 180, 360, fill=(190, 225, 250), width=3)
        draw.polygon([(cx - 86, cy - 6), (cx + 70, cy - 22), (cx + 92, cy - 10), (cx + 30, cy + 8), (cx + 52, cy + 30), (cx + 8, cy + 14), (cx - 60, cy + 16)], fill=(92, 104, 122), outline=INK)
        draw.ellipse([cx + 34, cy - 20, cx + 66, cy - 6], fill=(170, 220, 250))
        draw.arc([cx - 24, y0 + 8, cx + 34, y0 + 52], 0, 180, fill=RED, width=4)
        draw.line([cx + 5, y0 + 30, cx + 5, cy - 18], fill=INK, width=2)
        draw.rectangle([x1 - 72, y1 - 30, x1 - 22, y1 - 16], fill=GOLD, outline=INK, width=2)
    elif kind == "mine":
        draw.polygon([(x0 + 8, y1), (cx - 30, y0 + 18), (cx + 56, y1)], fill=(128, 96, 70))
        draw.polygon([(cx + 10, y1), (x1 - 34, y0 + 34), (x1 - 6, y1)], fill=(104, 78, 58))
        draw.rectangle([cx - 30, y1 - 46, cx + 26, y1], fill=(30, 26, 24))
        draw.line([cx - 58, y1 - 6, cx + 70, y1 - 6], fill=INK, width=3)
        for i in range(6):
            px = cx - 50 + i * 22
            draw.line([px, y1 - 12, px, y1], fill=INK, width=3)
        draw.ellipse([x0 + 22, y0 + 14, x0 + 58, y0 + 50], fill=sun)
    elif kind == "coin":
        draw.rectangle(box, fill=(24, 28, 44))
        pts = [(x0 + 16, y0 + 24), (x0 + w // 3, y0 + 40), (x0 + w // 2, y0 + 34), (x1 - 58, y1 - 30)]
        draw.line(pts, fill=RED, width=5)
        for px, py in pts:
            draw.ellipse([px - 5, py - 5, px + 5, py + 5], fill=(255, 255, 255))
        r = min(34, h // 2 - 3)
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=GOLD, outline=(150, 104, 20), width=4)
        draw.text((cx - 9, cy - 16), "B", font=font(SERIFB, 36), fill=(110, 74, 10))
        draw.line([cx, cy - r + 4, cx, cy + r - 4], fill=(110, 74, 10), width=3)
    elif kind == "power":
        draw.rectangle(box, fill=(36, 42, 66))
        for px in (x0 + w // 4, cx, x1 - w // 4):
            draw.line([px, y1, px, y0 + 22], fill=(190, 198, 214), width=4)
            draw.line([px - 26, y0 + 34, px + 26, y0 + 34], fill=(190, 198, 214), width=4)
            draw.line([px - 26, y0 + 34, px, y1], fill=(120, 130, 152), width=2)
            draw.line([px + 26, y0 + 34, px, y1], fill=(120, 130, 152), width=2)
        draw.line([x0 + 8, y0 + 30, x1 - 8, y0 + 44], fill=GOLD, width=2)
        draw.polygon([(cx + 44, y0 + 12), (cx + 30, cy + 8), (cx + 44, cy + 8), (cx + 34, cy + 34), (cx + 58, cy - 2), (cx + 46, cy - 2)], fill=(255, 214, 70))
    elif kind == "forum":
        draw.polygon([(x0 + 18, y0 + 30), (cx, y0 + 10), (x1 - 18, y0 + 30)], fill=(226, 214, 190), outline=INK)
        for i in range(5):
            px = x0 + 30 + i * (w - 60) // 4
            draw.rectangle([px - 7, y0 + 34, px + 7, y1 - 18], fill=PAPER, outline=(150, 140, 120), width=2)
        draw.rectangle([x0 + 16, y1 - 18, x1 - 16, y1 - 8], fill=(200, 186, 158))
        draw.ellipse([cx - 13, cy - 6, cx + 13, cy + 20], fill=TEAL)
    elif kind == "tanker":
        draw.rectangle([x0, y1 - h // 3, x1, y1], fill=(30, 88, 132))
        draw.polygon([(x0 + 22, y1 - 34), (x1 - 30, y1 - 34), (x1 - 52, y1 - 12), (x0 + 44, y1 - 12)], fill=(70, 76, 90))
        draw.rectangle([x0 + 44, y1 - 52, x1 - 76, y1 - 34], fill=(150, 60, 44))
        draw.rectangle([x1 - 70, y1 - 66, x1 - 42, y1 - 34], fill=PAPER, outline=INK, width=2)
        for i in range(4):
            fx = cx - 36 + i * 24
            draw.polygon([(fx, y1 - 52), (fx + 10, y1 - 84 - (i % 2) * 12), (fx + 20, y1 - 52)], fill=(255, 132, 36))
        draw.ellipse([cx - 8, y0 + 8, cx + 44, y0 + 34], fill=(90, 90, 96))
    elif kind == "blast":
        draw.rectangle(box, fill=(52, 58, 74))
        draw.ellipse([cx - 46, cy - 40, cx + 46, cy + 34], fill=(255, 150, 52))
        draw.ellipse([cx - 28, cy - 52, cx + 28, cy + 6], fill=(255, 205, 92))
        for i in range(8):
            import math
            ang = i * 3.14159 / 4
            draw.line([cx + 44 * math.cos(ang), cy + 36 * math.sin(ang), cx + 72 * math.cos(ang), cy + 58 * math.sin(ang)], fill=GOLD, width=4)
        draw.rectangle([x0 + 18, y1 - 30, x0 + 74, y1], fill=(96, 104, 122))
        draw.rectangle([x1 - 78, y1 - 38, x1 - 20, y1], fill=(96, 104, 122))
        draw.text((x1 - 66, y0 + 12), "rad: normal", font=font(SANSB, 12), fill=(170, 240, 190))
    elif kind == "dam":
        draw.rectangle([x0, y1 - h // 2, x1, y1], fill=(44, 112, 158))
        draw.polygon([(x0 + 20, y1 - 8), (cx - 18, y0 + 20), (cx + 66, y0 + 20), (x1 - 24, y1 - 8)], fill=(168, 170, 176), outline=INK)
        for i in range(4):
            px = cx - 4 + i * 18
            draw.line([px, y0 + 24, px - 10, y1 - 14], fill=(120, 124, 132), width=3)
        draw.line([cx + 18, y0 + 18, cx + 34, cy], fill=RED, width=4)
        draw.line([cx + 34, cy, cx + 20, y1 - 20], fill=RED, width=4)
        for i in range(5):
            wx = x0 + 14 + i * w // 5
            draw.arc([wx, y1 - 24, wx + 32, y1 - 4], 180, 360, fill=(200, 232, 252), width=3)
    else:
        draw.ellipse([cx - 34, cy - 34, cx + 34, cy + 34], fill=sun, outline=INK, width=3)
    base.paste(sub, (ox, oy))


HEROES = [
    (1, "AFRICA · ELECTION", "Gambia votes as Barrow seeks a third term",
     "1.15M voters, marbles, 7 candidates. WHY: a third-term test by marble.",
     "CONFIRMED", "ballot", (150, 196, 222), (86, 140, 84)),
    (2, "EUROPE · WAR", "Russian barrage hits Kyiv and Kaniv overnight",
     "123 drones, 25 cruise missiles; 4 killed. WHY: air defence stretched.",
     "CONFIRMED", "barrage", (26, 30, 52), (40, 46, 72)),
    (3, "AMERICAS · MILITARY", "Fort Hood firing squad set for 1pm CST",
     "Hasan scheduled; first US military execution since 1961. Not yet carried out.",
     "CONFIRMED", "clock", (196, 188, 172), (150, 140, 120)),
]

CARDS = [
    (4, "ASIA · DISASTER", "Fujian tunnel truck fire kills 26", "CONFIRMED", "tunnel", (58, 54, 60), (40, 38, 42)),
    (5, "MIDDLE EAST · MISSILES", "Houthi missile downed over Riyadh, 3rd night", "REPORTED", "shield", (238, 214, 170), (214, 186, 140)),
    (6, "MIDDLE EAST · AIR", "US F-16 down near Hormuz; pilot rescued", "CLAIM", "jet", (168, 212, 240), (38, 104, 150)),
    (7, "ASIA · MINE ATTACK", "Reko Diq: 5 killed, ~24-30 hostages", "REPORTED", "mine", (238, 206, 160), (150, 116, 82)),
    (8, "MARKETS · CRYPTO", "Bitcoin below $50k, ~$41-45k intraday", "REPORTED", "coin", (24, 28, 44), (24, 28, 44)),
    (9, "EUROPE · POWER", "Ukraine all-day power cuts after grid strikes", "CONFIRMED", "power", (36, 42, 66), (30, 34, 52)),
    (10, "MIDDLE EAST · DIPLOMACY", "Doha Forum opens amid Iran/US stalemate", "REPORTED", "forum", (206, 226, 238), (190, 176, 148)),
    (11, "MIDDLE EAST · SHIPPING", "Tankers hit and on fire off Fujairah", "REPORTED", "tanker", (176, 216, 240), (30, 88, 132)),
    (12, "EUROPE · EXPLOSION", "Sarov explosion: 5 dead, radiation normal", "REPORTED", "blast", (52, 58, 74), (44, 48, 62)),
    (13, "EUROPE · DAM", "Kaniv dam hit claim; traffic closed", "CLAIM", "dam", (170, 214, 238), (44, 112, 158)),
]

ALSO = [
    (14, "Gambia marbles decide it", "CONFIRMED"),
    (15, "7 candidates, 1.15M voters", "CONFIRMED"),
    (16, "Farasan pier hit, limited damage", "REPORTED"),
    (17, "Fort Hood 2009 attack killed 13", "CONFIRMED"),
    (18, "First since 1961 — scheduled only", "CONFIRMED"),
    (19, "F-16 cause disputed: rival claims", "CLAIM"),
    (20, "Kyiv: 25 cruise missiles counted", "CONFIRMED"),
    (21, "Kyiv: 123 drones counted", "CONFIRMED"),
    (22, "Reko Diq: 950+ people secured", "REPORTED"),
    (23, "Hostages include foreigners", "REPORTED"),
    (24, "Quantum/AI fears hit Bitcoin", "REPORTED"),
    (25, "Waltz named WH press secretary", "REPORTED"),
    (26, "Hezbollah: Qassem protest push", "REPORTED"),
    (27, "Artex hack claim; China denies", "CLAIM"),
    (28, "Grid strikes force all-day cuts", "CONFIRMED"),
    (29, "Araghchi at Doha Forum", "REPORTED"),
    (30, "Fujairah, near Hormuz strait", "REPORTED"),
    (31, "Sarov radiation reported normal", "REPORTED"),
]

KPIS = [
    ("1.15M", "Gambia voters"),
    ("4", "Kyiv/Kaniv killed"),
    ("123", "drones overnight"),
    ("26", "Fujian fire dead"),
    ("5+~30", "Reko killed/hostages"),
    ("1961", "Fort Hood first since"),
    ("3rd", "night over Riyadh"),
]

# pin positions on the map panel, as fractions of panel width/height
PINS = {
    1: (0.455, 0.50), 2: (0.545, 0.27), 3: (0.16, 0.40), 4: (0.82, 0.42),
    5: (0.57, 0.55), 6: (0.665, 0.52), 7: (0.71, 0.43), 8: (0.35, 0.66),
    9: (0.525, 0.35), 10: (0.615, 0.46), 11: (0.655, 0.58), 12: (0.605, 0.24),
    13: (0.57, 0.36),
}

CONTINENTS = [
    [(0.03, 0.30), (0.10, 0.16), (0.24, 0.12), (0.31, 0.24), (0.27, 0.40), (0.20, 0.48), (0.13, 0.44), (0.07, 0.40)],
    [(0.20, 0.52), (0.28, 0.52), (0.31, 0.66), (0.26, 0.86), (0.22, 0.78), (0.19, 0.62)],
    [(0.44, 0.24), (0.52, 0.16), (0.58, 0.22), (0.56, 0.34), (0.48, 0.36), (0.44, 0.32)],
    [(0.45, 0.40), (0.55, 0.38), (0.60, 0.50), (0.56, 0.72), (0.50, 0.76), (0.45, 0.58)],
    [(0.57, 0.18), (0.76, 0.12), (0.90, 0.20), (0.88, 0.38), (0.78, 0.50), (0.70, 0.44), (0.62, 0.50), (0.58, 0.34)],
    [(0.80, 0.62), (0.92, 0.60), (0.94, 0.74), (0.84, 0.78), (0.79, 0.70)],
]


def draw_map(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(196, 222, 238), outline=INK, width=2)
    for poly in CONTINENTS:
        pts = [(x0 + fx * (x1 - x0), y0 + fy * (y1 - y0)) for fx, fy in poly]
        draw.polygon(pts, fill=(150, 178, 128), outline=(96, 124, 84))
    draw.text((x0 + 10, y0 + 7), "WHERE IT HAPPENED · pins = story numbers",
              font=font(SANSB, 12), fill=NAVY)
    for number, (fx, fy) in PINS.items():
        px, py = x0 + fx * (x1 - x0), y0 + fy * (y1 - y0)
        draw.ellipse([px - 11, py - 11, px + 11, py + 11], fill=RED, outline=(255, 255, 255), width=2)
        fnt = font(SANSB, 11)
        label = str(number)
        draw.text((px - draw.textlength(label, font=fnt) / 2, py - 7), label, font=fnt, fill=(255, 255, 255))


def render(path="entry.png"):
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    # masthead: dark band, red side rule, giant serif date
    d.rectangle([0, 0, W, 116], fill=NAVY)
    d.rectangle([0, 0, 14, 116], fill=RED)
    d.text((30, 10), "THE WORLD TODAY", font=font(SANSB, 17), fill=GOLD)
    d.text((742, 12), "31 STORIES · 13 PICTURED", font=font(SANSB, 14), fill=(220, 228, 245))
    d.text((28, 34), "Saturday 5 December 2026", font=font(SERIF, 58), fill=(255, 255, 255))
    d.rectangle([0, 116, W, 140], fill=RED)
    d.text((16, 120), "GAMBIA VOTES  ·  KYIV BARRAGE  ·  FORT HOOD SCHEDULED  ·  FUJIAN FIRE  ·  BITCOIN BELOW $50K",
           font=font(SANSB, 15), fill=(255, 255, 255))
    # KPI strip
    d.rectangle([0, 140, W, 198], fill=PAPER)
    cell = W // 7
    for i, (value, label) in enumerate(KPIS):
        x = i * cell
        if i:
            d.line([x, 148, x, 190], fill=(214, 206, 188), width=2)
        d.text((x + 10, 146), value, font=font(SERIFB, 27), fill=NAVY)
        text_block(d, (x + 10, 178), label, font(SANS, 11), GREY, cell - 16, 12, 1)
    d.line([0, 198, W, 198], fill=INK, width=3)
    # heroes: middle card dark for luminance contrast
    hero_w = [328, 336, 328]
    x = 8
    for idx, (number, kick, head, deck, status, kind, sky, ground) in enumerate(HEROES):
        dark = idx == 1
        bg = (30, 36, 56) if dark else PAPER
        fg = (246, 244, 238) if dark else INK
        d.rectangle([x, 206, x + hero_w[idx], 428], fill=bg, outline=INK, width=2)
        scene(d, [x + 4, 210, x + hero_w[idx] - 4, 300], kind, sky, ground)
        num_badge(d, x + 10, 214, number)
        kicker(d, x + 12, 306, kick, GOLD if dark else RED)
        y = text_block(d, (x + 12, 322), head, font(SERIFB, 21), fg, hero_w[idx] - 24, 24, 2)
        y = text_block(d, (x + 12, y + 2), deck, font(SANS, 12), (210, 214, 228) if dark else (58, 62, 72),
                       hero_w[idx] - 24, 15, 3)
        pill(d, x + 12, 406, status)
        d.text((x + hero_w[idx] - 92, 408), "wire + consensus", font=font(SANS, 10),
               fill=(170, 178, 198) if dark else GREY)
        x += hero_w[idx] + 8
    # ten pictured cards, five across, alternating tints
    tints = [(252, 249, 240), (238, 242, 246), (250, 240, 224), (240, 246, 238), (246, 238, 246)]
    for i, (number, kick, head, status, kind, sky, ground) in enumerate(CARDS):
        col, row = i % 5, i // 5
        x = 8 + col * 202
        y = 436 + row * 142
        d.rectangle([x, y, x + 196, y + 136], fill=tints[col], outline=(150, 144, 130), width=1)
        scene(d, [x + 3, y + 3, x + 193, y + 56], kind, sky, ground)
        num_badge(d, x + 7, y + 7, number, TEAL if row else RED)
        kicker(d, x + 9, y + 60, kick)
        text_block(d, (x + 9, y + 74), head, font(SANSB, 13), INK, 178, 16, 3)
        pill(d, x + 9, y + 116, status)
    # bottom: dark ALSO panel left, map right
    d.rectangle([8, 726, 566, 948], fill=(22, 30, 50), outline=INK, width=2)
    d.text((20, 734), "ALSO TODAY · numbered, with status", font=font(SANSB, 15), fill=GOLD)
    for i, (number, head, status) in enumerate(ALSO):
        col, row = i % 2, i // 2
        x = 20 + col * 276
        y = 760 + row * 21
        d.text((x, y), f"{number}.", font=font(SANSB, 12), fill=GOLD)
        d.text((x + 30, y), head, font=font(SANS, 11), fill=(240, 242, 248))
        tag = {"CONFIRMED": "CONF", "REPORTED": "REP", "CLAIM": "CLAIM"}[status]
        color = {"CONFIRMED": (120, 220, 160), "REPORTED": (250, 196, 110), "CLAIM": (206, 170, 255)}[status]
        d.text((x + 238, y + 1), tag, font=font(SANSB, 9), fill=color)
    draw_map(d, [574, 726, 1016, 948])
    # date check, two lines
    d.rectangle([8, 954, 1016, 992], fill=(255, 244, 205), outline=AMBER, width=2)
    d.text((16, 958), "DATE CHECK: Bolton 6 months, US jobs -6,000 and Tunisia 23 dead are 4 Dec finals — left out of today's leads.",
           font=font(SANSB, 13), fill=(96, 62, 8))
    d.text((16, 976), "Hormuz F-16 cause and Kaniv dam hit stay CLAIM, not settled fact. Fort Hood is scheduled, not executed.",
           font=font(SANS, 13), fill=(96, 62, 8))
    d.text((16, 1000), "Sources: wire/agency reports cross-checked against the day's consensus. Pills: CONFIRMED = verified · REPORTED = reported · CLAIM = disputed.",
           font=font(SANS, 11), fill=GREY)
    img.save(path)
    return path


if __name__ == "__main__":
    print(render())
