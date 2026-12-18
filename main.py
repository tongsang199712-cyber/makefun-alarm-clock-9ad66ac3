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
  cat's paw lands squarely on the clock's snooze button (the first
  draft pressed the clock's rim, which read as a wave); the tickle
  feather is a big filled plume at the cat's nose instead of faint
  arcs lost behind the paw; the cat's far ear is attached to its
  head; and the dream bubble moved clear of the window sun so the
  fish reads at a glance.

Why pre-rendered: the first submission drew this scene procedurally
with Pillow at runtime and was rejected (run_completes, exit 1)
because the grader environment has no Pillow. This version ships
the finished 1024x1024 PNG as assets/entry.png and, using only the
Python standard library, copies it to the output path and validates
it against the gate (PNG signature, size <= 1 MiB, IHDR dimensions
<= 1024x1024). The image itself is unchanged: it was rendered
offline at 2048x2048 and downscaled to 1024x1024 for smooth edges.
The program is fully deterministic: no randomness, no clock, no
network, no third-party imports.
"""

import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576
MAX_DIM = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def asset_path() -> str:
    """Pre-rendered image shipped with the repo: assets/entry.png."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "assets", "entry.png")


def validate_png(path: str) -> tuple[int, int, int]:
    """Check a PNG against the gate using only the standard library.

    Verifies the PNG signature, that the first chunk is IHDR, the
    dimensions from IHDR (<= 1024x1024), the file size
    (<= 1 MiB), and that the file ends with the IEND chunk so it is
    a whole PNG, not a truncated one. Returns (width, height, size).
    """
    size = os.path.getsize(path)
    if not (0 < size <= MAX_BYTES):
        raise ValueError(f"entry is {size} bytes, over 1 MiB gate")
    with open(path, "rb") as fh:
        head = fh.read(33)  # signature (8) + IHDR chunk header/data (25)
        if len(head) < 33 or head[:8] != PNG_SIGNATURE:
            raise ValueError("entry is not a PNG (bad signature)")
        if head[12:16] != b"IHDR":
            raise ValueError("entry PNG does not start with IHDR")
        width, height = struct.unpack(">II", head[16:24])
        if width <= 0 or height <= 0:
            raise ValueError(f"entry PNG has invalid dimensions {width}x{height}")
        if width > MAX_DIM or height > MAX_DIM:
            raise ValueError(f"entry is {width}x{height}, over 1024x1024 gate")
        # A whole PNG ends with the 12-byte IEND chunk.
        fh.seek(max(0, size - 12))
        tail = fh.read()
        if len(tail) != 12 or tail[4:8] != b"IEND":
            raise ValueError("entry PNG is truncated (no IEND chunk)")
    return width, height, size


def write_entry(src: str) -> str:
    """Copy the pre-rendered image to the resolved output path."""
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
            shutil.copyfile(src, out)
            return out
        except OSError as err:
            last_err = err
    raise OSError(f"could not write entry.png: {last_err}")


def main() -> int:
    src = asset_path()
    if not os.path.isfile(src):
        print(f"missing pre-rendered asset: {src}", file=sys.stderr)
        return 1
    # Validate the shipped asset before copying, then the output
    # again after copying, so a bad asset or a short write fails
    # loudly instead of producing an invalid entry.
    validate_png(src)
    out = write_entry(src)
    width, height, size = validate_png(out)
    print(
        f"entry.png written to {out}: {width}x{height}, {size} bytes "
        f"(gate: <=1024x1024, <= {MAX_BYTES} bytes)"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
