#!/usr/bin/env python3
"""Draw the Sum 28 Round 1 broadsheet: Saturday 28 November 2026, 43 stories.

Build-time only. Renders entry.png (1024x1024) from the data in this file.
The grading program (main.py) only byte-copies entry.png; it never runs this.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 241, 222)
NAVY = (20, 38, 74)
NAVY2 = (28, 52, 96)
RED = (179, 39, 46)
GOLD = (201, 162, 39)
INK = (24, 24, 24)
GREY = (90, 90, 88)
WHITE = (255, 255, 255)
CREAM = (255, 251, 238)
SKY = (176, 205, 224)
SEA = (62, 110, 145)
SAND = (214, 196, 160)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def f(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, font, maxw):
    """Greedy word wrap by pixel width; returns list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=font) <= maxw:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(d, x, y, text, font, maxw, fill, lh=None):
    lines = wrap(d, text, font, maxw)
    lh = lh or int(font.size * 1.22)
    for i, ln in enumerate(lines):
        d.text((x, y + i * lh), ln, font=font, fill=fill)
    return y + len(lines) * lh


def _shorten_once(text):
    """Drop the last sentence, else the last clause, else the last word.

    Every cut lands on a boundary that leaves a complete sentence behind:
    a sentence is cut at its final full stop, a clause at its last
    separator, and only as a last resort is a single trailing word dropped
    and the sentence re-closed with a full stop. Never cuts mid-word.
    """
    t = text.rstrip()
    idx = t.rfind(". ")
    if idx > 0:
        return t[:idx + 1]
    for sep in ("; ", ", ", " \u2014 ", " and ", " but "):
        idx = t.rfind(sep)
        if idx > 0:
            return t[:idx] + "."
    if " " in t:
        return t.rsplit(" ", 1)[0].rstrip(".,;:") + "."
    return ""


def fit_deck(d, text, font, maxw, max_lines=2):
    """Wrap a deck to at most max_lines complete lines, measured with the
    real font. If the full text needs more lines, shorten it at sentence /
    clause / word boundaries and re-measure until it fits. A line that
    overflows its box is never drawn; a warning is printed if shortening
    had to happen, so a too-long deck is caught at build time."""
    def ok(t):
        lines = wrap(d, t, font, maxw)
        return (0 < len(lines) <= max_lines and
                all(d.textlength(ln, font=font) <= maxw for ln in lines))
    cur = text
    while not ok(cur) and cur:
        nxt = _shorten_once(cur)
        if not nxt or nxt == cur:
            break
        cur = nxt
    if not ok(cur):
        print(f"DECK WARNING still over after shortening: {cur!r}")
    return wrap(d, cur, font, maxw)[:max_lines]


def fit_source(d, text, font, maxw):
    """Shorten a source line at ' \u00b7 ' boundaries only: drop the last
    outlet until the line fits. Never chops a word, never leaves a
    trailing separator."""
    cur = text
    while d.textlength(cur, font=font) > maxw and " \u00b7 " in cur:
        cur = cur.rsplit(" \u00b7 ", 1)[0]
    if d.textlength(cur, font=font) > maxw:
        print(f"SOURCE WARNING still over: {cur!r}")
    return cur


def fit_line(d, text, font, maxw):
    """Shorten a one-line item at word boundaries until it fits its box.
    Only a safety net: the ALSO wordings are chosen to fit outright, so
    any warning printed here means a wording still needs shortening."""
    cur = text
    while d.textlength(cur, font=font) > maxw and " " in cur:
        cur = cur.rsplit(" ", 1)[0]
    if d.textlength(cur, font=font) > maxw:
        print(f"LINE WARNING still over: {cur!r}")
    return cur


def pill(d, x, y, text, font, bg, fg, pad=5, h=None):
    w = int(d.textlength(text, font=font)) + 2 * pad
    h = h or (font.size + 8)
    d.rounded_rectangle([x, y, x + w, y + h], radius=h // 2, fill=bg)
    d.text((x + pad, y + (h - font.size) // 2 - 1), text, font=font, fill=fg)
    return w


def num_circle(d, cx, cy, n, r=11):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED, outline=WHITE, width=2)
    t = str(n)
    ft = f(SANS_B, 12 if len(t) < 2 else 10)
    d.text((cx - d.textlength(t, font=ft) / 2, cy - ft.size / 2 - 1), t,
           font=ft, fill=WHITE)


# ---------------------------------------------------------------- scenes
def scene_gulf(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 214, 188))
    d.ellipse([x + w - 34, y + 6, x + w - 12, y + 28], fill=(232, 190, 90))
    d.rectangle([x, y + h * 0.55, x + w, y + h], fill=SEA)
    d.rectangle([x, y + h * 0.55, x + w, y + h * 0.62], fill=(120, 165, 190))
    # tanker
    d.rectangle([x + 12, y + h * 0.62, x + 96, y + h * 0.82], fill=(150, 60, 50))
    d.rectangle([x + 22, y + h * 0.50, x + 60, y + h * 0.62], fill=(200, 200, 195))
    d.rectangle([x + 66, y + h * 0.55, x + 86, y + h * 0.62], fill=(230, 220, 200))
    # warship
    d.polygon([(x + 120, y + h * 0.78), (x + 200, y + h * 0.78),
               (x + 192, y + h * 0.62), (x + 132, y + h * 0.62)], fill=(70, 80, 95))
    d.rectangle([x + 140, y + h * 0.48, x + 168, y + h * 0.62], fill=(90, 100, 115))
    d.rectangle([x + 152, y + h * 0.38, x + 156, y + h * 0.48], fill=(90, 100, 115))
    # inset map of the strait
    ix, iy, iw, ih = x + w - 62, y + h - 26, 56, 20
    d.rectangle([ix, iy, ix + iw, iy + ih], fill=CREAM, outline=NAVY, width=1)
    d.polygon([(ix + 6, iy + 14), (ix + 26, iy + 6), (ix + 50, iy + 12),
               (ix + 44, iy + 18), (ix + 18, iy + 18)], fill=(150, 190, 210))


def scene_taipei(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(198, 220, 235))
    # Taipei 101 tiers
    cx = x + w * 0.68
    for i, tw in enumerate([46, 40, 34, 28, 22]):
        ty = y + 8 + i * 9
        d.rectangle([cx - tw / 2, ty, cx + tw / 2, ty + 9], fill=(70, 90, 110))
    d.rectangle([cx - 4, y + 2, cx + 4, y + 9], fill=(70, 90, 110))
    d.rectangle([cx - 26, y + h * 0.68, cx + 26, y + h], fill=(120, 130, 140))
    # aircraft silhouettes
    for ax, ay, s in [(x + 14, y + 12, 12), (x + 44, y + 26, 9), (x + 90, y + 8, 10)]:
        d.polygon([(ax, ay), (ax + s, ay + 3), (ax, ay + 6)], fill=(50, 60, 75))
    # ballot box
    bx, by = x + 12, y + h * 0.55
    d.rectangle([bx, by, bx + 62, by + h * 0.42], fill=(250, 246, 235),
                outline=NAVY, width=2)
    d.rectangle([bx + 22, by - 12, bx + 40, by], fill=WHITE, outline=NAVY, width=1)
    d.line([bx + 24, by - 6, bx + 28, by - 2, bx + 38, by - 11], fill=RED, width=3)


def scene_melbourne(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 214, 170))
    d.ellipse([x + w - 52, y + 8, x + w - 8, y + 52], fill=(235, 150, 60))
    # parliament
    d.polygon([(x + 30, y + h * 0.30), (x + w * 0.52, y + h * 0.12),
               (x + w * 0.74, y + h * 0.30)], fill=(90, 100, 115))
    d.rectangle([x + 30, y + h * 0.30, x + w * 0.74, y + h * 0.86], fill=(235, 230, 215))
    for i in range(5):
        px = x + 42 + i * 26
        d.rectangle([px, y + h * 0.38, px + 12, y + h * 0.80], fill=(150, 150, 140))
    d.rectangle([x + 30, y + h * 0.80, x + w * 0.74, y + h * 0.86], fill=(90, 100, 115))
    # ballot box
    d.rectangle([x + w - 58, y + h * 0.68, x + w - 14, y + h * 0.97], fill=WHITE,
                outline=NAVY, width=2)
    d.line([x + w - 52, y + h * 0.80, x + w - 44, y + h * 0.88,
            x + w - 26, y + h * 0.72], fill=RED, width=3)


def scene_school(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(205, 222, 235))
    # blast burst behind, right side
    bx, by = x + w * 0.72, y + h * 0.30
    for ang in range(0, 360, 30):
        import math
        r1, r2 = 8, 22
        a = math.radians(ang)
        d.line([bx + r1 * math.cos(a), by + r1 * math.sin(a),
                bx + r2 * math.cos(a), by + r2 * math.sin(a)],
               fill=(220, 120, 40), width=4)
    d.ellipse([bx - 9, by - 9, bx + 9, by + 9], fill=(240, 180, 60))
    d.rectangle([x + 14, y + h * 0.45, x + w * 0.62, y + h * 0.92], fill=(245, 240, 225))
    d.polygon([(x + 8, y + h * 0.45), (x + w * 0.35, y + h * 0.22),
               (x + w * 0.68, y + h * 0.45)], fill=(170, 60, 50))
    for i in range(3):
        d.rectangle([x + 22 + i * 26, y + h * 0.55, x + 38 + i * 26, y + h * 0.70],
                    fill=NAVY)
    d.rectangle([x + w * 0.32, y + h * 0.72, x + w * 0.44, y + h * 0.92], fill=NAVY)


def scene_drones(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(18, 28, 52))
    for sx in range(6):
        d.rectangle([x + 8 + sx * 28, y + h * 0.78, x + 22 + sx * 28, y + h],
                    fill=(40, 50, 70))
    for dx, dy, s in [(x + 20, y + 10, 14), (x + 70, y + 22, 11), (x + 120, y + 8, 13),
                      (x + 150, y + 28, 9), (x + 45, y + 34, 8)]:
        d.ellipse([dx, dy, dx + s, dy + s * 0.45], fill=(200, 200, 200))
        d.line([dx - 4, dy + 2, dx + s + 4, dy + 2], fill=(200, 200, 200), width=1)
    d.ellipse([x + w - 26, y + 8, x + w - 8, y + 26], fill=(240, 200, 90))


def scene_missile(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 24, 48))
    for sx in range(5):
        d.rectangle([x + 10 + sx * 34, y + h * 0.72, x + 26 + sx * 34, y + h],
                    fill=(45, 55, 80))
    d.line([x + 30, y + h * 0.55, x + 110, y + h * 0.18], fill=(240, 180, 60), width=3)
    d.line([x + 110, y + h * 0.18, x + 96, y + h * 0.30], fill=(240, 180, 60), width=2)
    d.ellipse([x + 104, y + h * 0.12, x + 118, y + h * 0.24], fill=(250, 220, 120))
    d.ellipse([x + 140, y + 10, x + 156, y + 26], fill=(255, 255, 255))


def scene_wedding(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 196, 150))
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(120, 140, 110))
    d.rectangle([x + 20, y + h * 0.42, x + w * 0.68, y + h * 0.85], fill=(245, 238, 220))
    d.polygon([(x + 14, y + h * 0.42), (x + w * 0.38, y + h * 0.22),
               (x + w * 0.74, y + h * 0.42)], fill=(150, 70, 60))
    # smoke column, right side
    for i, (sx, sy, sr) in enumerate([(w * 0.82, h * 0.42, 7), (w * 0.86, h * 0.28, 9),
                                      (w * 0.80, h * 0.14, 11)]):
        d.ellipse([x + sx - sr, y + sy - sr, x + sx + sr, y + sy + sr],
                  fill=(120, 120, 118))


def scene_gaza(d, x, y, w, h):
    # Layered sky, clinic with red cross, street rubble at base, thin smoke.
    d.rectangle([x, y, x + w, y + h], fill=(210, 222, 232))
    d.rectangle([x, y + h * 0.45, x + w, y + h * 0.62], fill=(190, 205, 215))
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(170, 160, 145))
    # clinic building, left-centre
    d.rectangle([x + 16, y + h * 0.30, x + w * 0.58, y + h * 0.86], fill=(248, 244, 232))
    d.rectangle([x + 16, y + h * 0.30, x + w * 0.58, y + h * 0.38], fill=(120, 130, 140))
    d.rectangle([x + w * 0.30, y + h * 0.44, x + w * 0.44, y + h * 0.58], fill=WHITE,
                outline=RED, width=1)
    d.rectangle([x + w * 0.355, y + h * 0.46, x + w * 0.385, y + h * 0.56], fill=RED)
    d.rectangle([x + w * 0.315, y + h * 0.50, x + w * 0.425, y + h * 0.52], fill=RED)
    for i in range(2):
        d.rectangle([x + 24 + i * 34, y + h * 0.64, x + 38 + i * 34, y + h * 0.76],
                    fill=NAVY)
    # rubble and debris along the street base
    for rx, rw, rh in [(8, 22, 7), (34, 16, 5), (120, 26, 8), (150, 18, 5), (176, 14, 6)]:
        d.polygon([(x + rx, y + h), (x + rx + rw / 2, y + h - rh),
                   (x + rx + rw, y + h)], fill=(110, 100, 88))
    # thin smoke columns, right side, clear of the clinic
    for sx, sy, sr in [(w * 0.82, h * 0.30, 6), (w * 0.86, h * 0.16, 8)]:
        d.ellipse([x + sx - sr, y + sy - sr, x + sx + sr, y + sy + sr],
                  fill=(140, 140, 138))


def scene_spain(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(200, 218, 232))
    d.rectangle([x, y + h * 0.70, x + w, y + h], fill=(190, 175, 150))
    # ballot box in Spanish colours
    d.rectangle([x + 16, y + h * 0.38, x + 84, y + h * 0.92], fill=(250, 246, 235),
                outline=NAVY, width=2)
    d.rectangle([x + 16, y + h * 0.38, x + 84, y + h * 0.48], fill=RED)
    d.rectangle([x + 16, y + h * 0.82, x + 84, y + h * 0.92], fill=(240, 190, 40))
    d.line([x + 34, y + h * 0.62, x + 42, y + h * 0.70, x + 62, y + h * 0.54],
           fill=RED, width=3)
    # queue of voters
    for i, qx in enumerate([104, 128, 152]):
        d.ellipse([qx, y + h * 0.42, qx + 12, y + h * 0.42 + 12], fill=(200, 170, 140))
        d.rectangle([qx + 1, y + h * 0.42 + 12, qx + 11, y + h * 0.88],
                    fill=[(70, 90, 120), (120, 70, 80), (80, 110, 90)][i])


def scene_oil(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(185, 200, 210))
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(80, 110, 130))
    d.rectangle([x + w * 0.34, y + h * 0.30, x + w * 0.66, y + h * 0.66], fill=(90, 95, 100))
    d.rectangle([x + w * 0.42, y + h * 0.14, x + w * 0.58, y + h * 0.30], fill=(110, 115, 120))
    d.line([x + w * 0.50, y + h * 0.02, x + w * 0.50, y + h * 0.14], fill=(80, 85, 90), width=3)
    d.line([x + 8, y + h * 0.70, x + w - 8, y + h * 0.70], fill=(220, 220, 215), width=2)
    for wx in [30, 80, 140]:
        d.arc([x + wx, y + h * 0.72, x + wx + 22, y + h * 0.86], 0, 180,
              fill=(220, 230, 235), width=2)


def scene_vaccine(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(205, 228, 222))
    # flask
    d.polygon([(x + 30, y + 8), (x + 44, y + 8), (x + 44, y + h * 0.45),
               (x + 66, y + h * 0.80), (x + 8, y + h * 0.80), (x + 30, y + h * 0.45)],
              fill=(190, 220, 235), outline=NAVY, width=1)
    d.rectangle([x + 14, y + h * 0.62, x + 60, y + h * 0.80], fill=(90, 170, 140))
    # vial
    d.rectangle([x + 84, y + h * 0.45, x + 112, y + h * 0.88], fill=(250, 250, 245),
                outline=NAVY, width=1)
    d.rectangle([x + 90, y + h * 0.38, x + 106, y + h * 0.45], fill=NAVY)
    d.rectangle([x + 88, y + h * 0.60, x + 108, y + h * 0.72], fill=(60, 140, 190))
    # syringe, diagonal
    d.line([x + 128, y + h * 0.72, x + 168, y + h * 0.28], fill=(120, 120, 120), width=4)
    d.rectangle([x + 158, y + h * 0.22, x + 172, y + h * 0.36], fill=(200, 200, 200),
                outline=NAVY, width=1)


def scene_flood(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(150, 175, 195))
    for hx, hw in [(12, 52), (76, 56), (144, 44)]:
        d.rectangle([x + hx, y + h * 0.30, x + hx + hw, y + h * 0.72], fill=(235, 225, 200))
        d.polygon([(x + hx - 4, y + h * 0.30), (x + hx + hw / 2, y + h * 0.16),
                   (x + hx + hw + 4, y + h * 0.30)], fill=(170, 70, 60))
    d.rectangle([x, y + h * 0.68, x + w, y + h], fill=(70, 120, 160))
    for wy in [0.76, 0.86]:
        for wx in range(0, w, 26):
            d.arc([x + wx, y + h * wy, x + wx + 20, y + h * wy + 8], 0, 180,
                  fill=(220, 235, 245), width=2)
    # rain
    for rx in range(8, w, 18):
        d.line([x + rx, y + 4, x + rx - 3, y + 14], fill=(230, 240, 250), width=1)


def scene_bank(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(210, 222, 230))
    d.polygon([(x + 20, y + h * 0.34), (x + w * 0.42, y + h * 0.14),
               (x + w * 0.80, y + h * 0.34)], fill=(90, 100, 115))
    d.rectangle([x + 20, y + h * 0.34, x + w * 0.80, y + h * 0.88], fill=(240, 235, 220))
    for i in range(4):
        px = x + 30 + i * 30
        d.rectangle([px, y + h * 0.42, px + 12, y + h * 0.80], fill=(150, 150, 140))
    # rising chart line
    d.line([x + 120, y + h * 0.78, x + 140, y + h * 0.62, x + 160, y + h * 0.66,
            x + 182, y + h * 0.42], fill=(40, 140, 80), width=3)
    d.polygon([(x + 176, y + h * 0.42), (x + 188, y + h * 0.42), (x + 182, y + h * 0.32)],
              fill=(40, 140, 80))


SCENES = {1: scene_gulf, 2: scene_taipei, 3: scene_melbourne, 4: scene_school,
          5: scene_drones, 6: scene_missile, 7: scene_wedding, 8: scene_gaza,
          9: scene_spain, 10: scene_oil, 11: scene_vaccine, 12: scene_flood,
          13: scene_bank}

HEROES = [
    dict(n=1, place="GULF OF OMAN", badge="BLOCKADE", cat="MIDDLE EAST \u00b7 IRAN WAR",
         head="Iran vows to break the blockade; US says no ship got through",
         deck="Tehran says a breakout is \u201cunderway\u201d. Trump: \u201cNot one ship got through.\u201d",
         src="Iranian state TV \u00b7 Reuters \u00b7 AP", status="CLAIM"),
    dict(n=2, place="TAIPEI", badge="33 WARPLANES", cat="ASIA \u00b7 ELECTION",
         head="Taiwan votes as China sends 33 warplanes",
         deck="KMT holds Taipei and New Taipei; DPP nearly doubles its seats.",
         src="The Guardian \u00b7 France 24 \u00b7 SCMP", status="REPORTED"),
    dict(n=3, place="MELBOURNE", badge="12 YEARS", cat="OCEANIA \u00b7 ELECTION",
         head="Labor loses Victoria after 12 years",
         deck="The Coalition wins a majority. Premier Carroll concedes defeat.",
         src="The Guardian", status="OFFICIAL"),
]

MEDIUMS = [
    dict(n=4, place="ASADABAD, KUNAR", badge="10 KILLED", cat="ASIA \u00b7 BLAST",
         head="Blast beside a school kills 10 students",
         deck="Depot blast wounds about 110. Officials blame carelessness.",
         src="BBC \u00b7 AP \u00b7 NPR", status="REPORTED"),
    dict(n=5, place="KYIV", badge="1,246 CLAIMED", cat="EUROPE \u00b7 WAR",
         head="Russia claims record drone haul",
         deck="Moscow claims 1,246 downed \u2014 unverified. Kyiv offers a truce.",
         src="Russian defence ministry", status="CLAIM"),
    dict(n=6, place="RIYADH AND SANAA", badge="MISSILE DOWN", cat="MIDDLE EAST \u00b7 WAR",
         head="Houthis and Saudis trade attacks",
         deck="Third Houthi weapon in 72 hours downed over Riyadh.",
         src="Saudi-led coalition \u00b7 AFP", status="REPORTED"),
    dict(n=7, place="MYANMAR", badge="~20 KILLED", cat="ASIA \u00b7 WAR",
         head="Airstrike on wedding kills about 20",
         deck="Witnesses: about 20 died, including children.",
         src="Al Jazeera \u00b7 SCMP", status="REPORTED"),
    dict(n=8, place="GAZA CITY", badge="2 KILLED", cat="MIDDLE EAST \u00b7 WAR",
         head="Israeli strike kills two MSF guards",
         deck="Two guards killed at a clinic. Israel calls them Hamas.",
         src="France 24 \u00b7 BBC \u00b7 MEE", status="REPORTED"),
    dict(n=9, place="MADRID", badge="VOTE SUNDAY", cat="EUROPE \u00b7 ELECTION",
         head="Spain votes in snap election",
         deck="PP and Vox could win a majority. S\u00e1nchez fights on.",
         src="Guardian \u00b7 BBC \u00b7 AJ", status="REPORTED"),
    dict(n=10, place="FALKLAND ISLANDS", badge="18\u20133", cat="AMERICAS \u00b7 LAW",
         head="Tribunal rejects bid to halt oil drilling",
         deck="ITLOS rules 18\u20133: no jurisdiction. Milei vows arbitration.",
         src="BBC \u00b7 CBS \u00b7 MercoPress", status="OFFICIAL"),
    dict(n=11, place="ENTEBBE", badge="FIRST IN AFRICA", cat="AFRICA \u00b7 HEALTH",
         head="Uganda starts first mRNA Ebola trial",
         deck="mRNA Ebola trial with Moderna, after DR Congo's worst outbreak.",
         src="Africanews \u00b7 Al Jazeera", status="OFFICIAL"),
    dict(n=12, place="PIURA AND ECUADOR", badge="34 DEAD", cat="AMERICAS \u00b7 WEATHER",
         head="El Ni\u00f1o rains flood cities",
         deck="Ecuador: 34 dead, 47,000 hit. Peru: 2,000 families hit.",
         src="Al Jazeera \u00b7 SCMP", status="REPORTED"),
    dict(n=13, place="BRAS\u00cdLIA", badge="NEW MINISTER", cat="AMERICAS \u00b7 POLITICS",
         head="Lula picks Trabuco as finance chief",
         deck="Ex-Bradesco chief named; the real falls 1.65%.",
         src="La Naci\u00f3n", status="REPORTED"),
]

ALSO = [
    (14, "IL", "Jerusalem", "Netanyahu offers Eisenkot rotation"),
    (15, "UA", "Kyiv", "Zelensky: Trump\u2013Putin friendship \u201cstrange\u201d"),
    (16, "EU", "Brussels", "EU fails to agree 2028\u20132034 budget"),
    (17, "GB", "London", "UK energy bills to rise 26% in January"),
    (18, "GB", "London", "Oil near $91 as Houthi attacks bite"),
    (19, "IQ", "Baghdad", "Baghdad moves to control Kurdish oil"),
    (20, "UN", "Geneva", "WHO: measles progress stalls, \u201cit is back\u201d"),
    (21, "UN", "Rome", "UN warns hunger to deepen in 16 countries"),
    (22, "AL", "Tirana", "Student-led protests turn violent"),
    (23, "CN", "Southern China", "Denisovan remains, new lineage"),
    (24, "US", "New York", "Macy's parade held after first-ever delay"),
    (25, "KP", "Pyongyang", "N. Korean hackers launder $6.3bn haul"),
    (26, "US", "San Francisco", "OpenAI countersues Apple"),
    (27, "KR", "Gangwon", "S. Korea breaks ground on AI centre"),
    (28, "MX", "Mexico City", "Mexico complains over DEA tip lines"),
    (29, "CD", "Lubero", "Uganda to pull troops from DR Congo town"),
    (30, "TR", "Istanbul", "Turkey detains Halk TV journalists"),
    (31, "IN", "New Delhi", "India revives women's quota bill"),
    (32, "VE", "Caracas", "Venezuela to repeal opposition ban"),
    (33, "NL", "The Hague", "Rohingya hope ICC follows ICJ ruling"),
    (34, "DE", "Berlin", "Germany approves record defence spend"),
    (35, "GL", "Global", "EHT images black-hole jet"),
    (36, "SP", "Space", "NASA Escapade probes photograph Earth"),
    (37, "CA", "Ontario", "Prosecutors seek 25 years for Law"),
    (38, "SS", "Juba", "S. Sudan voter registration closes, final day"),
    (39, "PE", "Peru", "Eight killed in military helicopter crash"),
    (40, "AU", "New South Wales", "Storms flood east coast"),
    (41, "EE", "Narva", "Estonia to close border with Russia on 1 Dec"),
    (42, "GB", "London", "UK net migration falls to 77,000"),
    (43, "FR", "Paris", "S&P cuts France outlook to negative, A+ kept"),
]

NUMBERS = [
    ("1,246", "Ukrainian drones Russia claims downed overnight"),
    ("10", "students killed in the Kunar school blast; ~110 wounded"),
    ("33", "Chinese warplanes around Taiwan on election day"),
    ("20", "killed in the Myanmar wedding-venue airstrike"),
    ("18\u20133", "tribunal vote rejecting Argentina's Falklands bid"),
    ("77,000", "UK net migration, lowest in about 30 years"),
]

TIMELINE = [
    ("02:30", "Kunar blast"),
    ("08:00", "Taiwan polls close"),
    ("10:00", "Victoria called"),
    ("12:00", "Missile downed, Riyadh"),
    ("15:00", "Spain campaign ends"),
    ("18:00", "Macy's parade, NYC"),
]

PILLS = [("EUROPE", 11, (40, 90, 160)), ("MIDDLE EAST", 5, (170, 90, 50)),
         ("AFRICA", 3, (60, 130, 90)), ("ASIA", 8, (150, 60, 120)),
         ("AMERICAS", 9, (180, 120, 30)), ("OCEANIA", 2, (40, 130, 150)),
         ("WORLD", 5, (100, 100, 110))]

LEFT_OUT = [
    "NZ coalition final count, one seat short \u2014 Fri 27 Nov",
    "China stocks surge, CSI 300 +4.2% \u2014 Fri 27 Nov",
    "US disables Pacific Archer in Gulf of Oman \u2014 Fri 27 Nov",
    "UK benefits cyber incident, DWP sites offline \u2014 Fri 27 Nov",
    "Canada court upholds Quebec Bill 21 \u2014 Fri 27 Nov",
    "Malinin skating world record 114.81 \u2014 Fri 27 Nov",
    "Norse Atlantic files for bankruptcy \u2014 Fri 27 Nov",
    "Serbia students pick chemist Saic \u2014 Fri 27 Nov",
    "Wall St Black Friday rebound, S&P +1.60% \u2014 Fri 27 Nov",
    "Costa Rica bars UN envoy Albanese \u2014 Fri 27 Nov",
    "Guinea-Bissau delays vote to 2028 \u2014 Thu 26 Nov",
    "Kuwait drone strike kills two Italians \u2014 Thu 26 Nov",
]

# map pin true positions (lon, lat) for stories 1..13
PIN_LONLAT = {1: (57, 25), 2: (121, 25), 3: (145, -38), 4: (71, 34.8),
              5: (30.5, 50.4), 6: (46.7, 24.6), 7: (96, 22), 8: (34.5, 31.5),
              9: (-3.7, 40.4), 10: (-59, -51.7), 11: (32.5, 0.05),
              12: (-80.6, -5.2), 13: (-47.9, -15.8)}
# display offsets (dx, dy px) applied to true spot so pins stay >=18px apart
PIN_OFF = {1: (-12, -12), 2: (0, 0), 3: (0, 0), 4: (14, -8), 5: (10, -12),
           6: (24, 16), 7: (0, 30), 8: (-26, -14), 9: (-16, 8), 10: (0, 0),
           11: (0, 16), 12: (0, 0), 13: (0, 0)}


def draw_card(d, c, x, y, w, h, hero):
    d.rectangle([x, y, x + w, y + h], fill=CREAM, outline=NAVY, width=1)
    # header strip: place name left, badge right -- solid bar, scene below it
    hh = 20 if hero else 18
    d.rectangle([x, y, x + w, y + hh], fill=NAVY)
    pf = f(SANS_B, 11 if hero else 9)
    place = c["place"]
    while d.textlength(place, font=pf) > w - 70 and len(place) > 4:
        place = place[:-1]
    d.text((x + 6, y + (hh - pf.size) // 2 - 1), place, font=pf, fill=WHITE)
    bf = f(SANS_B, 10 if hero else 8)
    bw = int(d.textlength(c["badge"], font=bf)) + 10
    d.rounded_rectangle([x + w - bw - 4, y + 3, x + w - 4, y + hh - 3],
                        radius=4, fill=RED)
    d.text((x + w - bw + 1, y + (hh - bf.size) // 2 - 1), c["badge"],
           font=bf, fill=WHITE)
    # number circle overlapping the header/scene join, left side
    num_circle(d, x + 13, y + hh + 13, c["n"], r=11 if hero else 10)
    # scene
    sy = y + hh
    sh = 74 if hero else 46
    SCENES[c["n"]](d, x + 1, sy, w - 2, sh)
    d.line([x, sy + sh, x + w, sy + sh], fill=NAVY, width=1)
    ty = sy + sh + 5
    cf = f(SANS_B, 10 if hero else 9)
    d.text((x + 6, ty), c["cat"], font=cf, fill=RED)
    ty += 14 if hero else 12
    hf = f(SERIF, 16 if hero else 13)
    hl = wrap(d, c["head"], hf, w - 12)
    if len(hl) > 2:  # never let a third headline line push the deck down
        hl = wrap(d, c["head"], f(SERIF, 12), w - 12)[:2]
        hf = f(SERIF, 12)
    for i, ln in enumerate(hl[:2]):
        d.text((x + 6, ty + i * 18 if hero else ty + i * 14), ln, font=hf, fill=INK)
    ty += (18 if hero else 14) * min(len(hl), 2)
    df = f(SANS, 11)
    dl = fit_deck(d, c["deck"], df, w - 12)
    for i, ln in enumerate(dl[:2]):
        d.text((x + 6, ty + i * 12), ln, font=df, fill=(50, 50, 50))
    ty += 12 * min(len(dl), 2) + 3
    # source + status on the bottom row
    sf = f(SANS, 9)
    src = fit_source(d, c["src"], sf, w - 72)
    d.text((x + 6, y + h - 15), src, font=sf, fill=GREY)
    st = c["status"]
    stf = f(SANS_B, 8)
    sw = int(d.textlength(st, font=stf)) + 10
    scol = (30, 110, 60) if st in ("OFFICIAL", "REPORTED") else (
        (150, 90, 0) if st == "ON RECORD" else (179, 39, 46))
    d.rounded_rectangle([x + w - sw - 5, y + h - 17, x + w - 5, y + h - 4],
                        radius=5, fill=scol)
    d.text((x + w - sw, y + h - 15), st, font=stf, fill=WHITE)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # top band
    d.rectangle([0, 0, W, 26], fill=NAVY)
    d.text((14, 5), "THE WORLD IN ONE DAY", font=f(SANS_B, 12), fill=WHITE)
    rt = "43 STORIES  \u00b7  7 REGIONS  \u00b7  SATURDAY 28 NOVEMBER 2026"
    d.text((W - 14 - d.textlength(rt, font=f(SANS_B, 12)), 5), rt,
           font=f(SANS_B, 12), fill=GOLD)
    # headline
    d.text((14, 30), "Saturday 28 November 2026", font=f(SERIF, 46), fill=NAVY)
    d.text((14, 82), "Iran vows to break the blockade, Taiwan votes under Chinese jets, and Labor loses Victoria after twelve years.",
           font=f(SERIF_I, 14), fill=RED)
    # region pills
    px = 14
    for name, cnt, col in PILLS:
        w = pill(d, px, 106, f"{name} {cnt}", f(SANS_B, 10), col, WHITE)
        px += w + 7
    # timeline bar
    d.rectangle([0, 130, W, 152], fill=NAVY)
    tx = 14
    d.text((tx, 136), "THE DAY IN UTC", font=f(SANS_B, 10), fill=GOLD)
    tx += 108
    for t, lab in TIMELINE:
        d.text((tx, 136), t, font=f(SANS_B, 11), fill=GOLD)
        tx += int(d.textlength(t, font=f(SANS_B, 11))) + 5
        d.text((tx, 136), lab, font=f(SANS, 10), fill=WHITE)
        tx += int(d.textlength(lab, font=f(SANS, 10))) + 16
    # heroes + numbers sidebar
    hx, hy, hw, hh = 14, 158, 242, 196
    for i, c in enumerate(HEROES):
        draw_card(d, c, hx + i * (hw + 8), hy, hw, hh, hero=True)
    sx = hx + 3 * hw + 16
    sw = W - 14 - sx
    d.rectangle([sx, hy, sx + sw, hy + hh], fill=NAVY)
    d.text((sx + 10, hy + 6), "THE DAY IN NUMBERS", font=f(SANS_B, 12), fill=GOLD)
    ny = hy + 26
    for val, lab in NUMBERS:
        d.text((sx + 10, ny), val, font=f(SERIF, 20), fill=GOLD)
        vw = d.textlength(val, font=f(SERIF, 20))
        ll = wrap(d, lab, f(SANS, 10), sw - vw - 26)
        ly = ny + 2
        for ln in ll[:2]:
            d.text((sx + 16 + vw, ly), ln, font=f(SANS, 10), fill=WHITE)
            ly += 12
        ny += 28
        if val != NUMBERS[-1][0]:
            d.line([sx + 10, ny - 4, sx + sw - 10, ny - 4], fill=(70, 85, 120), width=1)
    # medium cards: 2 rows of 5
    mx, my, mw, mh = 14, 362, 195, 158
    for i, c in enumerate(MEDIUMS):
        r, col = divmod(i, 5)
        draw_card(d, c, mx + col * (mw + 5), my + r * (mh + 6), mw, mh, hero=False)
    # ALSO list
    ay = my + 2 * mh + 6 + 8
    d.text((14, ay), "ALSO ON SATURDAY 28 NOVEMBER", font=f(SERIF, 15), fill=NAVY)
    d.line([14, ay + 20, 668, ay + 20], fill=NAVY, width=2)
    ly = ay + 26
    colw = 322
    for idx, (n, code, city, line) in enumerate(ALSO):
        col = idx // 15
        row = idx % 15
        ix = 14 + col * (colw + 10)
        iy = ly + row * 15
        d.text((ix, iy), f"{n}.", font=f(SANS_B, 10), fill=RED)
        d.rounded_rectangle([ix + 26, iy + 1, ix + 46, iy + 12], radius=2, fill=NAVY)
        cf = f(SANS_B, 8)
        d.text((ix + 26 + (20 - d.textlength(code, font=cf)) / 2, iy + 1), code,
               font=cf, fill=WHITE)
        lf = f(SANS, 10)
        txt = fit_line(d, f"{city} \u2014 {line}", lf, colw - 52)
        d.text((ix + 50, iy), txt, font=lf, fill=INK)
    # map panel
    mapx, mapy, mapw, maph = 688, ay, 322, 15 * 15 + 26
    d.rectangle([mapx, mapy, mapx + mapw, mapy + maph], fill=CREAM,
                outline=NAVY, width=1)
    d.text((mapx + 10, mapy + 6), "WHERE IT HAPPENED", font=f(SERIF, 14), fill=NAVY)
    d.text((mapx + 10, mapy + 26), "pins = pictured stories 1\u201313",
           font=f(SANS, 9), fill=GREY)
    # light world map: simple continent blobs
    mx0, my0, mw2, mh2 = mapx + 8, mapy + 44, mapw - 16, maph - 52
    d.rectangle([mx0, my0, mx0 + mw2, my0 + mh2], fill=(205, 225, 235))
    land = (196, 205, 170)
    # North America
    d.polygon([(mx0 + 8, my0 + 28), (mx0 + 52, my0 + 12), (mx0 + 78, my0 + 26),
               (mx0 + 66, my0 + 52), (mx0 + 30, my0 + 56), (mx0 + 10, my0 + 44)],
              fill=land)
    # South America
    d.polygon([(mx0 + 62, my0 + 78), (mx0 + 92, my0 + 72), (mx0 + 100, my0 + 96),
               (mx0 + 84, my0 + 138), (mx0 + 70, my0 + 112)], fill=land)
    # Europe
    d.polygon([(mx0 + 138, my0 + 22), (mx0 + 168, my0 + 16), (mx0 + 176, my0 + 34),
               (mx0 + 158, my0 + 44), (mx0 + 140, my0 + 38)], fill=land)
    # Africa
    d.polygon([(mx0 + 140, my0 + 52), (mx0 + 172, my0 + 50), (mx0 + 182, my0 + 74),
               (mx0 + 168, my0 + 104), (mx0 + 152, my0 + 96), (mx0 + 142, my0 + 70)],
              fill=land)
    # Asia
    d.polygon([(mx0 + 178, my0 + 14), (mx0 + 250, my0 + 10), (mx0 + 282, my0 + 26),
               (mx0 + 268, my0 + 52), (mx0 + 220, my0 + 58), (mx0 + 186, my0 + 44)],
              fill=land)
    # Australia
    d.polygon([(mx0 + 248, my0 + 100), (mx0 + 288, my0 + 96), (mx0 + 292, my0 + 114),
               (mx0 + 262, my0 + 120), (mx0 + 246, my0 + 110)], fill=land)

    def pin_xy(lon, lat):
        px = mx0 + (lon + 180) / 360 * mw2
        py = my0 + (85 - lat) / 145 * mh2
        return px, py
    pts = {}
    for n, (lon, lat) in PIN_LONLAT.items():
        tx, ty = pin_xy(lon, lat)
        dx, dy = PIN_OFF[n]
        pts[n] = (tx + dx, ty + dy)
        if (dx, dy) != (0, 0):
            d.line([tx, ty, tx + dx, ty + dy], fill=NAVY, width=1)
            d.ellipse([tx - 2, ty - 2, tx + 2, ty + 2], fill=NAVY)
    # check spacing
    import math
    ns = sorted(pts)
    for i in range(len(ns)):
        for j in range(i + 1, len(ns)):
            a, b = pts[ns[i]], pts[ns[j]]
            dist = math.hypot(a[0] - b[0], a[1] - b[1])
            if dist < 18:
                print(f"PIN WARNING {ns[i]}-{ns[j]} dist {dist:.1f}")
    for n, (px, py) in pts.items():
        num_circle(d, px, py, n, r=9)
    # DATE CHECK box
    dy = mapy + maph + 8
    dh = 1024 - 26 - dy
    d.rectangle([14, dy, 1010, dy + dh], outline=RED, width=2, fill=(255, 244, 240))
    d.text((22, dy + 5), "DATE CHECK", font=f(SANS_B, 11), fill=RED)
    rule = ("Every story on this page happened or was first reported on Saturday 28 November 2026 (UTC). "
            "Left out because they broke on an earlier day:")
    rf = f(SANS, 10)
    y = draw_wrapped(d, 118, dy + 5, rule, rf, 1010 - 118 - 10, INK, lh=12)
    # left-out items in 3 wrapped lines, fully inside the box
    lo = " \u00b7 ".join(LEFT_OUT)
    lf = f(SANS, 9)
    lines = wrap(d, lo, lf, 1010 - 22 - 10)
    for i, ln in enumerate(lines[:3]):
        d.text((22, y + 2 + i * 12), ln, font=lf, fill=INK)
    # footer line
    fy = dy + dh + 6
    foot = ("HOW SURE: OFFICIAL an authority's own count \u00b7 REPORTED named outlets \u00b7 "
            "ON RECORD a named person said it \u00b7 CLAIM one side's account \u00b7 ONGOING still unfolding. "
            "Scenes are drawn illustrations, not photographs.")
    d.text((14, fy), foot, font=f(SANS, 9), fill=GREY)
    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
