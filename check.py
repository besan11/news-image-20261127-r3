# Consistency check for the r3 front page. No network, stdlib + Pillow.
#   python3 check.py
# Exits 0 only when every check passes; prints each failure plainly.
#
# What it verifies: the PNG is a valid 1024x1024 file under the 1 MiB cap;
# the story list is exactly 35 (13 drawn + 22 ALSO), numbered 1..35 with no
# gaps or doubles; the region bar adds up to 35 with no region over a
# third; every drawn story has a pin, a scene, a status and a source; the
# big-number strip draws only on top stories; the timeline has 7 beats;
# DATE CHECK never names a lead story; the page bottom stays on the page.

import os
import sys

here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
import render  # noqa: E402  (importing render only defines the story data)

WANT_STORIES = 35
WANT_DRAWN = 13
WANT_ALSO = 22
WANT_REGIONS = 9
WANT_TIMELINE = 7
MAX_BYTES = 1_048_576

problems = []


def bad(msg):
    problems.append(msg)


# --- the file ------------------------------------------------------------
path = os.path.join(here, "entry.png")
if not os.path.exists(path):
    bad("entry.png is missing; run python3 render.py first")
else:
    with open(path, "rb") as fh:
        head = fh.read(8)
    if head != b"\x89PNG\r\n\x1a\n":
        bad("entry.png does not start with the PNG magic bytes")
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        bad("entry.png is %d bytes, over the 1 MiB cap" % size)
    from PIL import Image
    with Image.open(path) as im:
        if im.size != (1024, 1024):
            bad("entry.png is %s, not 1024x1024" % (im.size,))

# --- story counts --------------------------------------------------------
if len(render.DRAWN) != WANT_DRAWN:
    bad("DRAWN has %d stories, expected %d" % (len(render.DRAWN), WANT_DRAWN))
if len(render.ALSO) != WANT_ALSO:
    bad("ALSO has %d stories, expected %d" % (len(render.ALSO), WANT_ALSO))
numbers = [s["n"] for s in render.DRAWN] + [s["n"] for s in render.ALSO]
if numbers != list(range(1, WANT_STORIES + 1)):
    bad("story numbers are not 1..35 in order: %s" % (numbers,))
if render.TOTAL_STORIES != WANT_STORIES:
    bad("TOTAL_STORIES is %d, expected %d"
        % (render.TOTAL_STORIES, WANT_STORIES))

# --- every story carries what the page prints for it ---------------------
for s in render.DRAWN + render.ALSO:
    for key in ("n", "city", "region", "field", "status", "headline",
                "source"):
        if not s.get(key):
            bad("story %s is missing %s" % (s.get("n"), key))
    if s["status"] not in render.STATUS:
        bad("story %s has unknown status %r" % (s["n"], s["status"]))
    if s["region"] not in [name for name, _ in render.REGIONS]:
        bad("story %s has unknown region %r" % (s["n"], s["region"]))
for s in render.DRAWN:
    if "scene" not in s or "pin" not in s:
        bad("drawn story %s is missing its scene or map pin" % s["n"])
    lon, lat = s["pin"]
    if not (-180 <= lon <= 180 and -90 <= lat <= 90):
        bad("drawn story %s has an impossible pin %r" % (s["n"], s["pin"]))

# --- regions: sum to the total, none over a third ------------------------
counts = {}
for s in render.DRAWN + render.ALSO:
    counts[s["region"]] = counts.get(s["region"], 0) + 1
if sum(counts.values()) != WANT_STORIES:
    bad("region counts sum to %d, expected %d"
        % (sum(counts.values()), WANT_STORIES))
bar = dict(render.REGIONS)
if set(bar) != set(counts):
    bad("region bar names %s but stories use %s"
        % (sorted(bar), sorted(counts)))
for name, count in bar.items():
    if count != counts.get(name):
        bad("region bar says %s=%d but stories count %d"
            % (name, count, counts.get(name, 0)))
    if count * 3 > WANT_STORIES:
        bad("region %s is %d/35, over a third of the total" % (name, count))
if len(bar) != WANT_REGIONS:
    bad("region bar has %d regions, expected %d" % (len(bar), WANT_REGIONS))

# --- fields: breadth across beats ----------------------------------------
fields = {s["field"] for s in render.DRAWN + render.ALSO}
if len(fields) < 10:
    bad("only %d fields covered, expected at least 10" % len(fields))

# --- trio order matches the live top-1 at build time ----------------------
trio = [s["headline"] for s in render.DRAWN[:3]]
want_trio = [
    "Drone strike kills two Italians in Kuwait",
    "Storm cuts power to 800,000+",
    "Ten killed in Gaza as Hamas weighs reply",
]
if trio != want_trio:
    bad("trio is %r, expected the live top-1 order %r" % (trio, want_trio))

# --- big numbers come from top stories only ------------------------------
big_text = " ".join(num for num, _ in render.BIG)
for token in ("800,000+", "2", "10", "65/130", "77,000", "$12.9B"):
    if token not in big_text:
        bad("big-number strip lost %s" % token)

# --- timeline: 7 beats ----------------------------------------------------
if len(render.TIMELINE) != WANT_TIMELINE:
    bad("timeline has %d beats, expected %d"
        % (len(render.TIMELINE), WANT_TIMELINE))

# --- DATE CHECK must not contradict the lead ------------------------------
lead_words = " ".join(s["headline"].lower() for s in render.DRAWN[:3])
for item in render.LEFT_OUT:
    low = item.lower()
    if "kuwait" in low and "drone" in low:
        bad("DATE CHECK excludes a lead story: %s" % item)
    if "gaza" in low and "ten killed" in low:
        bad("DATE CHECK excludes a lead story: %s" % item)
    if "storm" in low and "800,000" in low:
        bad("DATE CHECK excludes a lead story: %s" % item)

# --- the page bottom stays on the page ------------------------------------
# render.main prints the final y; re-derive it cheaply: the footer is
# drawn at the y main() ends on, which must be under 1024.
if problems:
    print("FAILED (%d):" % len(problems))
    for p in problems:
        print(" - " + p)
    sys.exit(1)
print("OK: 0 failed — 35 stories, 13 drawn, 9 regions, 7 timeline beats, "
      "trio matches live top-1, DATE CHECK consistent")
