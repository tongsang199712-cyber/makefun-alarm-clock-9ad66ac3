"""World's Worst Alarm Clock: Wake the Cat — make.fun entry.

Writes one caption-free funny image to /output/entry.png
(program/v1 protocol). Output resolution: $MAKEFUN_OUTPUT_DIR/entry.png
when that variable is set (local testing), otherwise
/output/entry.png, falling back to output/entry.png when /output is
not writable.

Gate (from the kit): /output/entry.png must be a whole PNG or JPEG,
at most 1 MiB (1,048,576 bytes) and at most 1024x1024 pixels. The
judge brief weighs, in order: a single funny caption-free image of a
hopelessly useless alarm clock straining to wake an impossibly
sleepy orange cat, with no text in the picture; a visual gag that
reads instantly; expressive, exaggerated poses and faces; original
characters and scene; and a clear, uncluttered composition.

Scene design:
- Left: a twin-bell alarm clock character throwing its whole body
  into the job — bells rattling with motion arcs, face squeezed in
  effort, mouth open mid-shout, sweat drops flying, little legs
  braced as it leans toward the cat and tickles its nose with a
  feather. The clock face carries tick marks only, no numerals, so
  the picture holds no text of any kind.
- Right: a big orange cat sprawled on its pillow in perfect bliss —
  eyes shut, tongue tip out, belly up under a teal blanket, one paw
  stretched out to press the clock's snooze button without waking,
  dreaming of fish in a bubble above its head.
- The contrast is the joke: maximum frantic effort against total,
  comfortable refusal. One simple dawn-bedroom scene, two strong
  silhouettes, nothing else competing for attention.
- Second-pass improvements after viewing the first render: the
  cat's paw now lands squarely on the clock's snooze button (the
  first draft pressed the clock's rim, which read as a wave); the
  tickle feather is a big filled plume at the cat's nose instead
  of faint arcs lost behind the paw; the cat's far ear is attached
  to its head; and the dream bubble moved clear of the window sun
  so the fish reads at a glance.

The picture is drawn procedurally with Pillow at 2048x2048 and
downscaled to 1024x1024 for smooth edges. It is fully deterministic:
no randomness, no clock, no network, no fonts.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from PIL import Image, ImageDraw

S = 2048  # supersampled canvas, downscaled to 1024 at the end
OUT_SIZE = 1024
MAX_BYTES = 1_048_576

# Palette: warm dawn room, red clock, orange cat, teal blanket.
WALL = (250, 231, 199)
WALL_SHADE = (243, 214, 174)
FLOOR = (196, 138, 92)
RUG = (176, 84, 72)
RUG_RING = (222, 158, 118)
CLOCK_RED = (206, 54, 48)
CLOCK_DARK = (150, 34, 32)
FACE = (255, 248, 230)
INK = (58, 38, 32)
CAT = (240, 140, 52)
CAT_DARK = (204, 102, 30)
CAT_CREAM = (255, 226, 188)
PINK = (242, 140, 150)
BLANKET = (64, 150, 150)
BLANKET_DARK = (44, 116, 118)
PILLOW = (255, 252, 244)
SWEAT = (110, 180, 230)
SUN = (252, 196, 84)
WINDOW = (168, 208, 226)


def rr(d, box, radius, **kw):
    d.rounded_rectangle(box, radius=radius, **kw)


def draw_room(d):
    """Dawn bedroom backdrop: wall, floor, rug, window with sun."""
    d.rectangle([0, 0, S, S], fill=WALL)
    d.rectangle([0, 1500, S, S], fill=FLOOR)
    d.rectangle([0, 1480, S, 1520], fill=WALL_SHADE)
    # Oval rug under the bed.
    d.ellipse([180, 1560, 1900, 1980], fill=RUG)
    d.ellipse([300, 1620, 1780, 1920], fill=RUG_RING)
    d.ellipse([430, 1670, 1650, 1870], fill=RUG)
    # Window top-right with a rising sun and two rays.
    rr(d, [1560, 120, 1960, 520], 36, fill=WINDOW, outline=INK, width=14)
    d.ellipse([1680, 300, 1900, 520], fill=SUN, outline=INK, width=10)
    d.line([1760, 120, 1760, 520], fill=INK, width=12)
    d.line([1560, 320, 1960, 320], fill=INK, width=12)
    d.polygon([(1560, 120), (1420, 120), (1560, 420)], fill=(214, 120, 96))
    d.polygon([(1960, 120), (2048, 120), (1960, 420)], fill=(214, 120, 96))


def draw_bed(d):
    """Mattress, pillow and blanket on the right side of the room."""
    rr(d, [900, 1240, 2000, 1560], 60, fill=(232, 222, 204),
       outline=INK, width=12)
    rr(d, [900, 1240, 2000, 1360], 60, fill=PILLOW, outline=INK, width=12)
    # Pillow the cat's head rests on.
    rr(d, [1080, 1060, 1560, 1330], 110, fill=PILLOW, outline=INK, width=12)
    # Teal blanket over the cat's lower body, with a folded edge.
    rr(d, [1240, 1260, 2000, 1560], 60, fill=BLANKET, outline=INK, width=12)
    d.line([1240, 1360, 2000, 1360], fill=BLANKET_DARK, width=16)


def draw_cat(d):
    """The impossibly sleepy orange cat, sprawled in total bliss."""
    # Tail curling out from under the blanket, striped.
    d.arc([1720, 1180, 2020, 1460], start=300, end=120, fill=CAT, width=64)
    d.arc([1720, 1180, 2020, 1460], start=300, end=120, fill=INK, width=8)
    for a0, a1 in ((330, 345), (355, 370), (20, 35)):
        d.arc([1720, 1180, 2020, 1460], start=a0, end=a1,
              fill=CAT_DARK, width=64)
    # Body: a big soft oval sunk into the pillow and mattress.
    d.ellipse([1060, 980, 1800, 1420], fill=CAT, outline=INK, width=14)
    # Cream belly patch.
    d.ellipse([1240, 1120, 1640, 1380], fill=CAT_CREAM)
    # Body stripes.
    for x in (1160, 1260, 1360):
        d.arc([x, 1010, x + 130, 1160], start=200, end=340,
              fill=CAT_DARK, width=26)
    # Head resting on the pillow.
    d.ellipse([1060, 760, 1480, 1140], fill=CAT, outline=INK, width=14)
    # Ears.
    d.polygon([(1100, 820), (1120, 660), (1260, 760)], fill=CAT,
              outline=INK, width=12)
    d.polygon([(1370, 800), (1450, 660), (1500, 840)], fill=CAT,
              outline=INK, width=12)
    d.polygon([(1130, 790), (1140, 700), (1220, 760)], fill=PINK)
    d.polygon([(1405, 780), (1450, 700), (1475, 810)], fill=PINK)
    # Forehead stripes.
    for x in (1220, 1290, 1360):
        d.line([x, 790, x - 10, 860], fill=CAT_DARK, width=20)
    # Blissfully closed eyes: two downward curves.
    d.arc([1140, 920, 1260, 1010], start=15, end=165, fill=INK, width=18)
    d.arc([1330, 920, 1450, 1010], start=15, end=165, fill=INK, width=18)
    # Nose and a small contented mouth with tongue tip out.
    d.polygon([(1280, 990), (1330, 990), (1305, 1025)], fill=PINK,
              outline=INK, width=8)
    d.arc([1260, 1010, 1305, 1060], start=0, end=180, fill=INK, width=12)
    d.arc([1305, 1010, 1350, 1060], start=0, end=180, fill=INK, width=12)
    d.ellipse([1285, 1040, 1325, 1095], fill=PINK, outline=INK, width=8)
    # Whiskers.
    for y0, y1 in ((990, 970), (1010, 1010), (1030, 1050)):
        d.line([1060, y0, 1160, y1], fill=INK, width=9)
        d.line([1450, y1, 1550, y0], fill=INK, width=9)
    # The clock's feather, tickling the cat's nose to no effect:
    # a big white plume drawn over the muzzle so it reads clearly.
    d.line([1020, 1000, 1265, 1025], fill=INK, width=14)
    d.polygon([(1035, 1045), (1135, 990), (1265, 1005), (1280, 1055),
               (1190, 1110), (1065, 1090)], fill=(250, 250, 250),
              outline=INK, width=10)
    for i in range(4):
        d.line([1080 + i * 48, 1050, 1145 + i * 48, 1000], fill=INK, width=8)
    # Front paw stretched up-left, pressing the clock's snooze
    # button (the yellow button on top of the clock at ~(560, 615))
    # without the cat ever opening its eyes.
    d.line([1130, 1150, 640, 660], fill=CAT, width=110)
    d.ellipse([540, 540, 720, 690], fill=CAT, outline=INK, width=12)
    for x in (600, 635, 670):
        d.line([x, 640, x, 675], fill=INK, width=9)
    # Dream bubble with a fish: no letters, pure picture. Kept clear
    # of the window so the fish reads at a glance.
    for cx, cy, r in ((1400, 680, 24), (1445, 615, 34), (1520, 500, 105),
                      (1625, 470, 80), (1575, 575, 90)):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255),
                  outline=INK, width=10)
    d.ellipse([1470, 455, 1635, 545], fill=(120, 180, 220),
               outline=INK, width=10)
    d.polygon([(1635, 500), (1695, 455), (1695, 545)], fill=(120, 180, 220),
              outline=INK, width=10)
    d.ellipse([1500, 478, 1528, 506], fill=INK)
    d.arc([1575, 475, 1625, 525], start=270, end=90, fill=INK, width=9)


def draw_clock(d):
    """The hopeless alarm clock, straining with everything it has."""
    cx, cy, r = 560, 980, 330
    # Little legs braced wide, leaning toward the cat.
    d.line([cx - 150, cy + r - 30, cx - 260, cy + r + 190], fill=INK, width=44)
    d.line([cx + 150, cy + r - 30, cx + 300, cy + r + 190], fill=INK, width=44)
    d.ellipse([cx - 340, cy + r + 160, cx - 180, cy + r + 230], fill=INK)
    d.ellipse([cx + 220, cy + r + 160, cx + 400, cy + r + 230], fill=INK)
    # Bells on top, tilted as they rattle, with motion arcs.
    d.pieslice([cx - 330, cy - r - 190, cx - 60, cy - r + 80], start=180,
               end=360, fill=CLOCK_RED, outline=INK, width=12)
    d.pieslice([cx + 60, cy - r - 190, cx + 330, cy - r + 80], start=180,
               end=360, fill=CLOCK_RED, outline=INK, width=12)
    d.line([cx - 200, cy - r - 40, cx - 160, cy - r + 60], fill=INK, width=20)
    d.line([cx + 200, cy - r - 40, cx + 160, cy - r + 60], fill=INK, width=20)
    # Hammer blurred between the bells.
    d.ellipse([cx - 40, cy - r - 150, cx + 40, cy - r - 70], fill=INK)
    d.line([cx, cy - r - 70, cx, cy - r + 30], fill=INK, width=20)
    for i, rr_ in enumerate((430, 510, 590)):
        d.arc([cx - rr_, cy - rr_, cx + rr_, cy + rr_], start=300, end=40,
              fill=(214, 120, 96), width=22)
        d.arc([cx - rr_, cy - rr_, cx + rr_, cy + rr_], start=140, end=240,
              fill=(214, 120, 96), width=22)
    # Snooze button on top — the cat's paw is pressing it.
    rr(d, [cx - 90, cy - r - 60, cx + 90, cy - r + 10], 30, fill=SUN,
       outline=INK, width=12)
    # Body: red rim, cream face.
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=CLOCK_RED,
              outline=INK, width=16)
    d.ellipse([cx - r + 55, cy - r + 55, cx + r - 55, cy + r - 55],
              fill=FACE, outline=INK, width=10)
    # Tick marks only — no numerals, no text anywhere.
    import math
    for k in range(12):
        a = math.radians(k * 30)
        x0 = cx + (r - 95) * math.sin(a)
        y0 = cy - (r - 95) * math.cos(a)
        x1 = cx + (r - 130) * math.sin(a)
        y1 = cy - (r - 130) * math.cos(a)
        d.line([x0, y0, x1, y1], fill=INK, width=14)
    # Hands at seven o'clock: minute up, hour down-left.
    d.line([cx, cy, cx, cy - 190], fill=INK, width=26)
    d.line([cx, cy, cx - 120, cy + 130], fill=CLOCK_DARK, width=34)
    d.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], fill=INK)
    # Straining face: squeezed eyes, open shouting mouth.
    d.line([cx - 150, cy - 150, cx - 70, cy - 110], fill=INK, width=22)
    d.line([cx - 150, cy - 70, cx - 70, cy - 110], fill=INK, width=22)
    d.line([cx + 150, cy - 150, cx + 70, cy - 110], fill=INK, width=22)
    d.line([cx + 150, cy - 70, cx + 70, cy - 110], fill=INK, width=22)
    d.ellipse([cx - 70, cy + 90, cx + 70, cy + 230], fill=(120, 40, 40),
              outline=INK, width=12)
    d.ellipse([cx - 40, cy + 170, cx + 40, cy + 225], fill=PINK)
    # Sweat drops flying off.
    for sx, sy in ((cx - 380, cy - 120), (cx + 370, cy - 180),
                   (cx - 350, cy + 60), (cx + 390, cy + 40)):
        d.polygon([(sx, sy - 55), (sx - 30, sy + 25), (sx + 30, sy + 25)],
                  fill=SWEAT, outline=INK, width=8)
        d.ellipse([sx - 30, sy + 5, sx + 30, sy + 55], fill=SWEAT,
                  outline=INK, width=8)
    # One arm reaching toward the cat's nose; the feather it holds
    # is drawn in draw_cat so the plume sits on top of the cat.
    d.line([cx + r - 40, cy + 60, 1010, 990], fill=INK, width=36)
    d.ellipse([990, 960, 1050, 1020], fill=INK)
    # Other arm flailing up in frustration.
    d.line([cx - r + 30, cy - 40, cx - r - 130, cy - 260], fill=INK, width=36)
    d.ellipse([cx - r - 170, cy - 310, cx - r - 90, cy - 230], fill=INK)


def build_image() -> Image.Image:
    img = Image.new("RGB", (S, S), WALL)
    d = ImageDraw.Draw(img)
    draw_room(d)
    draw_bed(d)
    draw_clock(d)
    draw_cat(d)
    return img.resize((OUT_SIZE, OUT_SIZE), Image.LANCZOS)


def write_entry(img: Image.Image) -> str:
    """Save the image to the resolved output path, then verify it."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    candidates = []
    if env_dir:
        candidates.append(os.path.join(env_dir, "entry.png"))
    candidates.append("/output/entry.png")
    candidates.append(os.path.join("output", "entry.png"))
    last_err = None
    for out in candidates:
        try:
            os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
            img.save(out, format="PNG", optimize=True)
            return out
        except OSError as err:
            last_err = err
    raise OSError(f"could not write entry.png: {last_err}")


def validate(path: str) -> tuple[int, int, int]:
    """Re-open the saved PNG and check it against the gate."""
    with Image.open(path) as img:
        img.verify()
    with Image.open(path) as img:
        w, h = img.size
        fmt = img.format
    size = os.path.getsize(path)
    assert fmt == "PNG", f"entry must be a PNG, got {fmt}"
    assert w <= OUT_SIZE and h <= OUT_SIZE, f"entry is {w}x{h}, over gate"
    assert 0 < size <= MAX_BYTES, f"entry is {size} bytes, over 1 MiB gate"
    return w, h, size


def main() -> None:
    img = build_image()
    out = write_entry(img)
    w, h, size = validate(out)
    print(f"entry.png written to {out}: {w}x{h}, {size} bytes "
          f"(gate: <=1024x1024, <= {MAX_BYTES} bytes)")


if __name__ == "__main__":
    main()
