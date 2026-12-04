#!/usr/bin/env python3
"""Compose the 4 December 2026 world-news broadsheet (1024x1024).

Reads the six event photos and six country flags in assets/ and draws one
broadsheet page: masthead naming the day, a numbers strip, six photo panels
(one per story, each with its origin-country flag and a number badge), an
ALSO ON strip and a DATE CHECK footer. Deterministic: same inputs, same
bytes. Writes entry.png (JPEG bytes) next to this script.
"""

import os

from PIL import Image, ImageDraw, ImageFont, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets")
OUT = os.path.join(HERE, "entry.png")

W = H = 1024
PAPER = (246, 241, 231)
INK = (25, 25, 25)
NAVY = (22, 35, 63)
NAVY_SOFT = (198, 204, 219)
RED = (179, 38, 30)
AMBER_BG = (250, 232, 190)
AMBER_TX = (122, 72, 0)
MUTED = (92, 90, 84)
PANEL_BG = (255, 253, 248)
HAIRLINE = (214, 208, 194)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_TITLE = font("DejaVuSans-Bold.ttf", 40)
F_DATE = font("DejaVuSans-Bold.ttf", 32)
F_DAY = font("DejaVuSans-Bold.ttf", 15)
F_SUB = font("DejaVuSans-Bold.ttf", 13)
F_NUM = font("DejaVuSans-Bold.ttf", 25)
F_CAP = font("DejaVuSans.ttf", 12)
F_KICK = font("DejaVuSans-Bold.ttf", 12)
F_HEAD = font("DejaVuSans-Bold.ttf", 22)
F_BODY = font("DejaVuSans.ttf", 14)
F_BADGE = font("DejaVuSans-Bold.ttf", 15)
F_PILL = font("DejaVuSans-Bold.ttf", 12)
F_ALSO_H = font("DejaVuSans-Bold.ttf", 13)
F_ALSO = font("DejaVuSans.ttf", 13)
F_FOOT = font("DejaVuSans.ttf", 12)
F_FOOT_B = font("DejaVuSans-Bold.ttf", 12)

PANELS = [
    {
        "photo": "kim.jpg", "flag": "kp", "badge": "44 YRS",
        "kicker": "NORTH KOREA · DIPLOMACY",
        "headline": "KIM GOES HOME AT DAWN",
        "body": "Kim Jong Un crosses back into North Korea after his first state visit to China in 44 years. KCNA: ties at a \u201cnew higher stage\u201d.",
        "status": None,
    },
    {
        "photo": "nyse.jpg", "flag": "us", "badge": "+90K",
        "kicker": "UNITED STATES · ECONOMY",
        "headline": "JOBS DAY: THE PRINT THAT MOVES THE FED",
        "body": "November payrolls due 13:30 GMT. Consensus +90,000 jobs; jobless 4.1%. The Fed sets rates five days later.",
        "status": "FORECAST \u2014 DUE 13:30 GMT",
    },
    {
        "photo": "chess.jpg", "flag": "ch", "badge": "5\u20133",
        "kicker": "GENEVA · SPORT",
        "headline": "GAME 9: GUKESH MUST STRIKE BACK",
        "body": "Sindarov leads the world title match 5\u20133 after eight games. Game 9 today, 15:00 CET \u2014 Sindarov has White.",
        "status": "SCHEDULED \u2014 15:00 CET",
    },
    {
        "photo": "rbi.jpg", "flag": "in", "badge": "5.75%",
        "kicker": "INDIA · ECONOMY",
        "headline": "INDIA\u2019S CENTRAL BANK DECIDES TODAY",
        "body": "Governor Malhotra announces at 10:00 IST. 56 of 61 economists expect +25bp to 5.75% as inflation tops 6%.",
        "status": "DUE TODAY \u2014 10:00 IST",
    },
    {
        "photo": "icc.jpg", "flag": "ph", "badge": "100",
        "kicker": "THE HAGUE · JUSTICE",
        "headline": "DUTERTE TRIAL RESUMES TODAY",
        "body": "After Nobel laureate Maria Ressa finished testifying on Thursday, the ICC hears its second witness at 10:00. About 100 witnesses in all.",
        "status": "TODAY \u2014 10:00, THE HAGUE",
    },
    {
        "photo": "pilbara.jpg", "flag": "au", "badge": "1ST TIME",
        "kicker": "AUSTRALIA · ENVIRONMENT",
        "headline": "A SACRED SPRING RUNS DRY",
        "body": "Yindjibarndi Owners report the Bangkangarra spring, near Fortescue\u2019s Solomon iron ore hub, has stopped flowing \u2014 for the first time.",
        "status": None,
    },
]

NUMBERS = [
    ("+90K", "US jobs forecast"),
    ("5\u20133", "Sindarov leads Gukesh"),
    ("5.75%", "RBI rate expected"),
    ("44 YRS", "since Kim\u2019s last state visit"),
    ("87", "NT children in custody, a record"),
]

ALSO_ON = [
    "NBA Cup quarter-finals tip off tonight",
    "NT detention record: 87 children in a day",
    "Flipkart staff share buyback begins",
    "CAT 2026 answer key released in India",
    "Airtel loses 2.4m users; Jio adds 3m",
    "India, Bangladesh open 6th border talks",
]

DATE_CHECK = (
    "DATE CHECK \u2014 left out on purpose: Kyiv mall strike, T\u00fcrkiye quake "
    "M5.5, Nepal toll 5,366, Ethiopia vote, Nobel chair ousted \u2014 all 2\u20133 "
    "Dec, not today."
)
SOURCES = (
    "Sources: Reuters \u00b7 KCNA \u00b7 FIDE \u00b7 Forbes India \u00b7 asiatoday "
    "\u00b7 First Nations News \u2014 4 Dec 2026 events, or due today."
)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_panel(img, x, y, p):
    pw, ph = 322, 368
    draw = ImageDraw.Draw(img)
    draw.rectangle([x, y, x + pw - 1, y + ph - 1], fill=PANEL_BG,
                   outline=HAIRLINE, width=1)
    photo = Image.open(os.path.join(ASSETS, p["photo"])).convert("RGB")
    photo = ImageOps.fit(photo, (pw, 178), Image.LANCZOS)
    img.paste(photo, (x, y))
    # Number badge, top-left of the photo.
    bw = int(draw.textlength(p["badge"], font=F_BADGE)) + 16
    draw.rounded_rectangle([x + 8, y + 8, x + 8 + bw, y + 32],
                           radius=4, fill=RED)
    draw.text((x + 16, y + 11), p["badge"], font=F_BADGE, fill=(255, 255, 255))
    # Origin-country flag, bottom-right of the photo.
    flag = Image.open(os.path.join(ASSETS, "flags", p["flag"] + ".png"))
    fw = 46
    fh = max(18, int(flag.height * fw / flag.width))
    flag = flag.resize((fw, fh), Image.LANCZOS)
    fx, fy = x + pw - fw - 8, y + 178 - fh - 8
    draw.rectangle([fx - 2, fy - 2, fx + fw + 1, fy + fh + 1], fill=(255, 255, 255))
    img.paste(flag, (fx, fy), flag if flag.mode == "RGBA" else None)
    # Text block.
    tx = x + 12
    tw = pw - 24
    draw.text((tx, y + 188), p["kicker"], font=F_KICK, fill=RED)
    head_lines = wrap(draw, p["headline"], F_HEAD, tw)[:2]
    hy = y + 208
    for line in head_lines:
        draw.text((tx, hy), line, font=F_HEAD, fill=INK)
        hy += 26
    body_lines = wrap(draw, p["body"], F_BODY, tw)[:4]
    by = hy + 6
    for line in body_lines:
        draw.text((tx, by), line, font=F_BODY, fill=(48, 48, 48))
        by += 18
    if p["status"]:
        sw = int(draw.textlength(p["status"], font=F_PILL)) + 16
        sy = y + ph - 34
        draw.rounded_rectangle([tx, sy, tx + sw, sy + 24], radius=12,
                               fill=AMBER_BG)
        draw.text((tx + 8, sy + 5), p["status"], font=F_PILL, fill=AMBER_TX)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    # Masthead.
    draw.rectangle([0, 0, W - 1, 103], fill=NAVY)
    draw.text((20, 14), "THE WORLD IN ONE PAGE", font=F_TITLE, fill=(255, 255, 255))
    draw.text((22, 70), "6 STORIES \u00b7 6 REGIONS \u00b7 12 EVENTS \u2014 EVERYTHING THAT "
              "HAPPENED, OR IS DUE, TODAY", font=F_SUB, fill=NAVY_SOFT)
    day = "FRIDAY"
    date = "4 DECEMBER 2026"
    draw.text((W - 20 - draw.textlength(day, font=F_DAY), 16), day,
              font=F_DAY, fill=NAVY_SOFT)
    draw.text((W - 20 - draw.textlength(date, font=F_DATE), 38), date,
              font=F_DATE, fill=(255, 255, 255))
    # Numbers strip.
    draw.rectangle([0, 104, W - 1, 167], fill=(255, 255, 255))
    draw.line([0, 167, W - 1, 167], fill=HAIRLINE, width=1)
    cw = W / len(NUMBERS)
    for i, (num, cap) in enumerate(NUMBERS):
        cx = i * cw + cw / 2
        draw.text((cx - draw.textlength(num, font=F_NUM) / 2, 114), num,
                  font=F_NUM, fill=NAVY)
        draw.text((cx - draw.textlength(cap, font=F_CAP) / 2, 144), cap,
                  font=F_CAP, fill=MUTED)
        if i:
            draw.line([i * cw, 114, i * cw, 158], fill=HAIRLINE, width=1)
    # Panels: 3 columns x 2 rows.
    xs = [17, 351, 685]
    ys = [176, 552]
    for i, p in enumerate(PANELS):
        draw_panel(img, xs[i % 3], ys[i // 3], p)
    # ALSO ON strip.
    draw.text((17, 926), "ALSO ON \u2014 4 DECEMBER", font=F_ALSO_H, fill=NAVY)
    for i, item in enumerate(ALSO_ON):
        col, row = i % 3, i // 3
        ix = xs[col]
        iy = 946 + row * 18
        draw.text((ix, iy), "\u2022  " + item, font=F_ALSO, fill=(48, 48, 48))
    # Footer.
    draw.line([17, 982, W - 17, 982], fill=HAIRLINE, width=1)
    draw.text((17, 988), DATE_CHECK, font=F_FOOT, fill=(48, 48, 48))
    draw.text((17, 1004), SOURCES, font=F_FOOT, fill=MUTED)
    img.save(OUT, "JPEG", quality=82, optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
