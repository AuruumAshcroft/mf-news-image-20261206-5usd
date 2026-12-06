#!/usr/bin/env python3
"""Today's News in One Image - Sunday 6 December 2026.

Renders a single newspaper front page (1024x1024 PNG) summing up the
world news of Sunday 6 December 2026. Every story on the page was first
reported on 6 December 2026 and names its source and the date.

Runs offline: all news text is embedded in this file. No network access.
Writes the image to /output/entry.png when that directory exists,
otherwise to entry.png next to this script.
"""

import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (18, 18, 18)
RED = (178, 34, 34)
GREY = (90, 86, 76)
LIGHT_LINE = (190, 184, 168)
CARD_BG = (255, 252, 244)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Wrap text to fit pixel width; returns list of lines."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        cur = ""
        for w in words:
            trial = (cur + " " + w).strip()
            if draw.textlength(trial, font=fnt) <= width:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
    return lines


def draw_wrapped(draw, xy, text, fnt, width, fill=INK, leading=None):
    x, y = xy
    lh = leading or int(fnt.size * 1.32)
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += lh
    return y


def rule(draw, x0, y, x1, width=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def kicker(draw, x, y, text, fill=RED):
    f = font(SANS_B, 15)
    draw.text((x, y), text.upper(), font=f, fill=fill)
    return y + 22


def source_line(draw, x, y, text):
    f = font(SERIF_I, 15)
    draw.text((x, y), text, font=f, fill=GREY)
    return y + 20


def scene(img, box, painter):
    """Render a scene clipped to its box: painter draws on a sub-image."""
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    if w <= 0 or h <= 0:
        return
    sub = Image.new("RGB", (w, h))
    painter(ImageDraw.Draw(sub), w, h)
    img.paste(sub, (x0, y0))


def scene_stadium_paint(d, w, h):
    """Night stadium, field, goalposts, scoreboard."""
    d.rectangle([0, 0, w, h], fill=(16, 42, 28))
    # stands
    d.rectangle([0, 0, w, 18], fill=(30, 30, 34))
    for cx in range(6, w - 6, 14):
        d.ellipse([cx, 6, cx + 7, 13], fill=(200, 60, 60))
    # field
    fy = 18
    d.rectangle([0, fy, w, h], fill=(34, 110, 58))
    for i in range(1, 6):
        lx = w * i // 6
        d.line([(lx, fy), (lx, h)], fill=(255, 255, 255), width=2)
    # goalpost (left only; scoreboard sits top right)
    gx = 60
    d.line([(gx, fy + 8), (gx, h - 12)], fill=(255, 215, 0), width=5)
    d.line([(gx - 26, fy + 8), (gx + 26, fy + 8)], fill=(255, 215, 0), width=5)
    # football
    bx, by = w // 2, (fy + h) // 2 + 12
    d.ellipse([bx - 34, by - 20, bx + 34, by + 20], fill=(122, 63, 20))
    d.ellipse([bx - 34, by - 20, bx + 34, by + 20], outline=(255, 255, 255), width=2)
    d.line([(bx - 14, by), (bx + 14, by)], fill=(255, 255, 255), width=3)
    for t in (-9, -3, 3, 9):
        d.line([(bx + t, by - 6), (bx + t, by + 6)], fill=(255, 255, 255), width=2)
    # scoreboard, top right
    sx0, sy0 = w - 186, fy + 6
    d.rectangle([sx0, sy0, sx0 + 172, sy0 + 30], fill=(10, 10, 12),
                outline=(255, 215, 0), width=2)
    d.text((sx0 + 10, sy0 + 6), "UGA 34  TEX 17", font=font(SANS_B, 16),
           fill=(255, 215, 0))


def scene_field_goal_paint(d, w, h):
    """Field-goal kick through the uprights."""
    d.rectangle([0, 0, w, h], fill=(24, 68, 38))
    for i in range(1, 5):
        lx = w * i // 5
        d.line([(lx, 0), (lx, h)], fill=(220, 230, 220), width=1)
    gx = w // 2
    d.line([(gx, 10), (gx, h - 22)], fill=(255, 215, 0), width=6)
    d.line([(gx - 42, 10), (gx + 42, 10)], fill=(255, 215, 0), width=6)
    d.line([(gx - 42, 10), (gx - 42, 34)], fill=(255, 215, 0), width=4)
    d.line([(gx + 42, 10), (gx + 42, 34)], fill=(255, 215, 0), width=4)
    bx, by = gx + 8, h - 30
    d.ellipse([bx - 16, by - 10, bx + 16, by + 10], fill=(122, 63, 20),
              outline=(255, 255, 255), width=2)
    d.text((10, h - 22), "45-YARD WINNER", font=font(SANS_B, 14),
           fill=(255, 255, 255))


def scene_trophy_paint(d, w, h):
    """Trophy on a field with confetti."""
    d.rectangle([0, 0, w, h], fill=(34, 70, 110))
    for i in range(1, 5):
        lx = w * i // 5
        d.line([(lx, 0), (lx, h)], fill=(200, 215, 235), width=1)
    cx, cy = w // 2, h // 2 + 4
    # trophy cup
    d.polygon([(cx - 26, cy - 18), (cx + 26, cy - 18), (cx + 17, cy + 14),
               (cx - 17, cy + 14)], fill=(255, 215, 0))
    d.arc([cx - 40, cy - 21, cx - 17, cy + 4], 90, 270, fill=(255, 215, 0), width=4)
    d.arc([cx + 17, cy - 21, cx + 40, cy + 4], -90, 90, fill=(255, 215, 0), width=4)
    d.rectangle([cx - 6, cy + 14, cx + 6, cy + 26], fill=(255, 215, 0))
    d.rectangle([cx - 20, cy + 26, cx + 20, cy + 33], fill=(255, 215, 0))
    # confetti
    import random
    rnd = random.Random(42)
    for _ in range(36):
        px = rnd.randint(6, w - 6)
        py = rnd.randint(6, h - 6)
        c = rnd.choice([(255, 215, 0), (255, 255, 255), (220, 60, 60),
                        (120, 200, 255)])
        d.rectangle([px, py, px + 5, py + 3], fill=c)


def scene_night_strike_paint(d, w, h):
    """Night sky, plant silhouettes, explosion flashes."""
    d.rectangle([0, 0, w, h], fill=(12, 14, 34))
    import random
    rnd = random.Random(7)
    for _ in range(22):
        px = rnd.randint(6, w - 6)
        py = rnd.randint(6, h // 2)
        d.ellipse([px, py, px + 2, py + 2], fill=(255, 255, 255))
    # plant silhouettes
    base = h - 4
    d.rectangle([12, base - 24, 66, base], fill=(28, 30, 52))
    d.rectangle([74, base - 32, 108, base], fill=(28, 30, 52))
    d.rectangle([116, base - 20, 176, base], fill=(28, 30, 52))
    d.rectangle([138, base - 40, 146, base - 20], fill=(28, 30, 52))
    # explosion bursts, kept below the top label
    for ex, ey, r in ((104, base - 24, 12), (164, base - 18, 9)):
        for rr, col in ((r, (255, 120, 20)), (int(r * 0.6), (255, 200, 60)),
                        (int(r * 0.3), (255, 240, 180))):
            d.ellipse([ex - rr, ey - rr, ex + rr, ey + rr], fill=col)
    d.text((8, 6), "OVERNIGHT STRIKE", font=font(SANS_B, 13),
           fill=(255, 255, 255))


def scene_tents_paint(d, w, h):
    """Tents in rain under grey sky."""
    d.rectangle([0, 0, w, h], fill=(96, 108, 122))
    # rain
    for i in range(12):
        rx = 12 + i * 22
        d.line([(rx, 6), (rx - 6, 28)], fill=(200, 210, 225), width=2)
    gy = h - 26
    d.rectangle([0, gy, w, h], fill=(74, 66, 52))
    # tents
    for tx, tw, th, col in ((14, 56, 26, (226, 214, 186)),
                            (84, 66, 32, (200, 190, 164)),
                            (164, 52, 24, (226, 214, 186))):
        d.polygon([(tx, gy), (tx + tw // 2, gy - th), (tx + tw, gy)], fill=col,
                  outline=(60, 54, 44))
    # puddles
    d.ellipse([26, gy + 9, 80, gy + 17], fill=(140, 160, 185))
    d.ellipse([140, gy + 12, 196, gy + 19], fill=(140, 160, 185))


def scene_bracket_paint(d, w, h):
    """Simple bracket lines and a final box."""
    d.rectangle([0, 0, w, h], fill=(245, 238, 220))
    d.rectangle([0, 0, w - 1, h - 1], outline=LIGHT_LINE, width=2)
    for by in (8, 28):
        d.rectangle([12, by, 84, by + 14], outline=INK, width=2)
        d.line([(84, by + 7), (100, by + 7)], fill=INK, width=2)
    d.line([(100, 15), (100, 35)], fill=INK, width=2)
    d.line([(100, 25), (116, 25)], fill=INK, width=2)
    d.rectangle([116, 17, 190, 33], outline=RED, width=2)
    d.text((124, 20), "FINAL", font=font(SANS_B, 11), fill=RED)
    d.text((12, h - 18), "12 TEAMS  •  NOON ET", font=font(SANS_B, 12),
           fill=GREY)


# ---------------------------------------------------------------- page
def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 36  # margin
    R = W - M

    # ---- masthead
    y = 26
    d.text((M, y), "THE SUNDAY EDITION", font=font(SERIF_B, 56), fill=INK)
    y += 68
    rule(d, M, y, R, 3)
    y += 8
    d.text((M, y), "Sunday, 6 December 2026", font=font(SERIF_B, 22), fill=RED)
    d.text((R - 330, y), "World news in one page", font=font(SERIF_I, 20), fill=GREY)
    y += 34
    rule(d, M, y, R, 1, LIGHT_LINE)
    y += 12

    # ---- lead story: SEC final
    ly = y
    ly = kicker(d, M, ly, "Lead story  •  College football")
    d.text((M, ly), "GEORGIA CLOSES THE SEC ERA", font=font(SERIF_B, 38), fill=INK)
    ly += 46
    d.text((M, ly), "WITH A THIRD STRAIGHT CROWN", font=font(SERIF_B, 38), fill=INK)
    ly += 50
    body = ("No. 1 Georgia beat No. 5 Texas 34–17 in Atlanta on Saturday night, "
            "winning the 35th and final SEC championship game. Quarterback "
            "Gunner Stockton threw and ran for touchdowns as the Bulldogs "
            "held off a Texas rally and locked up the No. 1 playoff seed.")
    ly = draw_wrapped(d, (M, ly), body, font(SERIF, 20), R - M, leading=27)
    ly += 6
    ly = source_line(d, M, ly, "Source: Associated Press  •  6 December 2026")
    ly += 8
    scene(img, (M, ly, R, ly + 88), scene_stadium_paint)
    ly += 88
    rule(d, M, ly + 10, R, 2)
    y = ly + 24

    # ---- row 2: two cards
    col_w = (R - M - 24) // 2
    x2 = M + col_w + 24
    row2_h = 218
    # Big Ten card
    cy = y
    cy = kicker(d, M, cy, "Big Ten")
    d.text((M, cy), "HOOSIERS REPEAT", font=font(SERIF_B, 26), fill=INK)
    cy += 32
    cy = draw_wrapped(d, (M, cy),
                      "No. 11 Indiana beat No. 14 UCLA 31–21 in Indianapolis. "
                      "Josh Hoover's 43-yard touchdown pass to Tyler Morris sealed "
                      "a second straight Big Ten title and a playoff berth.",
                      font(SERIF, 17), col_w, leading=22)
    cy += 4
    cy = source_line(d, M, cy, "Source: The Score  •  6 December 2026")
    scene(img, (M, cy + 2, M + col_w, y + row2_h), scene_trophy_paint)
    # ACC card
    cy = y
    cy = kicker(d, x2, cy, "ACC")
    d.text((x2, cy), "WAKE FOREST STUNS MIAMI", font=font(SERIF_B, 26), fill=INK)
    cy += 32
    cy = draw_wrapped(d, (x2, cy),
                      "No. 7 Wake Forest rallied past No. 4 Miami 34–31 in "
                      "Charlotte. Gio Lopez starred, and Connor Calvert's "
                      "45-yard field goal won the final ACC title game — "
                      "the Deacons' second ACC crown.",
                      font(SERIF, 17), col_w, leading=22)
    cy += 4
    cy = source_line(d, x2, cy, "Source: Associated Press  •  6 December 2026")
    scene(img, (x2, cy + 2, x2 + col_w, y + row2_h), scene_field_goal_paint)
    y += row2_h + 14
    rule(d, M, y, R, 2)
    y += 14

    # ---- row 3: three columns
    row3_bottom = H - 46
    col3 = (R - M - 48) // 3
    xs = [M, M + col3 + 24, M + 2 * (col3 + 24)]
    # Tver
    cy = y
    cy = kicker(d, xs[0], cy, "Ukraine  •  Russia")
    d.text((xs[0], cy), "UKRAINE HITS MISSILE-", font=font(SERIF_B, 21), fill=INK)
    cy += 26
    d.text((xs[0], cy), "FUEL PLANT IN RUSSIA", font=font(SERIF_B, 21), fill=INK)
    cy += 30
    cy = draw_wrapped(d, (xs[0], cy),
                      "Ukrainian missiles and drones struck the Redkino "
                      "Experimental Plant in Tver Oblast overnight, with at "
                      "least 10 explosions reported.",
                      font(SERIF, 15), col3, leading=18)
    cy += 4
    cy = source_line(d, xs[0], cy, "Source: The Kyiv Independent")
    cy = source_line(d, xs[0], cy, "6 December 2026")
    scene(img, (xs[0], cy + 2, xs[0] + col3, row3_bottom), scene_night_strike_paint)
    # Gaza
    cy = y
    cy = kicker(d, xs[1], cy, "Middle East")
    d.text((xs[1], cy), "GAZA BRACES FOR", font=font(SERIF_B, 21), fill=INK)
    cy += 26
    d.text((xs[1], cy), "ANOTHER STORM", font=font(SERIF_B, 21), fill=INK)
    cy += 30
    cy = draw_wrapped(d, (xs[1], cy),
                      "Gaza is preparing for a new storm after earlier storms "
                      "affected 220,000 Palestinians and damaged 103,000 "
                      "tents.",
                      font(SERIF, 15), col3, leading=18)
    cy += 4
    cy = source_line(d, xs[1], cy, "Source: TRT World")
    cy = source_line(d, xs[1], cy, "6 December 2026")
    scene(img, (xs[1], cy + 2, xs[1] + col3, row3_bottom), scene_tents_paint)
    # CFP brief
    cy = y
    cy = kicker(d, xs[2], cy, "Coming today")
    d.text((xs[2], cy), "PLAYOFF BRACKET", font=font(SERIF_B, 21), fill=INK)
    cy += 26
    d.text((xs[2], cy), "REVEALED TODAY", font=font(SERIF_B, 21), fill=INK)
    cy += 30
    cy = draw_wrapped(d, (xs[2], cy),
                      "The 12-team College Football Playoff bracket is set "
                      "today, Sunday, at noon Eastern on ESPN.",
                      font(SERIF, 15), col3, leading=18)
    cy += 4
    cy = source_line(d, xs[2], cy, "Source: NBC Sports")
    cy = source_line(d, xs[2], cy, "6 December 2026")
    scene(img, (xs[2], cy + 2, xs[2] + col3, row3_bottom), scene_bracket_paint)
    y = row3_bottom + 12

    # ---- footer
    rule(d, M, y, R, 1, LIGHT_LINE)
    y += 8
    d.text((M, y), "All stories first reported on 6 December 2026. Sources named on each story.",
           font=font(SERIF_I, 15), fill=GREY)
    return img


def main():
    img = build()
    out_dir = "/output" if os.path.isdir("/output") else "."
    out = os.path.join(out_dir, "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, img.size, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
