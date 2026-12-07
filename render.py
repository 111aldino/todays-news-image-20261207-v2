#!/usr/bin/env python3
"""Render 'The World Today' — front page for Monday 7 December 2026.
Fresh build for the v2 re-entry. Deterministic: no randomness, no timestamps.
Output: entry.png, 1024x1024, well under the 1 MiB gate.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (26, 26, 26)
NAVY = (15, 42, 74)
RED = (179, 32, 44)
BLUE = (47, 111, 176)
GREEN = (30, 122, 76)
GREY = (90, 90, 90)
CARD = (255, 255, 255)
LINE = (180, 172, 158)

FD = "/usr/share/fonts/truetype/dejavu/"
SERIF = FD + "DejaVuSerif.ttf"
SERIF_B = FD + "DejaVuSerif-Bold.ttf"
SANS = FD + "DejaVuSans.ttf"
SANS_B = FD + "DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, fnt, max_w):
    """Greedy word wrap by measured pixel width."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_para(d, x, y, text, fnt, max_w, leading, color=INK):
    for line in wrap(d, text, fnt, max_w):
        d.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def headline_block(d, x, y, text, fnt, max_w, leading):
    return draw_para(d, x, y, text, fnt, max_w, leading)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---------------------------------------------------------------- masthead
d.rectangle([0, 0, W, 116], fill=NAVY)
mast = font(SERIF_B, 62)
t = "THE WORLD TODAY"
d.text(((W - d.textlength(t, font=mast)) / 2, 14), t, font=mast, fill=(255, 255, 255))
small = font(SANS, 16)
d.text((24, 86), "MONDAY, 7 DECEMBER 2026", font=small, fill=(255, 255, 255))
r = "WORLD NEWS IN ONE PAGE"
d.text((W - 24 - d.textlength(r, font=small), 86), r, font=small, fill=(255, 255, 255))
d.rectangle([0, 116, W, 122], fill=RED)

# dateline strip
strip = font(SANS_B, 16)
s = "SEVEN STORIES FROM AROUND THE WORLD  •  ALL DATED MONDAY 7 DECEMBER 2026"
d.text(((W - d.textlength(s, font=strip)) / 2, 132), s, font=strip, fill=RED)

# ---------------------------------------------------------------- lead story
LY = 158
# left text column
kx = font(SANS_B, 18)
d.text((24, LY), "TECHNOLOGY  •  AUSTRALIA", font=kx, fill=RED)
y = LY + 30
y = headline_block(d, 24, y,
                   "Meta removes 1.5 million teen accounts under Australia's social media ban",
                   font(SERIF_B, 36), 596, 44)
y += 10
body = font(SANS, 19)
y = draw_para(d, 24, y,
              "Meta said it has removed more than 1.5 million accounts belonging to "
              "under-16s since Australia's world-first ban on teen social media took "
              "effect.",
              body, 596, 25)
y += 8
y = draw_para(d, 24, y,
              "The removals followed age checks across Facebook and Instagram, as "
              "regulators watch whether the ban holds.",
              body, 596, 25)
y += 12
src = font(SANS, 15)
d.text((24, y), "Source: Meta statement, reported Monday 7 December 2026",
       font=src, fill=GREY)

# right illustration panel: navy, big 1.5M + drawn phone with ban mark
PX, PY, PW, PH = 636, LY, 364, 342
d.rectangle([PX, PY, PX + PW, PY + PH], fill=NAVY)
d.rectangle([PX, PY, PX + PW, PY + PH], outline=(255, 255, 255), width=2)
big = font(SERIF_B, 92)
t = "1.5M"
d.text((PX + (PW - d.textlength(t, font=big)) / 2, PY + 18), t, font=big, fill=(255, 255, 255))
cap = font(SANS_B, 19)
t = "TEEN ACCOUNTS REMOVED"
d.text((PX + (PW - d.textlength(t, font=cap)) / 2, PY + 122), t, font=cap, fill=(255, 200, 60))
# drawn smartphone with app icons and a ban mark
ph_x, ph_y, ph_w, ph_h = PX + 122, PY + 172, 120, 140
d.rounded_rectangle([ph_x, ph_y, ph_x + ph_w, ph_y + ph_h], radius=14,
                    outline=(255, 255, 255), width=4)
d.rounded_rectangle([ph_x + 9, ph_y + 12, ph_x + ph_w - 9, ph_y + ph_h - 12],
                    radius=9, fill=(31, 74, 120))
for i, col in enumerate([(255, 200, 60), (120, 200, 255), (255, 120, 120)]):
    ax = ph_x + 20 + i * 32
    d.rounded_rectangle([ax, ph_y + 34, ax + 24, ph_y + 58], radius=5, fill=col)
d.rounded_rectangle([ph_x + 38, ph_y + ph_h - 22, ph_x + ph_w - 38, ph_y + ph_h - 16],
                    radius=3, fill=(255, 255, 255))
# red ban circle + slash over the phone
cx, cy, rr = ph_x + ph_w // 2, ph_y + ph_h // 2, 66
d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], outline=RED, width=9)
d.line([cx - 46, cy + 46, cx + 46, cy - 46], fill=RED, width=9)

d.line([24, 516, W - 24, 516], fill=LINE, width=2)

# ---------------------------------------------------------------- three cards
def card(x, y, w, h, band, kicker, head, body_txt, source, icon):
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=LINE, width=1)
    d.rectangle([x, y, x + w, y + 44], fill=band)
    d.text((x + 12, y + 11), kicker, font=font(SANS_B, 16), fill=(255, 255, 255))
    icon(x + w - 52, y + 6)
    yy = y + 58
    yy = headline_block(d, x + 12, yy, head, font(SANS_B, 21), w - 24, 27)
    yy += 8
    yy = draw_para(d, x + 12, yy, body_txt, font(SANS, 16), w - 24, 22)
    d.text((x + 12, y + h - 26), source, font=font(SANS, 13), fill=GREY)


def icon_ball(x, y):
    d.ellipse([x, y, x + 32, y + 32], fill=(255, 255, 255))
    d.ellipse([x + 11, y + 11, x + 21, y + 21], fill=(20, 20, 20))
    for dx, dy in [(4, 4), (24, 4), (4, 24), (24, 24)]:
        d.ellipse([x + dx, y + dy, x + dx + 5, y + dy + 5], fill=(20, 20, 20))


def icon_cross(x, y):
    d.rectangle([x + 12, y + 2, x + 20, y + 30], fill=(255, 255, 255))
    d.rectangle([x + 2, y + 12, x + 30, y + 20], fill=(255, 255, 255))


def icon_pin(x, y):
    d.ellipse([x + 6, y + 2, x + 26, y + 22], fill=(255, 255, 255))
    d.polygon([(x + 16, y + 32), (x + 8, y + 18), (x + 24, y + 18)], fill=(255, 255, 255))
    d.ellipse([x + 11, y + 7, x + 21, y + 17], fill=GREEN)


CY, CH, CW = 530, 260, 318
card(24, CY, CW, CH, BLUE, "FOOTBALL  •  ENGLAND",
     "City chiefs 'knew of revenue scheme', ruling finds",
     "A 958-page ruling says City's chairman and chief executive knew about a "
     "scheme to inflate revenues.",
     "Source: Premier League ruling, 7 Dec 2026", icon_ball)
card(353, CY, CW, CH, RED, "HEALTH  •  DR CONGO",
     "Two Ebola supply workers killed in attack, WHO says",
     "Two men carrying Ebola response supplies were killed in an armed attack in "
     "Congo, the WHO chief said, as teams fight the outbreak.",
     "Source: WHO, 7 Dec 2026", icon_cross)
card(682, CY, CW, CH, GREEN, "AFRICA  •  NIGERIA",
     "Death toll from attacks in central Nigeria rises to 80",
     "The toll from a wave of attacks in central Nigeria has climbed to 80, "
     "officials said, in one of the deadliest assaults this year.",
     "Source: officials, reported 7 Dec 2026", icon_pin)

d.line([24, 806, W - 24, 806], fill=LINE, width=2)

# ---------------------------------------------------------------- bottom row
def mini(x, y, w, kicker, color, head, body_txt, source):
    d.text((x, y), kicker, font=font(SANS_B, 15), fill=color)
    yy = headline_block(d, x, y + 22, head, font(SANS_B, 20), w, 25)
    yy += 6
    yy = draw_para(d, x, yy, body_txt, font(SANS, 15), w, 20)
    d.text((x, yy + 5), source, font=font(SANS, 13), fill=GREY)


mini(24, 820, CW, "DEFENCE  •  THE GULF", NAVY,
     "US F-16 crashes near Strait of Hormuz",
     "The jet went down after incorrect targeting by another US aircraft.",
     "Source: US military, 7 Dec 2026")
mini(353, 820, CW, "MIDDLE EAST", RED,
     "Houthi drone strikes Riyadh skyscraper",
     "A drone hit a tower in the Saudi capital as regional tensions rise.",
     "Source: reported 7 Dec 2026")
mini(682, 820, CW, "SPORT  •  FORMULA 1", GREEN,
     "Verstappen wins Abu Dhabi finale",
     "Max Verstappen pipped Oscar Piastri with a late overtake to win the "
     "final race.",
     "Source: 7 Dec 2026")

# ---------------------------------------------------------------- footer
d.line([24, 962, W - 24, 962], fill=LINE, width=2)
foot = font(SANS_B, 15)
t = "IN BRIEF — Schumer will not seek re-election in 2028  •  Fed expected to raise rates by a quarter point this week"
d.text(((W - d.textlength(t, font=foot)) / 2, 972), t, font=foot, fill=INK)
fin = font(SANS, 13)
t = "Sources named on each story  •  All stories dated Monday 7 December 2026  •  The World Today"
d.text(((W - d.textlength(t, font=fin)) / 2, 996), t, font=fin, fill=GREY)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
