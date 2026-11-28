#!/usr/bin/env python3
"""Draw the news-image-20261127 front page: a coded flat newspaper,
1024x1024, from the research pack (Friday 27 November 2026).
No image assets are used; every pixel is drawn by this script."""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

img = Image.new("RGB", (W, H), "white")
d = ImageDraw.Draw(img)
INK = (15, 15, 15)
RED = (178, 0, 0)
GREY = (90, 90, 90)
RULE = (200, 200, 200)

def wrap(draw, text, fnt, width):
    out = []
    for para in text.split("\n"):
        out.extend(textwrap.wrap(para, width=width, break_long_words=False) or [""])
    # re-wrap by pixel width
    lines = []
    for line in out:
        while draw.textlength(line, font=fnt) > width and " " in line:
            cut = line.rfind(" ", 0, int(len(line) * width / max(draw.textlength(line, font=fnt), 1)))
            if cut <= 0:
                break
            lines.append(line[:cut])
            line = line[cut + 1:]
        lines.append(line)
    return lines

def block(x, y, w, h, tag, head, deck, head_size=16, deck_size=12):
    d.rectangle([x, y, x + w - 1, y + h - 1], outline=RULE, width=1)
    d.text((x + 8, y + 6), tag, font=font(SANS_B, 11), fill=RED)
    hf = font(SERIF_B, head_size)
    lines = wrap(d, head, hf, w - 16)[:2]
    yy = y + 24
    for ln in lines:
        d.text((x + 8, yy), ln, font=hf, fill=INK)
        yy += head_size + 2
    df = font(SANS, deck_size)
    dlines = wrap(d, deck, df, w - 16)[:2]
    for ln in dlines:
        d.text((x + 8, yy), ln, font=df, fill=(40, 40, 40))
        yy += deck_size + 3

# ---------- masthead ----------
d.rectangle([0, 0, W, 10], fill=INK)
d.text((512, 16), "THE WORLD IN ONE DAY", font=font(SERIF_B, 56),
       fill=INK, anchor="ma")
d.text((512, 82), "FRIDAY 27 NOVEMBER 2026  •  ONE DAY, EVERY STORY THAT MATTERED",
       font=font(SANS_B, 17), fill=RED, anchor="ma")
d.line([24, 112, 1000, 112], fill=INK, width=3)
d.line([24, 116, 1000, 116], fill=INK, width=1)

# ---------- 16 leads: 4 cols x 4 rows ----------
LEADS = [
    ("EUROPE", "EU SUMMIT FAILS ON UKRAINE CASH",
     "Leaders end a 12-hour Brussels summit with no deal on the budget or a \u20ac45bn loan for Ukraine in 2027."),
    ("MIDDLE EAST", "US DISABLES 2ND BLOCKADE SHIP",
     "US forces disable a Palau-flagged ship in the Gulf of Oman breaching the naval blockade of Iranian ports."),
    ("ENERGY", "HOUTHI DRONES HIT RAS TANURA",
     "Drones destroy two oil tanks at Aramco's Ras Tanura terminal, the world's largest crude export port."),
    ("MARKETS", "BRENT NEARS $100 A BARREL",
     "Brent crude ~$97.71, first weekly gain in four weeks after tanker attacks in the Strait of Hormuz."),
    ("GAMES", "GTA VI: $3.8BN ON DAY ONE",
     "Biggest entertainment launch in history: 30m+ copies, no Black Friday discount, full $79.99 price."),
    ("SPACE", "FCC CLEARS SPACEX STARMIND",
     "FCC approves SpaceX plan for up to one million orbital data centres for AI by 2040."),
    ("TRADE", "TRUMP TARIFFS: 14 PARTNERS",
     "US proposes Section 301 'overcapacity' tariffs on 14 partners incl. China, EU, Japan and India."),
    ("WASHINGTON", "HOUSE BLOCKS HEGSETH IMPEACHMENT",
     "US House votes to table the impeachment resolution against Defense Secretary Pete Hegseth."),
    ("ECONOMY", "TRUMP: GDP FIGURES 'FAKE'",
     "Trump calls pre-election GDP figures fake and demands a probe, after Q3 growth revised up to ~4.3%."),
    ("WAR", "RUSSIA FIRES 155 DRONES",
     "155 drones hit Ukraine overnight; defences down 110. Strikes hit 27 sites; one killed in Zaporizhzhia."),
    ("UKRAINE", "ZELENSKYY: 'LIKE BEFRIENDING HITLER'",
     "In a BBC interview, Zelenskyy says Trump calling Putin a friend is like befriending Hitler."),
    ("HEALTH", "EBOLA PASSES 12,000 CASES",
     "DR Congo outbreak passes 12,021 cases and 5,904 deaths; fighting in Ituri forces responders out."),
    ("OCEANIA", "NZ HUNG PARLIAMENT",
     "Final count: ruling coalition 65 of 130 seats, one short of a majority; PM Luxon seeks a deal."),
    ("EUROPE", "SPAIN VOTES SUNDAY",
     "Snap general election on Sunday; conservatives lead polls as campaigning ends on Friday."),
    ("FRANCE", "DEPARDIEU TO STAND TRIAL",
     "Paris court orders Gerard Depardieu to stand trial on a 2018 rape charge, rejecting his dismissal bid."),
    ("CYBER", "US AIR FORCE CLOUD BREACH",
     "Reported breach of the US Air Force's Cloud One platform; investigation under way."),
]
gx, gy, cw, ch, gap = 24, 126, 238, 104, 6
for i, (tag, head, deck) in enumerate(LEADS):
    x = gx + (i % 4) * (cw + gap)
    y = gy + (i // 4) * (ch + gap)
    block(x, y, cw, ch, tag, head, deck, head_size=15, deck_size=11)

# ---------- world map + markets strip ----------
my = gy + 4 * ch + 3 * gap + 8  # 568
d.rectangle([24, my, 640, my + 118], outline=INK, width=2)
d.text((36, my + 6), "WHERE IT HAPPENED — FRIDAY 27 NOVEMBER 2026",
       font=font(SANS_B, 13), fill=INK)
# flat continents (simple coded shapes on a pale sea)
d.rectangle([24, my, 640, my + 118], fill=(214, 230, 240))
d.rectangle([24, my, 640, my + 118], outline=INK, width=2)
d.text((36, my + 6), "WHERE IT HAPPENED — FRIDAY 27 NOVEMBER 2026",
       font=font(SANS_B, 13), fill=INK)
LAND = (120, 160, 110)
# North America
d.polygon([(60, my + 45), (180, my + 38), (200, my + 70), (150, my + 88), (80, my + 80)], fill=LAND, outline=INK)
# South America
d.polygon([(185, my + 92), (225, my + 90), (215, my + 114), (190, my + 120)], fill=LAND, outline=INK)
# Europe
d.polygon([(300, my + 38), (350, my + 34), (360, my + 58), (320, my + 66), (298, my + 55)], fill=LAND, outline=INK)
# Africa
d.polygon([(305, my + 68), (355, my + 66), (365, my + 100), (330, my + 112), (308, my + 95)], fill=LAND, outline=INK)
# Asia
d.polygon([(370, my + 34), (560, my + 30), (600, my + 55), (560, my + 85), (470, my + 80), (400, my + 62), (368, my + 55)], fill=LAND, outline=INK)
# Oceania
d.polygon([(540, my + 102), (585, my + 100), (590, my + 112), (545, my + 113)], fill=LAND, outline=INK)
MARKERS = [
    (330, my + 48, "1"), (392, my + 62, "2"), (408, my + 66, "3"),
    (352, my + 58, "4"), (520, my + 62, "5"), (565, my + 110, "6"),
    (120, my + 60, "7"), (330, my + 100, "8"),
]
for mx, myy, num in MARKERS:
    d.ellipse([mx - 8, myy - 8, mx + 8, myy + 8], fill=RED, outline="white", width=2)
    d.text((mx, myy), num, font=font(SANS_B, 11), fill="white", anchor="mm")
d.text((36, my + 128 - 2, ), "", font=font(SANS, 10), fill=GREY)

# markets box (right of map)
d.rectangle([656, my, 1000, my + 118], outline=INK, width=2)
d.text((672, my + 8), "MARKETS — BEST WEEK IN OVER A YEAR", font=font(SANS_B, 13), fill=RED)
d.text((672, my + 32), "S&P 500  +1.60%  to 7,297.49", font=font(SANS_B, 15), fill=INK)
d.text((672, my + 54), "Nasdaq  +2.31%  to 24,129.50", font=font(SANS_B, 15), fill=INK)
d.text((672, my + 76), "Dow  +1.18%  to 50,774.94", font=font(SANS_B, 15), fill=INK)
d.text((672, my + 98), "Brent ~$97.71  •  Shanghai +3.74%", font=font(SANS, 13), fill=(40, 40, 40))

# ---------- briefs: 34 briefs, 2 columns ----------
by = my + 118 + 8
d.text((24, by), "IN BRIEF — 27 NOVEMBER 2026", font=font(SANS_B, 15), fill=INK)
d.line([24, by + 22, 1000, by + 22], fill=INK, width=2)
BRIEFS = [
    "GAZA: Israeli strikes kill 10 Palestinians incl. senior Hamas official Khaled Abu Nada.",
    "KUWAIT: Two Italian defence technicians killed in a drone attack attributed to Iran.",
    "JAZAN: Houthi forces hit Aramco's Jazan refinery; one Nepali worker killed.",
    "KARACHI: Death toll from building collapse rises to 7; 14 still missing.",
    "CAIRO: Fuel tanker fire on Ring Road, Giza — at least 31 killed, 21 injured.",
    "KING CHARLES begins a Caribbean tour centred on the legacy of slavery.",
    "CANADA: Top court largely upholds Quebec ban on religious symbols for some workers.",
    "US ARMY deploys first Dark Eagle hypersonic weapon battery; combat-ready.",
    "NORSE ATLANTIC suspends all flights, faces bankruptcy as jet-fuel prices soar.",
    "G20: Trump says he would welcome Putin at next month's summit in Florida.",
    "BRAZIL: Lula picks Bradesco chairman Trabuco Cappi as next finance minister.",
    "TAIWAN holds local elections Saturday; DPP seeks ground vs KMT ahead of 2028.",
    "CHINA issues five-year plan to expand national defence education to 2030.",
    "MYANMAR: Junta-backed president says it will refuse some ICJ Rohingya measures.",
    "UKRAINE says it used a laser to down a Russian jet-powered drone for the first time.",
    "ECB: Pablo Hernandez de Cos picked as next president; succeeds Lagarde 7 Feb.",
    "NORTH KOREA reportedly halts missile and artillery ammo shipments to Russia.",
    "UN identifies 16 hunger hotspots where food insecurity will deteriorate.",
    "UNCTAD: global maritime trade projected at zero growth in 2026.",
    "BRITAIN contacts ~100,000 veterans over military readiness.",
    "CONGO orders all cobalt exports to stop from 30 Nov to counter surplus.",
    "EQUINOR signs 18-year gas supply deal with Germany's VNG, to end-2044.",
    "US-QATAR sign framework to align critical-mineral supply strategies.",
    "THANKSGIVING STORMS: hundreds of thousands still without power in eastern US.",
    "BLACK FRIDAY: shoppers undeterred by inflation and bad weather.",
    "NEW YORK: State Senate Majority Leader Andrea Stewart-Cousins dies at 76.",
    "ACLU seeks court order blocking efforts to unmask ICE critics on social media.",
    "BIDEN memoir 'Promise Me, America' sells ~21,000 copies in its first week.",
    "PIZZA HUT co-founder Dan Carney dies, nearly seven decades after the first launch.",
    "LUKOIL: US-led consortium agrees to acquire the firm's international assets.",
    "LA schools block Google's AI features on school-issued devices.",
    "ARGENTINA bans its central bank from printing money for the government.",
    "KENYA: Cult leader Paul Mackenzie convicted over a further 123 deaths.",
    "SPORT: Eagles 39-38 Cowboys; Liverpool 3-0 Club Brugge; England beat Australia.",
]
bf = font(SANS, 11)
ly = by + 30
for i, b in enumerate(BRIEFS):
    col = 0 if i < 17 else 1
    row = i % 17
    x = 24 if col == 0 else 512
    y = ly + row * 12
    d.text((x, y), "\u2022 " + b, font=bf, fill=(30, 30, 30))

# ---------- UTC timeline strip ----------
ty = ly + 17 * 12 + 6
d.rectangle([24, ty, 1000, ty + 38], fill=INK)
d.text((36, ty + 3), "UTC TIMELINE — 27 NOV 2026", font=font(SANS_B, 12), fill=(255, 210, 0))
d.text((36, ty + 19), "00:02 Ukraine drones hit Tula  •  04:37 Ras Tanura tanks destroyed  •  17:34 US disables 2nd ship  •  PM EU summit ends, no deal  •  Eve S&P +1.60%",
       font=font(SANS, 12), fill="white")

# ---------- footer ----------
fy = ty + 38 + 6
d.text((512, fy), "All stories happened or were first reported Friday 27 November 2026. Checked 28 Nov 2026.",
       font=font(SANS_B, 12), fill=INK, anchor="ma")
d.text((512, fy + 17), "Sources: AP, Reuters, BBC, AFP, Kyiv Post, Hamer Intelligence, Open Chronicle, IANS, myKhel, Insider Gaming, Beebom, Nexus Europa, plain.news",
       font=font(SANS, 10), fill=GREY, anchor="ma")

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
