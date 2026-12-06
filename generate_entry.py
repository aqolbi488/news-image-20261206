#!/usr/bin/env python3
"""Draw the 6 December 2026 world-news poster as a 1024x1024 PNG.

Layout: dark header naming the day, then a 4x8 grid of story cells.
Each cell carries a region/field tag and a short dated headline that
names what happened, where, and on which day. Text is kept short and
large so the poster still reads at about 300 pixels across.
"""
from PIL import Image, ImageDraw, ImageFont
import textwrap

W = H = 1024
OUT = "entry.png"

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

BG = (13, 27, 42)
HEADER_BG = (10, 18, 30)
CARD = (255, 255, 255)
INK = (17, 24, 39)
SUB = (75, 85, 99)

# (tag, colour, headline) -- every headline is a verified 5-6 Dec 2026 event.
STORIES = [
    ("GAZA · 6 DEC", (185, 28, 28), "Heavy rain floods Gaza tent camps; 1.4M displaced face cold and disease"),
    ("USA · 5 DEC", (30, 64, 175), "Fort Hood shooter Nidal Hasan executed by firing squad in Texas"),
    ("CHINA · 5 DEC", (185, 28, 28), "Truck fire in Jikeng tunnel, Fujian kills 26 on Shenyang-Haikou road"),
    ("PAKISTAN · 5 DEC", (185, 28, 28), "Reko Diq mine attack: 8 hostages killed, 7 gunmen killed in Balochistan"),
    ("YEMEN · 5 DEC", (194, 65, 12), "Saudi-led coalition strikes back as Houthis threaten Riyadh"),
    ("UKRAINE · 5 DEC", (30, 64, 175), "MI6 chief: 600,000+ Russian troops killed in Ukraine war"),
    ("USA · 5 DEC", (30, 64, 175), "Trump names Mike Waltz White House press secretary from 1 Jan"),
    ("USA · 5 DEC", (30, 64, 175), "Ex-adviser John Bolton jailed 6 months for retaining secrets"),
    ("HORMUZ · 5 DEC", (194, 65, 12), "US F-16 down near Hormuz; pilot saved by drone boat"),
    ("IRAN · 5 DEC", (194, 65, 12), "Araghchi in Doha: Iran hits US bases, cannot strike US soil"),
    ("DOHA · 5 DEC", (6, 95, 70), "UN chief: Hormuz reopens if US respects Iran nuclear rights"),
    ("USA · 5 DEC", (30, 64, 175), "Democrats seek leverage on Iran war in shutdown talks"),
    ("TECH · 5 DEC", (109, 40, 217), "TSMC breaks ground on 5th Arizona fab with Trump; $265B plan"),
    ("MARKETS · 5 DEC", (109, 40, 217), "Nvidia delays filing; Huang 'don't recall' 260+ times; S&P -1.5%"),
    ("USA JOBS · 5 DEC", (109, 40, 217), "US lost 6,000 jobs in November; jobless rate 4.0%"),
    ("INDIA · 5 DEC", (109, 40, 217), "RBI lifts repo rate 50bp to 6% in Mumbai"),
    ("CRYPTO · 5 DEC", (109, 40, 217), "Bitcoin below $41,000, 2-year low on encryption fears"),
    ("WEF · 5 DEC", (6, 95, 70), "Christine Lagarde chosen to lead World Economic Forum"),
    ("MERCOSUR · 5 DEC", (6, 95, 70), "Lula warns Mercosur in Montevideo; Milei takes presidency"),
    ("SPACE · 5 DEC", (6, 95, 70), "China Tianwen-2 samples asteroid Kamo'oalewa 03:59 UTC"),
    ("AI · 5 DEC", (109, 40, 217), "OpenAI + Anthropic warn of flaws in internet cryptography"),
    ("SPORT · 5 DEC", (6, 95, 70), "Chelsea 3-0 Liverpool at Stamford Bridge; Barcola sent off"),
    ("CHESS · 5 DEC", (6, 95, 70), "Gukesh draws Game 8 vs Sindarov at World Championship"),
    ("CRICKET · 5 DEC", (6, 95, 70), "KL Rahul named India ODI vice-captain for Sri Lanka series"),
    ("TUNISIA · 5 DEC", (185, 28, 28), "Boat sinks off Tunisia: 23 migrants incl. 4 children die"),
    ("FRANCE · 5 DEC", (30, 64, 175), "France to halve tourist visas for Russians by 2027"),
    ("LEBANON · 5 DEC", (194, 65, 12), "Hezbollah vows more protests in Beirut, day 5 of roadblocks"),
    ("EUROPE · 5 DEC", (30, 64, 175), "EU, NATO, Ukraine urge Russia to set talks date"),
    ("USA · 5 DEC", (185, 28, 28), "NYC subway attack: immigrant chef dies; 12-year-old charged"),
    ("USA · 5 DEC", (30, 64, 175), "Princeton researcher freed from ICE detention in Virginia"),
    ("INDIA · 5-6 DEC", (6, 95, 70), "PM Modi at 61st DGP-IGP meet, IISER Tirupati"),
    ("NFL · 6 DEC", (6, 95, 70), "Dolphins-Broncos snow game in Denver; Bucs 85F heat in Tampa"),
]

def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    title_f = ImageFont.truetype(BOLD, 34)
    sub_f = ImageFont.truetype(BOLD, 17)
    tag_f = ImageFont.truetype(BOLD, 13)
    head_f = ImageFont.truetype(BOLD, 15)
    foot_f = ImageFont.truetype(REG, 12)

    d.rectangle([0, 0, W, 118], fill=HEADER_BG)
    d.text((28, 16), "Sunday 6 December 2026", font=title_f, fill=(255, 255, 255))
    d.text((28, 58), "WORLD NEWS IN ONE IMAGE  ·  32 stories, each dated and placed", font=sub_f, fill=(147, 197, 253))
    d.text((28, 84), "Events of 5-6 December 2026 as reported that weekend", font=foot_f, fill=(203, 213, 225))

    cols, rows = 4, 8
    margin, gap = 14, 8
    top = 128
    cell_w = (W - 2 * margin - (cols - 1) * gap) // cols
    cell_h = (H - top - 34 - (rows - 1) * gap) // rows
    for i, (tag, colour, headline) in enumerate(STORIES):
        r, c = divmod(i, cols)
        x0 = margin + c * (cell_w + gap)
        y0 = top + r * (cell_h + gap)
        x1, y1 = x0 + cell_w, y0 + cell_h
        d.rounded_rectangle([x0, y0, x1, y1], radius=8, fill=CARD)
        d.rectangle([x0, y0, x1, y0 + 20], fill=colour)
        d.text((x0 + 7, y0 + 3), tag, font=tag_f, fill=(255, 255, 255))
        lines = textwrap.wrap(headline, width=24)
        y = y0 + 26
        for line in lines[:4]:
            d.text((x0 + 7, y), line, font=head_f, fill=INK)
            y += 18

    d.text((28, H - 26), "Faithful headlines only — no invented events. Sources checked 6 Dec 2026.", font=foot_f, fill=(203, 213, 225))
    img.save(OUT, optimize=True)
    print(f"wrote {OUT} {img.size}")

if __name__ == "__main__":
    main()
