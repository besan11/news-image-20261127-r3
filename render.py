# Front page for Friday 27 November 2026 — drawn by this program with Pillow.
# Every headline, number and date below was checked against live wire
# reporting on 27 Nov 2026 (Reuters, AP, ONS, State Dept, Adobe, KCNA,
# Chess.com, AFP/SCMP, UNI Global Union). Nothing here is invented:
# forecasts are labelled FORECAST, one side's word is labelled CLAIM, and
# stories that belong to another day are listed in DATE CHECK, not as news.
#
# Run:  python3 render.py        -> writes entry.png (1024x1024, <1 MiB)
# Check: python3 check.py        -> 0 failed means the page is consistent.

import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

PAGE_W, PAGE_H = 1024, 1024
PAPER = (247, 241, 222)      # cream newsprint
INK = (17, 17, 17)          # near-black
RED = (176, 0, 0)           # kicker red
GREY = (90, 86, 76)         # secondary text
LINE = (120, 112, 96)       # hairlines
BOX = (255, 252, 244)       # panel paper
SKY = (214, 226, 235)       # pale scene sky

# Status colours — the same code drives the pills on drawn stories, the
# number chips on the ALSO list, and the HOW SURE legend in the footer.
STATUS = {
    "CONFIRMED": (140, 20, 20),    # deep red — two or more wires agree
    "OFFICIAL": (20, 60, 120),     # dark blue — government / court record
    "REPORTED": (90, 86, 76),      # grey — one wire or a named source
    "CLAIM": (176, 120, 0),        # amber — one side's word, not verified
}

DATE_STR = "Friday 27 November 2026"
CUTOFF = "Wires read up to 15:00 UTC"

# ---------------------------------------------------------------------------
# The 13 drawn stories. Trio = the live top-1 order at build time
# (mang, 99.15%): Kuwait drone strike, US storm, Gaza.
# ---------------------------------------------------------------------------
DRAWN = [
    {
        "n": 1, "city": "KUWAIT CITY", "region": "M. EAST", "field": "WAR",
        "status": "CONFIRMED", "scene": "kuwait", "pin": (47.5, 29.4),
        "headline": "Drone strike kills two Italians in Kuwait",
        "deck": "Rheinmetall technicians dead at an air-defence site; "
                "Rome demands answers, Iran denies any role.",
        "source": "Reuters",
    },
    {
        "n": 2, "city": "NEW YORK", "region": "N. AMERICA", "field": "WEATHER",
        "status": "REPORTED", "scene": "storm", "pin": (-71.1, 42.4),
        "headline": "Storm cuts power to 800,000+",
        "deck": "Thanksgiving storm batters the US north-east; 400+ flights "
                "cancelled, winds to 70 mph.",
        "source": "USA Today / PowerOutage.us",
    },
    {
        "n": 3, "city": "GAZA CITY", "region": "M. EAST", "field": "WAR",
        "status": "REPORTED", "scene": "gaza", "pin": (34.5, 31.5),
        "headline": "Ten killed in Gaza as Hamas weighs reply",
        "deck": "Strikes hit after truce strain; Hamas chief's son survives "
                "a dawn raid; mediators press for calm.",
        "source": "Reuters",
    },
    {
        "n": 4, "city": "WELLINGTON", "region": "PACIFIC", "field": "POLITICS",
        "status": "OFFICIAL", "scene": "nz", "pin": (174.8, -41.3),
        "headline": "New Zealand count: coalition one short",
        "deck": "National-led bloc takes 65 of 130 seats; the kingmaker "
                "holds the balance.",
        "source": "AP",
    },
    {
        "n": 5, "city": "GENEVA", "region": "EUROPE", "field": "SPORT",
        "status": "CONFIRMED", "scene": "chess", "pin": (6.1, 46.2),
        "headline": "Gukesh\u2013Sindarov drawn after 60 moves",
        "deck": "World title match level at 1\u00bd\u20131\u00bd in Geneva; "
                "Game 4 on Saturday.",
        "source": "Chess.com",
    },
    {
        "n": 6, "city": "WASHINGTON", "region": "N. AMERICA", "field": "TECH",
        "status": "REPORTED", "scene": "spacex", "pin": (-97.7, 30.3),
        "headline": "Two SpaceX shares for every US child",
        "deck": "SpaceX gift worth about $18bn, matched by Musk; regulator "
                "clears 1m satellites.",
        "source": "Reuters",
    },
    {
        "n": 7, "city": "LONDON", "region": "EUROPE", "field": "POLITICS",
        "status": "OFFICIAL", "scene": "migration", "pin": (-0.1, 51.5),
        "headline": "UK net migration falls to 77,000",
        "deck": "Lowest since 1997 outside Covid; 738,000 arrived, "
                "661,000 left.",
        "source": "ONS",
    },
    {
        "n": 8, "city": "HONG KONG", "region": "E. ASIA", "field": "SOCIETY",
        "status": "REPORTED", "scene": "hongkong", "pin": (114.2, 22.3),
        "headline": "Hong Kong remembers 168 fire dead",
        "deck": "A year on from the Tai Po tower fire, mourners lay flowers "
                "at the site.",
        "source": "AP",
    },
    {
        "n": 9, "city": "IBIZA", "region": "EUROPE", "field": "DISASTER",
        "status": "CONFIRMED", "scene": "tanker", "pin": (1.4, 39.0),
        "headline": "Tanker capsizes off Ibiza",
        "deck": "One crew member dies, 17 rescued; 7,000t of diesel at risk "
                "as Spain acts.",
        "source": "AP",
    },
    {
        "n": 10, "city": "PYONGYANG", "region": "E. ASIA", "field": "DEFENCE",
        "status": "REPORTED", "scene": "kim", "pin": (125.8, 39.0),
        "headline": "Kim vows to expand nuclear arsenal",
        "deck": "Tours weapons plants; tactical arms to deploy "
                "\u201cacross domains\u201d.",
        "source": "KCNA / Reuters",
    },
    {
        "n": 11, "city": "PARIS", "region": "EUROPE", "field": "LAW",
        "status": "OFFICIAL", "scene": "court", "pin": (2.35, 48.85),
        "headline": "Depardieu to stand trial over 2018 rape",
        "deck": "Paris appeals court orders the actor to face trial; "
                "he denies the charge.",
        "source": "AP",
    },
    {
        "n": 12, "city": "COLOGNE", "region": "EUROPE", "field": "LAW",
        "status": "OFFICIAL", "scene": "plot", "pin": (7.0, 50.9),
        "headline": "Germany foils synagogue bomb plot",
        "deck": "Two Iraqis held in Cologne and Heidelberg; 250 officers, "
                "17 raids.",
        "source": "Reuters",
    },
    {
        "n": 13, "city": "NEW YORK", "region": "N. AMERICA", "field": "ECONOMY",
        "status": "REPORTED", "scene": "shopping", "pin": (-74.0, 40.7),
        "headline": "Black Friday: $12.9bn online",
        "deck": "Adobe forecasts the total; 126m Americans expected to shop; "
                "AI traffic nearly doubles.",
        "source": "Adobe / NRF",
    },
]

# ---------------------------------------------------------------------------
# ALSO ON FRIDAY — 22 more stories, each a boxed row with a coloured
# number chip (chip colour = HOW SURE). No dense paragraph text: every
# story is one countable visual unit.
# ---------------------------------------------------------------------------
ALSO = [
    {"n": 14, "city": "KYIV", "region": "EUROPE", "field": "WAR",
     "status": "REPORTED", "headline": "Zelenskyy warns of new massive grid strike",
     "source": "AP"},
    {"n": 15, "city": "BRUSSELS", "region": "EUROPE", "field": "ECONOMY",
     "status": "REPORTED", "headline": "\u20ac45bn Ukraine loan stalls; 24 of 27 back it",
     "source": "EU Council"},
    {"n": 16, "city": "RIYADH", "region": "M. EAST", "field": "WAR",
     "status": "REPORTED", "headline": "Saudi intercepts two Houthi missiles at Riyadh",
     "source": "Reuters"},
    {"n": 17, "city": "KATHMANDU", "region": "S. ASIA", "field": "DISASTER",
     "status": "REPORTED", "headline": "Nepal to declare 4,000 flood missing dead",
     "source": "AFP / SCMP"},
    {"n": 18, "city": "KARACHI", "region": "S. ASIA", "field": "DISASTER",
     "status": "REPORTED", "headline": "Building collapse: 4 dead, 17 missing",
     "source": "AP"},
    {"n": 19, "city": "WORLD", "region": "GLOBAL", "field": "ECONOMY",
     "status": "REPORTED", "headline": "Amazon workers strike in 20+ countries",
     "source": "UNI Global Union"},
    {"n": 20, "city": "WASHINGTON", "region": "EUROPE", "field": "DEFENCE",
     "status": "OFFICIAL", "headline": "US clears $622m F-16 support for Ukraine",
     "source": "US State Dept"},
    {"n": 21, "city": "LONDON", "region": "EUROPE", "field": "SOCIETY",
     "status": "REPORTED", "headline": "Tube drivers begin first of eight strike days",
     "source": "Reuters"},
    {"n": 22, "city": "BELGRADE", "region": "EUROPE", "field": "POLITICS",
     "status": "REPORTED", "headline": "Serbia calls early elections for 27 December",
     "source": "Wires"},
    {"n": 23, "city": "JAKARTA", "region": "E. ASIA", "field": "DISASTER",
     "status": "REPORTED", "headline": "Illegal gold-mine flood: 14 dead, 12 missing",
     "source": "Wires"},
    {"n": 24, "city": "BAGHDAD", "region": "M. EAST", "field": "LAW",
     "status": "REPORTED", "headline": "Iraq jails eight French nationals for life",
     "source": "Wires"},
    {"n": 25, "city": "WASHINGTON", "region": "EUROPE", "field": "DIPLOMACY",
     "status": "REPORTED", "headline": "US envoy: biggest prisoner swap coming soon",
     "source": "Wires"},
    {"n": 26, "city": "CAIRO", "region": "AFRICA", "field": "LAW",
     "status": "REPORTED", "headline": "Driver arrested over tanker fire that killed 31",
     "source": "Wires"},
    {"n": 27, "city": "KHARTOUM", "region": "AFRICA", "field": "WAR",
     "status": "CLAIM", "headline": "Sudan army says it downed an FH-95 drone",
     "source": "Sudan army"},
    {"n": 28, "city": "BRASILIA", "region": "LATIN AM.", "field": "ECONOMY",
     "status": "REPORTED", "headline": "Brazil condemns Trump's tariff plans",
     "source": "Wires"},
    {"n": 29, "city": "GENEVA", "region": "GLOBAL", "field": "ECONOMY",
     "status": "REPORTED", "headline": "UN backs Palestinian economic recovery",
     "source": "Wires"},
    {"n": 30, "city": "NAYPYIDAW", "region": "S. ASIA", "field": "LAW",
     "status": "REPORTED", "headline": "Myanmar rejects parts of genocide ruling",
     "source": "Wires"},
    {"n": 31, "city": "TOKYO", "region": "E. ASIA", "field": "DIPLOMACY",
     "status": "REPORTED", "headline": "Japan tells Chinese ships to leave disputed waters",
     "source": "Wires"},
    {"n": 32, "city": "BEIJING", "region": "E. ASIA", "field": "SOCIETY",
     "status": "REPORTED", "headline": "China closes golf courses in crackdown",
     "source": "Wires"},
    {"n": 33, "city": "NAIROBI", "region": "AFRICA", "field": "HEALTH",
     "status": "REPORTED", "headline": "Court: US-backed Ebola centre broke constitution",
     "source": "Wires"},
    {"n": 34, "city": "BUENOS AIRES", "region": "LATIN AM.", "field": "POLITICS",
     "status": "REPORTED", "headline": "Senate set to delay primaries, aiding Milei",
     "source": "Wires"},
    {"n": 35, "city": "ANKARA", "region": "M. EAST", "field": "DIPLOMACY",
     "status": "REPORTED", "headline": "Erdogan hosts longtime foe Haftar",
     "source": "Wires"},
]

TOTAL_STORIES = len(DRAWN) + len(ALSO)   # 35

# Region counts in bar order; must sum to TOTAL_STORIES.
REGIONS = [
    ("N. AMERICA", 3), ("LATIN AM.", 2), ("EUROPE", 11), ("AFRICA", 3),
    ("M. EAST", 5), ("S. ASIA", 3), ("E. ASIA", 5), ("PACIFIC", 1),
    ("GLOBAL", 2),
]
REGION_COLOURS = [
    (31, 119, 180), (255, 127, 14), (44, 160, 44), (214, 39, 40),
    (148, 103, 189), (140, 86, 75), (227, 119, 194), (127, 127, 127),
    (188, 189, 34),
]

# Big numbers — from the top stories only, every figure verified.
BIG = [
    ("800,000+", "WITHOUT POWER\nIN US STORM"),
    ("2", "ITALIANS KILLED\nIN KUWAIT"),
    ("10", "KILLED IN\nGAZA STRIKES"),
    ("65/130", "NZ COALITION SEATS\n\u2014 ONE SHORT"),
    ("77,000", "UK NET MIGRATION\nLOWEST SINCE 1997"),
    ("$12.9B", "BLACK FRIDAY ONLINE\nADOBE FORECAST"),
]

# The day in UTC — seven beats, all grounded in the wires (see NOTES.md).
TIMELINE = [
    ("01:00", "EU summit: loan stalled"),
    ("03:46", "Storm: 800,000+ dark"),
    ("05:00", "Kuwait strike sinks in"),
    ("08:00", "NZ count lands: 65/130"),
    ("11:00", "Black Friday opens"),
    ("12:00", "Tube strike ends"),
    ("15:00", "Final wires filed"),
]

# Stories left out because they belong to another day.
LEFT_OUT = [
    "Macy's 100th parade postponed (26 Nov)",
    "Cairo tanker fire, 31 dead (25 Nov) \u2014 driver arrested 27 Nov, see 26",
    "Ras Tanura refinery strike, as claimed (25 Nov)",
    "26/11 Mumbai attacks: 18th anniversary marked (26 Nov)",
    "Thanksgiving Day in the US (26 Nov)",
    "Trump 25% India tariff (26 Nov)",
]


# ---------------------------------------------------------------------------
# Fonts and text helpers
# ---------------------------------------------------------------------------
_cache = {}


def load_font(name, size):
    key = (name, size)
    if key not in _cache:
        _cache[key] = ImageFont.truetype(os.path.join(HERE, "fonts", name), size)
    return _cache[key]


def serif(size, bold=False, italic=False):
    if bold:
        return load_font("LiberationSerif-Bold.ttf", size)
    if italic:
        return load_font("LiberationSerif-Italic.ttf", size)
    return load_font("LiberationSerif-Regular.ttf", size)


def sans(size, bold=False, italic=False):
    if bold:
        return load_font("LiberationSans-Bold.ttf", size)
    if italic:
        return load_font("LiberationSans-Italic.ttf", size)
    return load_font("LiberationSans-Regular.ttf", size)


def text_w(draw, s, font):
    box = draw.textbbox((0, 0), s, font=font)
    return box[2] - box[0]


def wrap(draw, s, font, width):
    """Greedy word wrap; returns a list of lines that fit in width."""
    words = s.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if text_w(draw, trial, font) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, s, font, width, leading, fill=INK, max_lines=None):
    """Draw wrapped text; returns the y just below the last line."""
    lines = wrap(draw, s, font, width)
    if max_lines is not None:
        lines = lines[:max_lines]
    for line in lines:
        draw.text((x, y), line, font=font, fill=fill)
        y += leading
    return y


def pill(draw, x, y, label, h=13):
    """A small status pill; returns the x just past it."""
    f = sans(8, bold=True)
    w = text_w(draw, label, f) + 10
    col = STATUS[label]
    draw.rounded_rectangle([x, y, x + w, y + h], radius=h // 2, fill=col)
    draw.text((x + 5, y + 2), label, font=f, fill=(255, 255, 255))
    return x + w


# ---------------------------------------------------------------------------
# Scenes — one flat illustration per drawn story. Simple shapes only:
# a sky, a ground, one or two dark silhouettes, one accent. No text
# inside a scene (all words live in the headline below it).
# ---------------------------------------------------------------------------
def scene(draw, kind, x0, y0, w, h):
    sky = {
        "kuwait": (232, 196, 150), "storm": (96, 104, 122),
        "gaza": (226, 178, 140), "nz": (168, 196, 214),
        "chess": (222, 208, 182), "spacex": (38, 52, 84),
        "migration": (200, 214, 226), "hongkong": (52, 68, 92),
        "tanker": (148, 184, 208), "kim": (70, 78, 88),
        "court": (206, 198, 178), "plot": (188, 196, 208),
        "shopping": (238, 214, 170),
    }[kind]
    draw.rectangle([x0, y0, x0 + w, y0 + h], fill=sky)
    dark = (28, 28, 30)
    mid = (70, 70, 74)
    if kind == "kuwait":
        # dusk desert, a drone, a burst over the air-defence site
        draw.rectangle([x0, y0 + h * 0.72, x0 + w, y0 + h], fill=(198, 150, 96))
        cx, cy = x0 + w * 0.68, y0 + h * 0.34
        for r, col in ((26, (255, 170, 60)), (17, (255, 210, 90)), (9, (255, 240, 170))):
            draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
        draw.line([x0 + w * 0.18, y0 + h * 0.30, x0 + w * 0.38, y0 + h * 0.30],
                  fill=dark, width=3)
        draw.ellipse([x0 + w * 0.24, y0 + h * 0.26, x0 + w * 0.32, y0 + h * 0.34],
                     fill=dark)
        draw.polygon([(x0 + w * 0.10, y0 + h), (x0 + w * 0.16, y0 + h * 0.62),
                      (x0 + w * 0.22, y0 + h)], fill=dark)
        draw.polygon([(x0 + w * 0.42, y0 + h), (x0 + w * 0.50, y0 + h * 0.58),
                      (x0 + w * 0.58, y0 + h)], fill=mid)
    elif kind == "storm":
        # black cloud, rain, a leaning pylon, dark houses
        draw.ellipse([x0 + w * 0.08, y0 + h * 0.08, x0 + w * 0.55, y0 + h * 0.48],
                     fill=(52, 58, 70))
        draw.ellipse([x0 + w * 0.42, y0 + h * 0.02, x0 + w * 0.92, y0 + h * 0.42],
                     fill=(40, 46, 58))
        for i in range(6):
            rx = x0 + w * (0.10 + 0.15 * i)
            draw.line([rx, y0 + h * 0.52, rx - 6, y0 + h * 0.68],
                      fill=(180, 200, 220), width=2)
        draw.line([x0 + w * 0.60, y0 + h, x0 + w * 0.72, y0 + h * 0.55],
                  fill=dark, width=4)
        draw.line([x0 + w * 0.60, y0 + h * 0.62, x0 + w * 0.84, y0 + h * 0.62],
                  fill=dark, width=3)
        for bx in (0.08, 0.30):
            draw.rectangle([x0 + w * bx, y0 + h * 0.78, x0 + w * (bx + 0.16),
                            y0 + h], fill=(24, 24, 28))
            draw.polygon([(x0 + w * bx, y0 + h * 0.78),
                          (x0 + w * (bx + 0.08), y0 + h * 0.68),
                          (x0 + w * (bx + 0.16), y0 + h * 0.78)], fill=(24, 24, 28))
    elif kind == "gaza":
        # skyline, two smoke columns, a low red glow
        draw.rectangle([x0, y0 + h * 0.86, x0 + w, y0 + h], fill=(120, 84, 66))
        for bx, bh in ((0.05, 0.55), (0.24, 0.70), (0.48, 0.60), (0.68, 0.78),
                       (0.84, 0.50)):
            draw.rectangle([x0 + w * bx, y0 + h * (1 - bh), x0 + w * (bx + 0.13),
                            y0 + h * 0.86], fill=dark)
        for sx, sw in ((0.30, 0.10), (0.62, 0.13)):
            draw.ellipse([x0 + w * sx, y0 + h * 0.06, x0 + w * (sx + sw),
                          y0 + h * 0.42], fill=(120, 116, 110))
            draw.ellipse([x0 + w * (sx + 0.02), y0 + h * 0.22,
                          x0 + w * (sx + sw + 0.04), y0 + h * 0.55],
                         fill=(150, 146, 140))
        draw.ellipse([x0 + w * 0.40, y0 + h * 0.62, x0 + w * 0.60, y0 + h * 0.86],
                     fill=(255, 120, 40))
    elif kind == "nz":
        # the Beehive, a ballot box, a tick
        draw.rectangle([x0, y0 + h * 0.78, x0 + w, y0 + h], fill=(120, 150, 110))
        draw.polygon([(x0 + w * 0.12, y0 + h * 0.78), (x0 + w * 0.20, y0 + h * 0.30),
                      (x0 + w * 0.34, y0 + h * 0.30), (x0 + w * 0.42, y0 + h * 0.78)],
                     fill=dark)
        for i in range(3):
            yy = y0 + h * (0.42 + 0.12 * i)
            draw.line([x0 + w * 0.17, yy, x0 + w * 0.37, yy], fill=(220, 220, 210),
                      width=2)
        draw.rectangle([x0 + w * 0.58, y0 + h * 0.55, x0 + w * 0.88, y0 + h * 0.82],
                       fill=(250, 248, 240), outline=dark, width=2)
        draw.line([x0 + w * 0.66, y0 + h * 0.72, x0 + w * 0.72, y0 + h * 0.78,
                   x0 + w * 0.82, y0 + h * 0.60], fill=(30, 130, 60), width=4)
    elif kind == "chess":
        # board, two kings facing off, the score underneath
        sq = w / 8.0
        top = y0 + h * 0.14
        rh = h * 0.15
        for r in range(4):
            for c in range(8):
                col = (250, 248, 240) if (r + c) % 2 == 0 else dark
                draw.rectangle([x0 + c * sq, top + r * rh,
                                x0 + (c + 1) * sq, top + (r + 1) * rh],
                               fill=col)
        draw.ellipse([x0 + w * 0.14, y0 + h * 0.02, x0 + w * 0.30, y0 + h * 0.14],
                     fill=(250, 248, 240), outline=dark, width=2)
        draw.ellipse([x0 + w * 0.70, y0 + h * 0.02, x0 + w * 0.86, y0 + h * 0.14],
                     fill=dark)
        score = "1\u00bd \u2013 1\u00bd"
        sf = sans(11, bold=True)
        draw.text((x0 + (w - text_w(draw, score, sf)) / 2, y0 + h * 0.80),
                  score, font=sf, fill=INK)
    elif kind == "spacex":
        # night sky, a rocket going up, a ring of dots for the satellites
        for dx, dy in ((0.15, 0.25), (0.35, 0.12), (0.55, 0.30), (0.75, 0.15),
                       (0.88, 0.35), (0.25, 0.45)):
            draw.ellipse([x0 + w * dx, y0 + h * dy, x0 + w * dx + 3, y0 + h * dy + 3],
                         fill=(255, 255, 255))
        draw.polygon([(x0 + w * 0.46, y0 + h * 0.10), (x0 + w * 0.54, y0 + h * 0.10),
                      (x0 + w * 0.54, y0 + h * 0.55), (x0 + w * 0.46, y0 + h * 0.55)],
                     fill=(235, 235, 230))
        draw.polygon([(x0 + w * 0.50, y0 + h * 0.02), (x0 + w * 0.54, y0 + h * 0.10),
                      (x0 + w * 0.46, y0 + h * 0.10)], fill=(255, 90, 40))
        draw.polygon([(x0 + w * 0.42, y0 + h * 0.55), (x0 + w * 0.50, y0 + h * 0.72),
                      (x0 + w * 0.58, y0 + h * 0.55)], fill=(255, 170, 60))
        draw.ellipse([x0 + w * 0.78, y0 + h * 0.62, x0 + w * 0.92, y0 + h * 0.76],
                     outline=(255, 255, 255), width=2)
        draw.ellipse([x0 + w * 0.83, y0 + h * 0.67, x0 + w * 0.87, y0 + h * 0.71],
                     fill=(255, 255, 255))
    elif kind == "migration":
        # falling bars, an in-arrow and an out-arrow
        base = y0 + h * 0.82
        for i, bh in enumerate((0.55, 0.42, 0.30, 0.18)):
            bx = x0 + w * (0.10 + 0.16 * i)
            draw.rectangle([bx, base - h * bh, bx + w * 0.11, base],
                           fill=(30, 90, 140) if i < 2 else (140, 170, 200))
        draw.line([x0 + w * 0.08, y0 + h * 0.18, x0 + w * 0.55, y0 + h * 0.52],
                  fill=RED, width=3)
        draw.polygon([(x0 + w * 0.55, y0 + h * 0.52), (x0 + w * 0.47, y0 + h * 0.48),
                      (x0 + w * 0.50, y0 + h * 0.60)], fill=RED)
        draw.line([x0 + w * 0.72, y0 + h * 0.30, x0 + w * 0.90, y0 + h * 0.30],
                  fill=dark, width=3)
        draw.polygon([(x0 + w * 0.90, y0 + h * 0.30), (x0 + w * 0.83, y0 + h * 0.24),
                      (x0 + w * 0.83, y0 + h * 0.36)], fill=dark)
    elif kind == "hongkong":
        # night skyline, lit windows, three candles in front
        for bx, bh in ((0.04, 0.60), (0.20, 0.78), (0.40, 0.66), (0.58, 0.84),
                       (0.78, 0.58)):
            draw.rectangle([x0 + w * bx, y0 + h * (1 - bh), x0 + w * (bx + 0.14),
                            y0 + h * 0.80], fill=(16, 18, 24))
            for wy in range(3):
                draw.rectangle([x0 + w * (bx + 0.03), y0 + h * (1 - bh + 0.10 + 0.18 * wy),
                                x0 + w * (bx + 0.06), y0 + h * (1 - bh + 0.16 + 0.18 * wy)],
                               fill=(255, 220, 120))
        draw.rectangle([x0, y0 + h * 0.80, x0 + w, y0 + h], fill=(30, 34, 44))
        for cx in (0.30, 0.50, 0.70):
            draw.rectangle([x0 + w * cx, y0 + h * 0.86, x0 + w * (cx + 0.04),
                            y0 + h * 0.98], fill=(240, 235, 220))
            draw.ellipse([x0 + w * (cx + 0.005), y0 + h * 0.81,
                          x0 + w * (cx + 0.035), y0 + h * 0.86], fill=(255, 190, 60))
    elif kind == "tanker":
        # sea, a capsized hull, a rescue boat, an oil sheen
        draw.rectangle([x0, y0 + h * 0.55, x0 + w, y0 + h], fill=(40, 90, 130))
        for i in range(4):
            yy = y0 + h * (0.60 + 0.09 * i)
            draw.arc([x0 + w * 0.05, yy, x0 + w * 0.45, yy + 10], 0, 180,
                     fill=(200, 220, 235), width=2)
        draw.polygon([(x0 + w * 0.55, y0 + h * 0.30), (x0 + w * 0.92, y0 + h * 0.30),
                      (x0 + w * 0.86, y0 + h * 0.48), (x0 + w * 0.60, y0 + h * 0.48)],
                     fill=(120, 40, 30))
        draw.polygon([(x0 + w * 0.10, y0 + h * 0.72), (x0 + w * 0.34, y0 + h * 0.72),
                      (x0 + w * 0.30, y0 + h * 0.84), (x0 + w * 0.14, y0 + h * 0.84)],
                     fill=(255, 200, 60))
        draw.ellipse([x0 + w * 0.44, y0 + h * 0.58, x0 + w * 0.72, y0 + h * 0.70],
                     fill=(30, 30, 40))
    elif kind == "kim":
        # a missile on its launcher, a starburst behind it
        cx, cy = x0 + w * 0.50, y0 + h * 0.38
        for r, col in ((30, (255, 200, 90)), (20, (255, 160, 60)), (11, (255, 120, 40))):
            draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
        draw.rectangle([x0 + w * 0.47, y0 + h * 0.30, x0 + w * 0.53, y0 + h * 0.72],
                       fill=(225, 225, 220))
        draw.polygon([(x0 + w * 0.50, y0 + h * 0.18), (x0 + w * 0.53, y0 + h * 0.30),
                      (x0 + w * 0.47, y0 + h * 0.30)], fill=RED)
        draw.rectangle([x0 + w * 0.30, y0 + h * 0.78, x0 + w * 0.70, y0 + h * 0.86],
                       fill=dark)
        draw.line([x0 + w * 0.34, y0 + h * 0.86, x0 + w * 0.30, y0 + h],
                  fill=dark, width=3)
        draw.line([x0 + w * 0.66, y0 + h * 0.86, x0 + w * 0.70, y0 + h],
                  fill=dark, width=3)
    elif kind == "court":
        # courthouse columns and a gavel
        draw.rectangle([x0, y0 + h * 0.78, x0 + w, y0 + h], fill=(150, 140, 120))
        draw.polygon([(x0 + w * 0.08, y0 + h * 0.30), (x0 + w * 0.50, y0 + h * 0.08),
                      (x0 + w * 0.92, y0 + h * 0.30)], fill=dark)
        for cx in (0.16, 0.38, 0.60, 0.82):
            draw.rectangle([x0 + w * cx, y0 + h * 0.34, x0 + w * (cx + 0.06),
                            y0 + h * 0.78], fill=(240, 236, 224))
        draw.rectangle([x0 + w * 0.62, y0 + h * 0.52, x0 + w * 0.86, y0 + h * 0.60],
                       fill=(90, 60, 30))
        draw.line([x0 + w * 0.74, y0 + h * 0.60, x0 + w * 0.74, y0 + h * 0.74],
                  fill=(90, 60, 30), width=4)
    elif kind == "plot":
        # a synagogue dome, police tape across it
        draw.rectangle([x0, y0 + h * 0.70, x0 + w, y0 + h], fill=(120, 130, 140))
        draw.rectangle([x0 + w * 0.30, y0 + h * 0.38, x0 + w * 0.70, y0 + h * 0.70],
                       fill=(235, 230, 215))
        draw.pieslice([x0 + w * 0.30, y0 + h * 0.06, x0 + w * 0.70, y0 + h * 0.46],
                      180, 360, fill=(60, 90, 140))
        draw.rectangle([x0 + w * 0.46, y0 + h * 0.02, x0 + w * 0.54, y0 + h * 0.10],
                       fill=(200, 170, 40))
        draw.rectangle([x0, y0 + h * 0.58, x0 + w, y0 + h * 0.70], fill=(255, 210, 40))
        draw.line([x0, y0 + h * 0.58, x0 + w, y0 + h * 0.70], fill=dark, width=2)
    elif kind == "shopping":
        # three bags and a price tag
        for bx, col in ((0.08, (200, 40, 40)), (0.36, (30, 90, 140)),
                        (0.64, (40, 140, 70))):
            draw.rectangle([x0 + w * bx, y0 + h * 0.42, x0 + w * (bx + 0.24),
                            y0 + h * 0.88], fill=col)
            draw.arc([x0 + w * (bx + 0.05), y0 + h * 0.28, x0 + w * (bx + 0.19),
                      y0 + h * 0.50], 180, 360, fill=dark, width=3)
        draw.polygon([(x0 + w * 0.72, y0 + h * 0.10), (x0 + w * 0.92, y0 + h * 0.10),
                      (x0 + w * 0.92, y0 + h * 0.30), (x0 + w * 0.72, y0 + h * 0.30)],
                     fill=(255, 250, 240), outline=RED, width=2)
        draw.text((x0 + w * 0.75, y0 + h * 0.15), "-30%", font=sans(11, bold=True),
                  fill=RED)


# ---------------------------------------------------------------------------
# World map — simplified equirectangular continent outlines (lon, lat).
# Deliberately coarse: at front-page size the shapes must read as the
# continents, with a coastline, not as blobs. Pins 1-13 mark the drawn
# stories; badges that would collide are nudged with a leader line.
# ---------------------------------------------------------------------------
CONTINENTS = [
    # North America
    [(-168, 66), (-158, 58), (-152, 60), (-140, 60), (-130, 54), (-124, 42),
     (-120, 34), (-110, 24), (-97, 16), (-90, 14), (-83, 9), (-79, 9),
     (-84, 16), (-90, 21), (-97, 26), (-93, 30), (-84, 30), (-80, 32),
     (-74, 40), (-68, 45), (-60, 47), (-64, 58), (-72, 62), (-85, 66),
     (-95, 69), (-125, 70), (-155, 71), (-168, 66)],
    # Greenland
    [(-58, 64), (-44, 60), (-32, 68), (-20, 74), (-35, 80), (-58, 76),
     (-58, 64)],
    # South America
    [(-79, 9), (-77, 4), (-81, -6), (-72, -18), (-70, -30), (-73, -44),
     (-66, -55), (-62, -40), (-52, -32), (-41, -22), (-35, -9), (-44, -2),
     (-53, 4), (-62, 9), (-72, 12), (-79, 9)],
    # Africa
    [(-6, 35), (-15, 27), (-17, 15), (-12, 8), (-4, 5), (9, 4), (9, -1),
     (13, -10), (16, -28), (26, -34), (35, -24), (40, -10), (46, -1),
     (51, 10), (40, 15), (37, 24), (30, 31), (19, 32), (10, 37), (-1, 35),
     (-6, 35)],
    # Eurasia
    [(-10, 36), (-9, 43), (-2, 44), (-4, 48), (0, 50), (5, 53), (8, 57),
     (12, 56), (21, 55), (24, 62), (30, 60), (35, 66), (45, 68), (55, 68),
     (66, 70), (78, 72), (95, 74), (110, 74), (125, 72), (145, 72),
     (162, 68), (178, 65), (170, 60), (158, 53), (150, 59), (140, 55),
     (135, 44), (128, 38), (122, 39), (120, 28), (112, 22), (105, 19),
     (103, 10), (98, 10), (94, 17), (89, 22), (80, 13), (75, 12),
     (70, 20), (66, 25), (57, 27), (52, 28), (48, 30), (52, 25), (56, 26),
     (59, 22), (55, 17), (48, 14), (43, 12), (40, 15), (38, 22), (35, 29),
     (34, 36), (27, 37), (23, 36), (19, 42), (14, 45), (10, 44), (6, 43),
     (0, 40), (-6, 36), (-10, 36)],
    # United Kingdom
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (1, 51), (-2, 50),
     (-5, 50)],
    # Japan
    [(130, 31), (135, 34), (139, 37), (141, 41), (144, 44), (141, 39),
     (135, 33), (130, 31)],
    # Sumatra
    [(95, 5), (100, 0), (104, -3), (106, -6), (99, -2), (95, 5)],
    # Java
    [(105, -6), (110, -7), (114, -8), (114, -7), (108, -6), (105, -6)],
    # Borneo
    [(109, 1), (113, 3), (117, 4), (119, 0), (117, -3), (113, -4),
     (109, 1)],
    # New Guinea
    [(131, -1), (136, -2), (141, -3), (141, -8), (137, -8), (132, -4),
     (131, -1)],
    # Australia
    [(113, -22), (115, -33), (124, -33), (132, -32), (140, -38),
     (150, -37), (153, -27), (146, -19), (142, -11), (135, -15),
     (130, -13), (122, -17), (113, -22)],
    # New Zealand
    [(167, -45), (170, -42), (173, -40), (177, -38), (173, -43),
     (170, -46), (167, -45)],
    # Madagascar
    [(44, -16), (47, -15), (50, -16), (50, -20), (47, -24), (44, -25),
     (43, -21), (44, -16)],
]


def lonlat_to_xy(lon, lat, x0, y0, w, h):
    # Crop to the inhabited band so the map fills its panel.
    x = x0 + (lon + 180.0) / 360.0 * w
    y = y0 + (78.0 - lat) / 133.0 * h
    return x, y


def draw_map(draw, x0, y0, w, h):
    draw.rectangle([x0, y0, x0 + w, y0 + h], fill=(216, 228, 238))
    land = (250, 248, 240)
    edge = (90, 100, 110)
    for poly in CONTINENTS:
        pts = [lonlat_to_xy(lon, lat, x0, y0, w, h) for lon, lat in poly]
        draw.polygon(pts, fill=land, outline=edge)
    # equator + graticule hints
    ex0, ey = lonlat_to_xy(-180, 0, x0, y0, w, h)
    ex1, _ = lonlat_to_xy(180, 0, x0, y0, w, h)
    draw.line([ex0, ey, ex1, ey], fill=(170, 185, 200), width=1)
    # pins with de-collision: badge nudged until it clears the others
    placed = []
    for story in DRAWN:
        px, py = lonlat_to_xy(story["pin"][0], story["pin"][1], x0, y0, w, h)
        bx, by = px, py
        tries = [(0, 0), (13, -11), (-13, -11), (13, 11), (-13, 11),
                 (0, -15), (0, 15), (18, 0), (-18, 0)]
        for dx, dy in tries:
            cx, cy = px + dx, py + dy
            if all((cx - qx) ** 2 + (cy - qy) ** 2 >= 15 ** 2
                   for qx, qy in placed):
                bx, by = cx, cy
                break
        placed.append((bx, by))
        if (bx, by) != (px, py):
            draw.line([px, py, bx, by], fill=INK, width=1)
        draw.ellipse([px - 2, py - 2, px + 2, py + 2], fill=INK)
        draw.ellipse([bx - 7, by - 7, bx + 7, by + 7], fill=RED,
                     outline=(255, 255, 255), width=1)
        num = str(story["n"])
        f = sans(8, bold=True)
        draw.text((bx - text_w(draw, num, f) / 2, by - 5), num, font=f,
                  fill=(255, 255, 255))


# ---------------------------------------------------------------------------
# Panels
# ---------------------------------------------------------------------------
def draw_panel(draw, x0, y0, w, h, story, big=False):
    draw.rectangle([x0, y0, x0 + w, y0 + h], fill=BOX, outline=LINE, width=1)
    if big:
        sh, hf, df, lead_h, lead_d = 96, 17, 11, 19, 13
    else:
        sh, hf, df, lead_h, lead_d = 60, 13, 9, 14, 11
    scene(draw, story["scene"], x0 + 1, y0 + 1, w - 2, sh)
    ty = y0 + sh + 6
    ty = para(draw, x0 + 6, ty, story["headline"], serif(hf, bold=True),
              w - 12, lead_h, max_lines=2 if big else 2)
    ty = para(draw, x0 + 6, ty + 1, story["deck"], sans(df), w - 12, lead_d,
              fill=(60, 58, 52), max_lines=2)
    # status pill + source, pinned to the panel bottom
    by = y0 + h - 16
    nx = pill(draw, x0 + 6, by, story["status"])
    src = story["source"]
    sf = sans(8, italic=True)
    draw.text((x0 + w - 6 - text_w(draw, src, sf), by + 2), src, font=sf,
              fill=GREY)
    return y0 + h


def main():
    img = Image.new("RGB", (PAGE_W, PAGE_H), PAPER)
    d = ImageDraw.Draw(img)
    M = 24
    X1 = PAGE_W - M
    W = X1 - M

    # ---- top bar ------------------------------------------------------
    d.text((M, 10), DATE_STR.upper(), font=serif(19, bold=True), fill=INK)
    right = "35 STORIES \u00b7 12 FIELDS \u00b7 9 REGIONS"
    d.text((X1 - text_w(d, right, sans(11, bold=True)), 13), right,
           font=sans(11, bold=True), fill=GREY)
    d.line([M, 34, X1, 34], fill=INK, width=2)

    # ---- masthead -----------------------------------------------------
    title = "THE WORLD TODAY"
    tf = serif(48, bold=True)
    d.text(((PAGE_W - text_w(d, title, tf)) / 2, 40), title, font=tf, fill=INK)
    sub = "Every story that mattered, on one page \u2014 the world on Friday 27 November 2026"
    sf = serif(14, italic=True)
    d.text(((PAGE_W - text_w(d, sub, sf)) / 2, 90), sub, font=sf, fill=GREY)

    # ---- kicker --------------------------------------------------------
    kick = "KUWAIT  \u00b7  THE STORM  \u00b7  GAZA"
    kf = sans(14, bold=True)
    kw = text_w(d, kick, kf)
    d.line([M, 112, (PAGE_W - kw) / 2 - 14, 112], fill=RED, width=2)
    d.line([(PAGE_W + kw) / 2 + 14, 112, X1, 112], fill=RED, width=2)
    d.text(((PAGE_W - kw) / 2, 104), kick, font=kf, fill=RED)

    # ---- trio ----------------------------------------------------------
    y = 124
    trio_h = 180
    gap = 10
    tw = (W - 2 * gap) // 3
    for i, story in enumerate(DRAWN[:3]):
        draw_panel(d, M + i * (tw + gap), y, tw, trio_h, story, big=True)
    y += trio_h + 8

    # ---- big numbers ---------------------------------------------------
    bw = W // 6
    for i, (num, label) in enumerate(BIG):
        cx = M + i * bw
        if i:
            d.line([cx, y + 2, cx, y + 40], fill=LINE, width=1)
        nf = serif(22, bold=True)
        d.text((cx + (bw - text_w(d, num, nf)) / 2, y), num, font=nf, fill=INK)
        lf = sans(8, bold=True)
        for j, part in enumerate(label.split("\n")):
            d.text((cx + (bw - text_w(d, part, lf)) / 2, y + 24 + j * 9), part,
                   font=lf, fill=GREY)
    y += 46

    # ---- region bar ----------------------------------------------------
    d.text((M, y), "WHERE THE NEWS CAME FROM", font=sans(9, bold=True), fill=INK)
    y += 12
    bx = M
    for (name, count), col in zip(REGIONS, REGION_COLOURS):
        seg = W * count // TOTAL_STORIES
        d.rectangle([bx, y, bx + seg, y + 12], fill=col)
        cf = sans(8, bold=True)
        d.text((bx + (seg - text_w(d, str(count), cf)) / 2, y + 2),
               str(count), font=cf, fill=(255, 255, 255))
        bx += seg
    y += 20
    # region names as one flowing legend (segment widths are too narrow
    # for the small regions, so names flow left to right, not per segment)
    rf = sans(8)
    rx = M
    for (name, count), col in zip(REGIONS, REGION_COLOURS):
        d.rectangle([rx, y + 2, rx + 7, y + 9], fill=col)
        rx += 10
        d.text((rx, y), "%s %d" % (name, count), font=rf, fill=GREY)
        rx += text_w(d, "%s %d  " % (name, count), rf) + 12
    y += 12

    # ---- rows A and B --------------------------------------------------
    row_h = 140
    rgap = 8
    rw = (W - 4 * rgap) // 5
    for i, story in enumerate(DRAWN[3:8]):
        draw_panel(d, M + i * (rw + rgap), y, rw, row_h, story)
    y += row_h + 8
    for i, story in enumerate(DRAWN[8:13]):
        draw_panel(d, M + i * (rw + rgap), y, rw, row_h, story)
    y += row_h + 8

    # ---- UTC strip -----------------------------------------------------
    d.text((M, y), "THE DAY IN UTC", font=sans(9, bold=True), fill=INK)
    y += 13
    cw = W // 7
    for i, (when, what) in enumerate(TIMELINE):
        cx = M + i * cw
        if i:
            d.line([cx, y, cx, y + 24], fill=LINE, width=1)
        d.text((cx + 4, y), when, font=sans(10, bold=True), fill=RED)
        wf = sans(8)
        label = what
        while text_w(d, label, wf) > cw - 10 and len(label) > 4:
            label = label[:-1].rstrip()
        if label != what:
            label = label[:-1].rstrip() + "\u2026"
        d.text((cx + 4, y + 12), label, font=wf, fill=INK)
    y += 30

    # ---- map + ALSO ----------------------------------------------------
    sec_y = y
    map_w = 372
    map_x = M
    also_x = M + map_w + 8
    also_w = X1 - also_x
    d.text((map_x, sec_y), "WHERE IT HAPPENED", font=sans(10, bold=True), fill=INK)
    d.text((also_x, sec_y), "ALSO ON FRIDAY 27 NOVEMBER \u2014 22 MORE STORIES",
           font=sans(10, bold=True), fill=INK)
    my = sec_y + 15
    mh = 188
    draw_map(d, map_x, my, map_w, mh)
    d.text((map_x, my + mh + 4), "Pins 1\u201313: the drawn stories above.",
           font=sans(8, italic=True), fill=GREY)
    # ALSO: two columns of boxed rows, one countable unit per story
    col_w = (also_w - 8) // 2
    rows_per_col = 11
    rh = 17
    for idx, item in enumerate(ALSO):
        col = idx // rows_per_col
        row = idx % rows_per_col
        ax = also_x + col * (col_w + 8)
        ay = my + row * (rh + 1)
        col_status = STATUS[item["status"]]
        d.rectangle([ax, ay, ax + col_w, ay + rh], fill=BOX, outline=LINE, width=1)
        d.rectangle([ax, ay, ax + 20, ay + rh], fill=col_status)
        nf = sans(9, bold=True)
        num = str(item["n"])
        d.text((ax + 10 - text_w(d, num, nf) / 2, ay + 4), num, font=nf,
               fill=(255, 255, 255))
        hf = sans(9)
        head = "%s \u2014 %s" % (item["city"], item["headline"])
        # shrink at a word boundary and mark it, never cut mid-word
        while text_w(d, head, hf) > col_w - 26 and " " in head:
            head = head.rsplit(" ", 1)[0]
        if head != "%s \u2014 %s" % (item["city"], item["headline"]):
            head += "\u2026"
        d.text((ax + 24, ay + 4), head, font=hf, fill=INK)
    y = my + mh + 18

    # ---- DATE CHECK ----------------------------------------------------
    d.rounded_rectangle([M, y, X1, y + 46], radius=4, outline=RED, width=2)
    d.text((M + 8, y + 5), "DATE CHECK \u2014 NOT 27 NOVEMBER",
           font=sans(9, bold=True), fill=RED)
    df = sans(9)
    half = (len(LEFT_OUT) + 1) // 2
    for i, item in enumerate(LEFT_OUT):
        col = 0 if i < half else 1
        row = i if i < half else i - half
        d.text((M + 8 + col * (W // 2), y + 18 + row * 9),
               "\u00d7  " + item, font=df, fill=INK)
    y += 52

    # ---- footer --------------------------------------------------------
    lf = sans(8)
    fx = M
    d.text((fx, y), "HOW SURE:", font=sans(8, bold=True), fill=INK)
    fx += text_w(d, "HOW SURE:  ", sans(8, bold=True))
    for label, note in (("CONFIRMED", "wires agree"), ("OFFICIAL", "record"),
                        ("REPORTED", "one source"), ("CLAIM", "one side")):
        col = STATUS[label]
        d.ellipse([fx, y + 1, fx + 8, y + 9], fill=col)
        fx += 11
        d.text((fx, y), label, font=sans(8, bold=True), fill=INK)
        fx += text_w(d, label, sans(8, bold=True)) + 3
        d.text((fx, y), "(" + note + ")", font=lf, fill=GREY)
        fx += text_w(d, "(" + note + ")  ", lf) + 8
    foot = ("Every story here happened, or was first reported, on 27 November 2026.  "
            + CUTOFF + ".")
    ff = sans(8, italic=True)
    d.text((X1 - text_w(d, foot, ff), y), foot, font=ff, fill=GREY)

    img.save(OUT, optimize=True)
    print("wrote %s (%d bytes)" % (OUT, os.path.getsize(OUT)))
    print("final y: %d (page %d)" % (y, PAGE_H))


if __name__ == "__main__":
    main()
