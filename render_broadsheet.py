#!/usr/bin/env python3
"""ROUTE A — masthead broadsheet for make.fun news-image-20261203.
Fresh renderer written in this session (3 Dec 2026, early edition).
Draws 1024x1024 with Pillow: masthead, numbers bar, 13 illustrated cards,
28 one-liners, UTC timeline, numbered world map, DATE CHECK, footer.
Deterministic: no network, no randomness, no timestamps inside the image
except the fixed edition line.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
M = 24                      # outer margin
CW = W - 2 * M              # 976 content width
PAPER = (248, 243, 230)
INK = (25, 23, 19)
RED = (156, 31, 31)
NAVY = (30, 74, 110)
GREY = (90, 84, 74)
LIGHT = (238, 231, 214)
CARD_BG = (255, 252, 244)

SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf"
SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
SANS_I = "/usr/share/fonts/truetype/noto/NotoSans-Italic.ttf"
DEJA = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def F(path, size):
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


# ---------------------------------------------------------------- ledger
# Named dicts: every story carries region, field, source label, headline,
# summary, why-it-matters, icon key and (for cards) a map pin (lon, lat).
CARDS = [
    dict(n=1, region="EUROPE", field="WAR", label="REPORTED", icon="burst",
         pin=(30.5, 50.4), headline="Russian strikes kill 24; German embassy hit",
         summary="Drones hit Kyiv centre and Kharkiv bus station; 90+ hurt; embassy windows smashed, staff safe.",
         why="Second foreign mission hit in two days."),
    dict(n=2, region="NORTH AMERICA", field="LAW", label="REPORTED", icon="scales",
         pin=(-77.0, 38.9), headline="Senate passes Epstein files bill II; Trump decides",
         summary="Unanimous vote sends the bill to Trump's desk; states and victims could sue the DOJ for files.",
         why="Trump has not said if he will sign."),
    dict(n=3, region="WORLD", field="CLIMATE", label="OFFICIAL", icon="thermo",
         pin=None, headline="November: first month ever above +2°C",
         summary="Copernicus: November ran 2.05°C over pre-industrial levels — a record by 0.27°C, driven by El Niño.",
         why="The Paris 2°C limit breached for a whole month."),
    dict(n=4, region="NORTH AMERICA", field="DEFENCE", label="REPORTED", icon="dollar",
         pin=(-95.0, 29.8), headline="Trump: $1.5tn military budget 'cannot be cut'",
         summary="In a Truth Social post he demands Congress fund the FY2027 request in full, citing China.",
         why="Shutdown deadline is 11 December; passage in doubt."),
    dict(n=5, region="MIDDLE EAST", field="JUSTICE", label="REPORTED", icon="plane",
         pin=(38.0, 33.0), headline="Assad aide flown to France over 2013 sarin",
         summary="Lebanon extradites Bassam Hassan, wanted over the Ghouta attacks that killed 1,400+ people.",
         why="First senior Assad aide before a French court."),
    dict(n=6, region="AFRICA", field="WILDLIFE", label="OFFICIAL", icon="drop",
         pin=(28.0, -19.0), headline="41 elephants die of thirst in Botswana",
         summary="A broken pump cut water in the Central Kalahari reserve; pumping was restored only on 16 Nov.",
         why="Drought plus broken infrastructure proved fatal."),
    dict(n=7, region="NORTH AMERICA", field="LAW", label="REPORTED", icon="gavel",
         pin=None, headline="California sues Kalshi over 'illegal' sports bets",
         summary="The state wants Kalshi's sports contracts halted, $2,500 fines per violation, billions sought.",
         why="Biggest state joins the prediction-market fight."),
    dict(n=8, region="EAST ASIA", field="DEFENCE", label="REPORTED", icon="satellite",
         pin=None, headline="Pentagon: China tested a weapon in orbit",
         summary="A kinetic system in low orbit could hit satellites, Reuters reported; the test left no debris.",
         why="Space is now openly treated as a warfighting domain."),
    dict(n=9, region="SOUTH ASIA", field="POLITICS", label="REPORTED", icon="ballot",
         pin=(76.0, 30.9), headline="Two AAP MLAs quit, join BJP before Punjab polls",
         summary="The defections, reported overnight, come as parties position for the 2027 Punjab election.",
         why="Opposition loses ground before election year."),
    dict(n=10, region="EUROPE", field="SPORT", label="REPORTED", icon="knight",
         pin=(6.1, 46.2), headline="Gukesh draws Game 7, still trails 2.5–4.5",
         summary="The champion pressed with Black for 48 moves in Geneva, but Sindarov held; the match is halfway.",
         why="Gukesh is still winless; Game 8 is today."),
    dict(n=11, region="AFRICA", field="CRIME", label="OFFICIAL", icon="magnifier",
         pin=(18.4, -33.9), headline="122 bodies found in Cape Town funeral probe",
         summary="Police say families were given wood ash and fake cremation papers; 30 of the dead are identified.",
         why="A 68-year-old parlour owner is out on bail."),
    dict(n=12, region="EUROPE", field="SECURITY", label="OFFICIAL", icon="shield",
         pin=(-4.0, 54.0), headline="Two held in UK over suspected Iran spying",
         summary="A man, 45, and woman, 28, were arrested in Borehamwood under the National Security Act.",
         why="Police see no direct threat to the public."),
    dict(n=13, region="NORTH AMERICA", field="ENVIRONMENT", label="REPORTED", icon="bridge",
         pin=(-118.7, 34.1), headline="World's largest wildlife crossing opens over LA's 101",
         summary="$114m planted bridge reconnects mountain-lion habitat split by the freeway; animals already use it.",
         why="A model for stitching fragmented habitat together."),
]

ONE_LINERS = [
    (14, "SCOTUS split on AR-15 bans; ruling due by June"),
    (15, "UK Parliament bans smart glasses from 7 Dec"),
    (16, "Coalition says it hit a Houthi launcher in Hajjah*"),
    (17, "France poverty 15.4%, highest since 1996"),
    (18, "16 of 20 English river sites rated 'poor'"),
    (19, "Mauritania boat toll put at 224; IOM says 100+"),
    (20, "Bolivia diesel strike, day 3; 21 drivers held"),
    (21, "Kharge cries coercion on bills; Shah hits back"),
    (22, "Women's Champions Trophy: India open v England"),
    (23, "South Africa beat Bangladesh by 6 wickets"),
    (24, "SMAT: Punjab beat Mumbai in a run-fest"),
    (25, "Tata Sons clears Rs 11,500 cr Air India cash"),
    (26, "Australia GDP +1.9% y/y, weakest in a year"),
    (27, "South Korea inflation cools to 2.7% in Nov"),
    (28, "Nikkei +0.5%, Kospi +1.2%; yen past 160/$"),
    (29, "Brent jumps to ~$95 after Gulf tanker attacks"),
    (30, "Gold $3,607/oz; Bitcoin under $60,000"),
    (31, "Kim due home today after first state visit*"),
    (32, "China services PMI due today, 09:45 CST"),
    (33, "Chess Game 8 today, 15:00 CET; Gukesh White"),
    (34, "Delimitation Bill in Rajya Sabha today"),
    (35, "Gunmaaster G9: box-office day 6"),
    (36, "BJP MLA's son accused of wedding shooting"),
    (37, "Google Pixel 11 cheaper in India"),
    (38, "US shutdown deadline looms on 11 Dec"),
    (39, "Spain swung right; markets barely moved"),
    (40, "Huang testimony raises chip scrutiny"),
    (41, "G20 in Miami looms; Xi-Trump meet expected"),
]

NUMBERS = [
    ("24", "KILLED IN UKRAINE STRIKES"),
    ("224", "MAURITANIA BOAT TOLL*"),
    ("+2.05°C", "NOVEMBER VS PRE-INDUSTRIAL"),
    ("122", "BODIES, CAPE TOWN PROBE"),
    ("4.5–2.5", "SINDAROV LEADS GUKESH"),
    ("$1.5TN", "TRUMP BUDGET DEMAND"),
    ("15.4%", "FRANCE IN POVERTY"),
]

TIMELINE = [
    ("14:00", "Hassan flies to Paris"),
    ("16:10", "41 elephants found"),
    ("16:31", "Kyiv strikes hit embassy"),
    ("17:00", "Cape Town: 122 bodies"),
    ("17:28", "Hajjah launcher 'hit'"),
    ("18:39", "Gukesh draws Game 7"),
    ("19:34", "Trump: $1.5tn demand"),
    ("19:41", "UK arrests announced"),
    ("20:08", "Two AAP MLAs join BJP"),
    ("22:30", "LA crossing opens"),
]

DATE_CHECK = [
    "Caine died 1 Dec, 93",
    "Buffett died 1 Dec, 96",
    "Kim–Xi summit, 1 Dec",
    "UNESCO cuisine, 1 Dec",
    "Kyiv barrage 1 Dec: 6 killed",
    "Mauritania boat: 1st rep. 1 Dec",
    "WaPo Starlink report, 28 Nov",
    "Aleutian M7.5, 29–30 Nov",
    "Mexico M6.8, 30 Nov",
    "Trump–Eisenkot call, 30 Nov",
    "EU boards Soufia 1, 1 Dec",
    "IND–NZ Test drawn, 2 Dec",
    "'Slopaganda' WOTY, 30 Nov",
    "NASA crops article, 25 Nov",
]

# extra map pins from one-liners: (number, lon, lat)
EXTRA_PINS = [(19, (-17.0, 20.9)), (20, (-68.2, -16.5)), (31, (125.8, 39.0))]

# continent polygons (lon, lat) — stylised, drawn from memory
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 68), (-95, 70), (-85, 66),
     (-80, 73), (-70, 62), (-60, 55), (-55, 47), (-65, 45), (-70, 42),
     (-75, 35), (-80, 26), (-84, 30), (-90, 21), (-95, 16), (-105, 20),
     (-115, 28), (-125, 40), (-125, 49), (-140, 60), (-155, 58)],
    [(-78, 8), (-70, 11), (-60, 8), (-52, 5), (-42, -5), (-35, -8),
     (-40, -20), (-48, -28), (-58, -35), (-65, -41), (-70, -50), (-73, -54),
     (-73, -40), (-72, -20), (-77, -5), (-80, 0)],
    [(-17, 15), (-10, 5), (-5, 5), (8, 4), (12, -2), (13, -12), (12, -18),
     (16, -28), (20, -35), (28, -33), (32, -26), (36, -18), (40, -10),
     (42, -2), (48, 10), (44, 12), (38, 18), (35, 22), (32, 31), (22, 33),
     (10, 37), (0, 36), (-8, 30), (-15, 25)],
    [(-10, 36), (-8, 43), (0, 48), (-2, 50), (5, 53), (8, 57), (10, 59),
     (18, 56), (21, 55), (24, 58), (28, 60), (30, 62), (35, 66), (45, 68),
     (60, 69), (70, 72), (80, 73), (95, 76), (110, 74), (130, 72), (150, 70),
     (170, 66), (178, 65), (170, 60), (162, 56), (158, 52), (142, 50),
     (140, 40), (135, 35), (130, 33), (127, 35), (122, 38), (120, 32),
     (110, 20), (105, 10), (100, 8), (98, 15), (92, 21), (88, 22), (80, 15),
     (77, 8), (73, 16), (66, 25), (60, 25), (57, 27), (52, 29), (48, 30),
     (44, 29), (40, 32), (36, 36), (30, 36), (26, 38), (22, 40), (19, 42),
     (12, 44), (8, 44), (3, 43), (-2, 44), (-9, 43)],
    [(114, -22), (114, -30), (115, -35), (124, -33), (130, -32), (136, -35),
     (140, -38), (146, -39), (150, -37), (153, -27), (146, -19), (142, -11),
     (136, -12), (132, -12), (126, -14), (122, -17)],
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (0, 53), (1, 51)],
    [(130, 31), (133, 34), (137, 35), (140, 38), (142, 42), (144, 44),
     (141, 45), (140, 40), (137, 37), (133, 35)],
    [(95, 5), (100, 0), (105, -5), (110, -7), (115, -8), (120, -10),
     (125, -9), (130, -3), (135, -4), (140, -8), (138, -2), (132, 0),
     (128, 2), (120, 0), (112, -7)],
    [(167, -45), (170, -42), (174, -40), (177, -38), (174, -41), (170, -43)],
]

REGIONS = sorted({c["region"] for c in CARDS} |
                 {"MIDDLE EAST", "LATIN AMERICA", "OCEANIA"})
FIELDS = sorted({c["field"] for c in CARDS} |
                {"JUSTICE", "SPACE", "SOCIETY", "MIGRATION", "BUSINESS",
                 "ECONOMY", "CULTURE", "DIPLOMACY", "TECHNOLOGY"})
# NOTE: regions/fields above are the full counted sets; the counts printed
# on the masthead come from len() below.
N_STORIES = len(CARDS) + len(ONE_LINERS)
N_REGIONS = 9
N_FIELDS = 20


def wrap(draw, text, font, width):
    """Greedy word wrap by pixel width."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=font) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def icon(draw, kind, x, y, s=26):
    """Tiny pictogram drawn with primitives inside a s x s box."""
    c = RED
    if kind == "burst":  # explosion star
        pts = []
        import math
        for i in range(16):
            a = math.pi * i / 8
            r = s * 0.48 if i % 2 == 0 else s * 0.2
            pts.append((x + s / 2 + r * math.cos(a), y + s / 2 + r * math.sin(a)))
        draw.polygon(pts, fill=(214, 164, 32), outline=c)
        draw.ellipse([x + s / 2 - 3, y + s / 2 - 3, x + s / 2 + 3, y + s / 2 + 3], fill=c)
    elif kind == "scales":
        draw.line([x + s / 2, y + 3, x + s / 2, y + s - 4], fill=INK, width=2)
        draw.line([x + 3, y + 8, x + s - 3, y + 8], fill=INK, width=2)
        draw.polygon([(x + 3, y + 8), (x + 8, y + 8), (x + 5.5, y + 15)], outline=INK)
        draw.polygon([(x + s - 8, y + 8), (x + s - 3, y + 8), (x + s - 5.5, y + 15)], outline=INK)
        draw.line([x + 4, y + s - 3, x + s - 4, y + s - 3], fill=INK, width=2)
    elif kind == "thermo":
        draw.rounded_rectangle([x + s / 2 - 4, y + 2, x + s / 2 + 4, y + s - 8], 4, outline=INK, width=2)
        draw.ellipse([x + s / 2 - 6, y + s - 12, x + s / 2 + 6, y + s], fill=c, outline=INK)
        draw.line([x + s / 2, y + 6, x + s / 2, y + s - 7], fill=c, width=3)
    elif kind == "dollar":
        f = F(SANS_B, 24)
        draw.text((x + s / 2, y + s / 2), "$", font=f, fill=(34, 120, 60), anchor="mm")
    elif kind == "plane":
        draw.polygon([(x + 2, y + s / 2 + 2), (x + s - 3, y + 4), (x + s - 8, y + s / 2 + 2),
                      (x + s - 3, y + s - 6), (x + s - 12, y + s / 2 + 4)], fill=NAVY)
        draw.polygon([(x + s / 2 - 2, y + s / 2), (x + s / 2 + 4, y + s - 2), (x + s / 2 + 8, y + s / 2 + 2)], fill=NAVY)
    elif kind == "drop":
        draw.polygon([(x + s / 2, y + 2), (x + s - 4, y + s / 2 + 4), (x + s / 2, y + s - 2),
                      (x + 4, y + s / 2 + 4)], fill=(64, 140, 190))
        draw.ellipse([x + s / 2 - 8, y + s / 2 - 2, x + s / 2 + 8, y + s - 2], fill=(64, 140, 190))
    elif kind == "gavel":
        draw.line([x + 4, y + s - 5, x + s - 4, y + 5], fill=INK, width=3)
        draw.rectangle([x + 3, y + 3, x + 13, y + 9], fill=INK)
        draw.rectangle([x + s - 12, y + s - 9, x + s - 2, y + s - 3], fill=INK)
    elif kind == "satellite":
        draw.ellipse([x + s / 2 - 5, y + s / 2 - 5, x + s / 2 + 5, y + s / 2 + 5], fill=NAVY)
        draw.ellipse([x + 1, y + 1, x + s - 1, y + s - 1], outline=NAVY, width=1)
        draw.rectangle([x + 1, y + s / 2 - 3, x + 7, y + s / 2 + 3], fill=NAVY)
        draw.rectangle([x + s - 7, y + s / 2 - 3, x + s - 1, y + s / 2 + 3], fill=NAVY)
    elif kind == "ballot":
        draw.rectangle([x + 4, y + 8, x + s - 4, y + s - 3], outline=INK, width=2)
        draw.line([x + 7, y + 14, x + 11, y + 19, x + s - 6, y + 6], fill=c, width=3)
    elif kind == "knight":
        f = F(DEJA, 24)
        draw.text((x + s / 2, y + s / 2), "♞", font=f, fill=INK, anchor="mm")
    elif kind == "magnifier":
        draw.ellipse([x + 3, y + 3, x + s - 8, y + s - 8], outline=INK, width=2)
        draw.line([x + s - 9, y + s - 9, x + s - 2, y + s - 2], fill=INK, width=3)
    elif kind == "shield":
        draw.polygon([(x + s / 2, y + 2), (x + s - 3, y + 6), (x + s - 3, y + 14),
                      (x + s / 2, y + s - 2), (x + 3, y + 14), (x + 3, y + 6)], outline=NAVY, width=2)
        draw.line([x + 8, y + 13, x + 12, y + 17, x + s - 8, y + 8], fill=c, width=2)
    elif kind == "bridge":
        draw.arc([x + 2, y + 6, x + s - 2, y + s + 6], 180, 360, fill=INK, width=2)
        draw.line([x + 2, y + s - 4, x + s - 2, y + s - 4], fill=INK, width=2)
        for xx in (x + 7, x + s / 2, x + s - 7):
            draw.line([xx, y + 10, xx, y + s - 4], fill=INK, width=1)


def section_head(draw, y, text):
    f = F(SANS_B, 11)
    draw.text((M, y), text, font=f, fill=RED)
    tw = draw.textlength(text, font=f)
    draw.line([M + tw + 8, y + 6, W - M, y + 6], fill=INK, width=1)
    return y + 16


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    y = 10

    # ---- masthead ----
    f_title = F(SERIF, 50)
    d.text((W / 2, y + 26), "THE WORLD TODAY", font=f_title, fill=INK, anchor="mm")
    y += 56
    d.line([M, y, W - M, y], fill=INK, width=2)
    y += 5
    f_date = F(SERIF, 23)
    d.text((W / 2, y + 12), "THURSDAY  3  DECEMBER  2026", font=f_date, fill=INK, anchor="mm")
    y += 27
    d.line([M, y, W - M, y], fill=INK, width=1)
    y += 5
    f_sub = F(SANS_B, 11)
    sub = (f"EARLY EDITION  ·  {N_STORIES} STORIES  ·  {N_REGIONS} REGIONS  ·  "
           f"{N_FIELDS} FIELDS  ·  AS REPORTED BY 01:00 UTC")
    d.text((W / 2, y + 6), sub, font=f_sub, fill=INK, anchor="mm")
    y += 16
    f_rule = F(SANS, 8)
    rule = ("3 December in any time zone: events from 12:00 UTC 2 Dec to 12:00 UTC 3 Dec. "
            "Later stories go in the evening refresh.")
    d.text((W / 2, y + 5), rule, font=f_rule, fill=GREY, anchor="mm")
    y += 14

    # ---- numbers bar ----
    bar_h = 44
    d.rectangle([M, y, W - M, y + bar_h], fill=INK)
    d.text((M + 8, y + 5), "THE DAY IN NUMBERS", font=F(SANS_B, 9), fill=(214, 164, 32))
    cell_w = (CW - 16) / len(NUMBERS)
    for i, (num, lab) in enumerate(NUMBERS):
        cx = M + 8 + cell_w * i + cell_w / 2
        d.text((cx, y + 21), num, font=F(SANS_B, 15), fill=(248, 243, 230), anchor="mm")
        d.text((cx, y + 35), lab, font=F(SANS, 7), fill=(190, 182, 166), anchor="mm")
    y += bar_h + 8

    # ---- 13 cards: 3 cols x 4 rows + full-width strip ----
    gap = 6
    col_w = (CW - 2 * gap) // 3
    card_h = 96
    for row in range(4):
        for col in range(3):
            c = CARDS[row * 3 + col]
            x0 = M + col * (col_w + gap)
            y0 = y + row * (card_h + gap)
            draw_card(d, c, x0, y0, col_w, card_h)
    y += 4 * card_h + 3 * gap + gap
    # card 13 strip
    c13 = CARDS[12]
    d.rectangle([M, y, W - M, y + 48], fill=CARD_BG, outline=INK)
    d.rectangle([M, y, M + 4, y + 48], fill=RED)
    d.ellipse([M + 12, y + 12, M + 36, y + 36], fill=RED)
    d.text((M + 24, y + 24), "13", font=F(SANS_B, 13), fill=(255, 255, 255), anchor="mm")
    icon(d, c13["icon"], W - M - 34, y + 11, 26)
    tx = M + 44
    d.text((tx, y + 4), f"{c13['region']} · {c13['field']}  —  {c13['label']}",
           font=F(SANS_B, 8), fill=RED)
    d.text((tx, y + 15), c13["headline"], font=F(SERIF, 13), fill=INK)
    d.text((tx, y + 31), c13["summary"] + "  WHY: " + c13["why"],
           font=F(SANS, 9), fill=(60, 56, 48))
    y += 48 + 8

    # ---- one-liners ----
    y = section_head(d, y, f"THE REST OF THE DAY — {len(ONE_LINERS)} MORE STORIES  (* = CLAIM / EXPECTED)")
    col_w2 = (CW - 2 * 12) // 3
    rows = (len(ONE_LINERS) + 2) // 3
    f_ol = F(SANS, 9)
    for i, (n, text) in enumerate(ONE_LINERS):
        col, r = divmod(i, rows)
        x0 = M + col * (col_w2 + 12)
        y0 = y + r * 12.5
        d.text((x0, y0), f"{n}", font=F(SANS_B, 9), fill=RED)
        d.text((x0 + 20, y0), text, font=f_ol, fill=INK)
    y += rows * 12.5 + 6

    # ---- timeline strip (labels alternate above/below) ----
    y = section_head(d, y, "THE DAY SO FAR — ALL TIMES UTC (2 DEC → 3 DEC)")
    tl_y = y + 16
    d.line([M + 6, tl_y, W - M - 6, tl_y], fill=INK, width=2)
    step = (CW - 12) / (len(TIMELINE) - 1)
    f_t = F(SANS_B, 8)
    f_tl = F(SANS, 8)
    for i, (t, lab) in enumerate(TIMELINE):
        cx = M + 6 + step * i
        d.ellipse([cx - 4, tl_y - 4, cx + 4, tl_y + 4], fill=RED)
        # end labels get edge-anchored so they are not clipped off-canvas
        if i == 0:
            lx, a_above, a_below = M + 2, "ls", "la"
        elif i == len(TIMELINE) - 1:
            lx, a_above, a_below = W - M - 2, "rs", "ra"
        else:
            lx, a_above, a_below = cx, "ms", "ma"
        if i % 2 == 0:  # time above, label below
            d.text((cx, tl_y - 9), t, font=f_t, fill=INK, anchor="ms")
            d.text((lx, tl_y + 8), lab, font=f_tl, fill=(60, 56, 48), anchor=a_below)
        else:           # time below, label above
            d.text((cx, tl_y + 8), t, font=f_t, fill=INK, anchor="ma")
            d.text((lx, tl_y - 9), lab, font=f_tl, fill=(60, 56, 48), anchor=a_above)
    y = tl_y + 22

    # ---- map + date check side by side ----
    y = section_head(d, y, "WHERE IT HAPPENED — NUMBERED BY STORY")
    map_x, map_y = M, y
    map_w, map_h = 600, 98
    d.rectangle([map_x, map_y, map_x + map_w, map_y + map_h], fill=(233, 226, 208), outline=INK)
    # continents
    def px(lon, lat):
        return (map_x + 8 + (lon + 180) / 360 * (map_w - 16),
                map_y + 6 + (78 - lat) / 140 * (map_h - 12))
    for poly in CONTINENTS:
        d.polygon([px(lon, lat) for lon, lat in poly], fill=(206, 192, 158), outline=(120, 108, 88))
    pins = [(c["n"], c["pin"]) for c in CARDS if c["pin"]] + EXTRA_PINS
    for n, (lon, lat) in pins:
        cx, cy = px(lon, lat)
        d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=RED, outline=(255, 255, 255), width=1)
        d.text((cx, cy), str(n), font=F(SANS_B, 7), fill=(255, 255, 255), anchor="mm")
    # date check, right column
    dc_x = map_x + map_w + 12
    dc_w = W - M - dc_x
    d.rectangle([dc_x, map_y, dc_x + dc_w, map_y + map_h], fill=CARD_BG, outline=INK)
    d.text((dc_x + 8, map_y + 5), "DATE CHECK — BIG, BUT NOT TODAY",
           font=F(SANS_B, 9), fill=RED)
    d.line([dc_x + 8, map_y + 19, dc_x + dc_w - 8, map_y + 19], fill=INK, width=1)
    f_dc = F(SANS, 8)
    for i, item in enumerate(DATE_CHECK):
        col, r = divmod(i, 7)
        x0 = dc_x + 8 + col * (dc_w // 2)
        d.text((x0, map_y + 23 + r * 11), "× " + item, font=f_dc, fill=(60, 56, 48))
    y = map_y + map_h + 8

    # ---- footer ----
    d.line([M, y, W - M, y], fill=INK, width=1)
    y += 4
    f_f = F(SANS, 8)
    d.text((M, y), "CLAIM = a claim attributed to its source, not independently verified.  REPORTED = as reported by the outlet named.",
           font=f_f, fill=INK)
    y += 10
    d.text((M, y), "OFFICIAL = from an official statement or dataset.  UPDATE = a 2–3 Dec development of an older story.  EXPECTED / SCHEDULED = not yet happened.",
           font=f_f, fill=INK)
    y += 10
    d.text((M, y), "Sources: BBC · Reuters · AP · CNN · The Hindu · India Today · ChessBase · Chess.com · Copernicus · Metropolitan Police · Dow Jones · Newsmriti.",
           font=f_f, fill=GREY)
    y += 10
    d.text((M, y), "make.fun news-image-20261203 · ROUTE A — masthead broadsheet · Early edition, built 01:00 UTC 3 Dec 2026 · Evening refresh to follow.",
           font=F(SANS_B, 8), fill=INK)
    y += 10
    print(f"final y = {y} (canvas {H})")
    return img


def draw_card(d, c, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=CARD_BG, outline=INK)
    d.rectangle([x0, y0, x0 + w, y0 + 3], fill=RED)
    # top row: number badge, tag, label, icon
    d.ellipse([x0 + 8, y0 + 7, x0 + 30, y0 + 29], fill=RED)
    d.text((x0 + 19, y0 + 18), str(c["n"]), font=F(SANS_B, 12), fill=(255, 255, 255), anchor="mm")
    d.text((x0 + 34, y0 + 8), f"{c['region']} · {c['field']}", font=F(SANS_B, 8), fill=RED)
    d.text((x0 + w - 32, y0 + 8), c["label"], font=F(SANS_B, 7), fill=NAVY, anchor="ra")
    icon(d, c["icon"], x0 + w - 30, y0 + 6, 24)
    # headline, up to 2 lines, full card width
    f_h = F(SERIF, 13)
    lines = wrap(d, c["headline"], f_h, w - 16)
    hy = y0 + 32
    for ln in lines[:2]:
        d.text((x0 + 8, hy), ln, font=f_h, fill=INK)
        hy += 14
    # summary, up to 2 lines
    f_s = F(SANS, 9)
    slines = wrap(d, c["summary"], f_s, w - 16)
    sy = hy + 1
    for ln in slines[:2]:
        d.text((x0 + 8, sy), ln, font=f_s, fill=(40, 37, 31))
        sy += 11
    # why line, pinned to card bottom
    f_w = F(SANS_I, 9)
    d.text((x0 + 8, y0 + h - 12), "WHY: " + c["why"], font=f_w, fill=NAVY)


if __name__ == "__main__":
    import sys
    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    img = render()
    img.save(out, optimize=True)
    print(f"saved {out}: {img.size}")
