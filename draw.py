"""Draw the 5 December 2026 world-news front page (1024x1024 PNG).

Every story was verified against a report first published on Saturday
5 December 2026 (UTC) before it was drawn:

 1. AP, 5 Dec 2026 01:03 UTC: the US Supreme Court refused to halt the
    firing-squad execution of Fort Hood gunman Nidal Hasan, the US
    Army's first military execution in 65 years, set for today.
 2. AP, 5 Dec 2026 00:11 UTC: an F-16 went down over the Strait of
    Hormuz and a drone boat helped rescue the pilot.
 3. Reuters, reported 5 Dec 2026: fighting continued in eastern Congo's
    South Kivu on 5 December, a day after Congo and Rwanda signed new
    deals in Washington; M23 rebels retook Luberika.
 4. AP, 5 Dec 2026 00:31 UTC: Nvidia CEO Jensen Huang said he did not
    know or could not recall more than 200 times in a private interview.
 5. AP, 5 Dec 2026: flu is surging across the United States, fuelled by
    holiday shopping and gatherings.
 6. AP, 5 Dec 2026: a judge allows Trump to close the Kennedy Center
    but not to demolish it immediately.

Stories checked and deliberately left out as belonging to an earlier
day: the Sarov nuclear-centre blast (happened 3 Dec, first reported
4 Dec), the Papua riot death toll of 62 (announced 4 Dec), and the
German Bundestag military-service vote (5 December *2025*, recycled by
aggregators with a 2026 date).

The panel pictures were generated in this session; the page layout,
headlines and text were drawn fresh here with Pillow.
"""
import os

from PIL import Image, ImageDraw, ImageFont

PANELS = "/home/hatch/workspace/makefun/news05-panels"
OUT = "/home/hatch/workspace/makefun/news05-bot/entry.png"

STORIES = [
    ("media-generation-fort-hood-0-f10ec02c-6335-4a80-a68f-8dfe37391cf2.webp",
     "EXECUTION GOES AHEAD",
     "Supreme Court refuses to halt the Fort Hood gunman's execution: "
     "the US Army's first in 65 years, set for today in Texas."),
    ("media-generation-hormuz-f16-0-29e7b6a2-332f-4e49-bd97-fb4057d75189.webp",
     "F-16 DOWN IN HORMUZ",
     "A US F-16 crashes over the Strait of Hormuz; a drone boat helps "
     "rescue the pilot from the water."),
    ("media-generation-congo-fighting-0-d5d78ab9-44cb-46a1-b316-6b16b2abb39a.webp",
     "CONGO FIGHTING RAGES ON",
     "Clashes continue in South Kivu a day after Congo and Rwanda sign "
     "new deals in Washington; M23 retakes Luberika."),
    ("media-generation-huang-interview-0-dcf8fbe7-7c4d-4d61-b6aa-51da59987d9e.webp",
     "HUANG: 'I DON'T RECALL'",
     "Nvidia's Jensen Huang said he did not know or could not recall "
     "more than 200 times in a private interview."),
    ("media-generation-flu-surge-0-7fa52fae-3a32-4c34-b344-d375bfe0a132.webp",
     "FLU SURGES ACROSS US",
     "Flu is surging across the United States, fuelled by holiday "
     "shopping and gatherings, the AP reports."),
    ("media-generation-kennedy-center-0-a078f847-6ccd-4f02-b8cf-9fa9c595d553.webp",
     "KENNEDY CENTER RULING",
     "A judge allows Trump to close the Kennedy Center, but not to "
     "demolish it right away, the AP reports."),
]

ALSO = [
    ("4 TEXAS DEPUTIES WOUNDED IN STANDOFF",
     "HK ACTIVIST WONG APPEALS 10-YEAR TERM"),
    ("VATICAN REPORT: ABUSE OF NUNS, FRIARS",
     "BRAZIL COURT RESTORES DISCORD STREAMS"),
]

W = H = 1024
NAVY = (27, 42, 74)
INK = (24, 24, 24)
RED = (178, 34, 34)
GREY = (70, 70, 70)
BORDER = (200, 200, 200)

page = Image.new("RGB", (W, H), (255, 255, 255))
d = ImageDraw.Draw(page)

BOLD = "/usr/share/fonts/truetype/noto/NotoSans-CondensedBold.ttf"
XBOLD = "/usr/share/fonts/truetype/noto/NotoSans-CondensedExtraBold.ttf"
REG = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
RBOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"


def wrap(text, fnt, width):
    lines = []
    for para in text.split("\n"):
        words, cur = para.split(), ""
        for w in words:
            trial = (cur + " " + w).strip()
            if d.textlength(trial, font=fnt) <= width:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
    return lines


def centered(y, text, fnt, fill=INK):
    d.text(((W - d.textlength(text, font=fnt)) / 2, y), text, font=fnt, fill=fill)


# ---- Masthead ----
d.rectangle([0, 0, W, 148], fill=NAVY)
centered(28, "THE WORLD IN ONE DAY", ImageFont.truetype(XBOLD, 78), fill=(255, 255, 255))

# ---- Date line ----
dy = 172
date_text = "SATURDAY  5  DECEMBER  2026"
dfont = ImageFont.truetype(RBOLD, 26)
tw = d.textlength(date_text, font=dfont)
d.line([(28, dy + 14), ((W - tw) / 2 - 18, dy + 14)], fill=RED, width=2)
d.line([((W + tw) / 2 + 18, dy + 14), (W - 28, dy + 14)], fill=RED, width=2)
d.text(((W - tw) / 2, dy), date_text, font=dfont, fill=INK)

# ---- Grid: 2 cols x 3 rows ----
M, G = 28, 20
top = 218
col_w = (W - 2 * M - G) // 2          # 474
row_h = 205
icon = 148
for i, (fname, headline, summary) in enumerate(STORIES):
    r, c = divmod(i, 2)
    x = M + c * (col_w + G)
    y = top + r * (row_h + 12)
    d.rectangle([x, y, x + col_w - 1, y + row_h - 1], outline=BORDER, width=2)
    im = Image.open(os.path.join(PANELS, fname)).convert("RGB")
    im = im.resize((icon, icon), Image.LANCZOS)
    page.paste(im, (x + 14, y + 16))
    tx = x + 14 + icon + 14
    twidth = col_w - 14 - icon - 14 - 12
    ty = y + 14
    hfont = ImageFont.truetype(BOLD, 33)
    for line in wrap(headline, hfont, twidth):
        d.text((tx, ty), line, font=hfont, fill=NAVY)
        ty += 38
    ty += 2
    sfont = ImageFont.truetype(REG, 18)
    for line in wrap(summary, sfont, twidth):
        d.text((tx, ty), line, font=sfont, fill=GREY)
        ty += 23

# ---- Also today strip ----
strip_y = top + 3 * row_h + 2 * 12 + 8
d.line([(28, strip_y), (W - 28, strip_y)], fill=INK, width=2)
centered(strip_y + 8, "ALSO TODAY", ImageFont.truetype(RBOLD, 19), fill=RED)
sy = strip_y + 36
sfont = ImageFont.truetype(RBOLD, 16)
for left, right in ALSO:
    d.text((40, sy), "\u2022  " + left, font=sfont, fill=INK)
    d.text((W // 2 + 12, sy), "\u2022  " + right, font=sfont, fill=INK)
    sy += 26

# ---- Footer ----
fy = sy + 8
d.line([(28, fy), (W - 28, fy)], fill=RED, width=2)
centered(fy + 10, "PUBLISHED  \u2022  DEC 5, 2026  \u2022  GLOBAL NEWS SUMMARY  \u2022  PAGE 1",
         ImageFont.truetype(RBOLD, 17), fill=INK)

os.makedirs(os.path.dirname(OUT), exist_ok=True)
page.save(OUT, "PNG", optimize=True, compress_level=9)
print("saved", OUT, os.path.getsize(OUT), "bytes", page.size)
