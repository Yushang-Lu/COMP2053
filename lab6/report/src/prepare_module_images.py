"""Crop supplied code/RTL screenshots and add report annotations.

Original screenshots are retained in images/. Crops preserve the source pixels
and line numbers; only the RTL annotations add red boxes and letter markers.
Run with a Python installation providing Pillow.
"""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
IMAGES = ROOT / "images"
CODE = IMAGES / "code"
PREPARED = IMAGES / "module-design"
PREPARED.mkdir(exist_ok=True)


def crop(source, name, box):
    Image.open(source).crop(box).save(PREPARED / name)


# Split at blank lines between complete declarations / always blocks.
# Taken together, the six uart-recv crops contain every nonblank source line.
for source, name, box in [
    ("uart-recv-1", "uart-interface", (0, 0, 736, 481)),
    ("uart-recv-1", "uart-sync", (0, 508, 736, 1172)),
    ("uart-recv-2", "uart-state", (0, 0, 892, 666)),
    ("uart-recv-2", "uart-counter", (0, 694, 710, 1002)),
    ("uart-recv-3", "uart-sampling", (0, 0, 795, 454)),
    ("uart-recv-3", "uart-output", (0, 482, 900, 906)),
    ("receive-display", "receive-update", (0, 835, 682, 1176)),
    ("receive-display", "receive-decode", (0, 0, 682, 813)),
    ("segment-scan", "segment-blanking", (0, 689, 690, 1052)),
    ("segment-scan", "segment-decode", (0, 0, 690, 660)),
]:
    crop(CODE / f"{source}.png", f"{name}.png", box)

# Extract only the signal connections used in the explanation. Keep the
# original top-connections.png, including its editor diagnostics, unmodified.
source = Image.open(CODE / "top-connections.png")
parts = [source.crop((0, y0, 872, y1)) for y0, y1 in
         [(123, 184), (332, 394), (694, 814)]]
joined = Image.new("RGB", (872, sum(p.height for p in parts) + 32), "white")
y = 0
for part in parts:
    joined.paste(part, (0, y))
    y += part.height + 16
joined.save(PREPARED / "top-connections-detail.png")

crop(IMAGES / "top_rtl.png", "top-rtl-detail.png", (20, 180, 1215, 552))

font_path = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
red = "#d00000"


def annotate(source, target, boxes, width=3, font_size=20):
    im = Image.open(source).convert("RGB")
    draw = ImageDraw.Draw(im)
    font = ImageFont.truetype(font_path, font_size)
    for label, (x0, y0, x1, y1), (tx, ty) in boxes:
        draw.rectangle((x0, y0, x1, y1), outline=red, width=width)
        bounds = draw.textbbox((tx, ty), label, font=font)
        draw.rectangle((bounds[0] - 3, bounds[1] - 2,
                        bounds[2] + 3, bounds[3] + 2), fill="white")
        draw.text((tx, ty), label, font=font, fill=red)
    im.save(PREPARED / target)
    return im


annotate(IMAGES / "uart_rtl_1.png", "uart-rtl-overview.png", [
    ("A", (847, 77, 921, 129), (880, 57)),
    ("B", (575, 9, 838, 163), (578, 10)),
    ("C", (932, 37, 1280, 162), (941, 38)),
], width=2, font_size=17)

annotate(IMAGES / "uart_rtl_2.png", "uart-rtl-state.png", [
    ("A", (403, 266, 627, 408), (406, 240)),
    ("B", (147, 26, 305, 430), (150, 0)),
])

out = annotate(IMAGES / "uart_rtl_3.png", "uart-rtl-output.png", [
    ("C1", (103, 379, 587, 511), (548, 382)),
    ("C1", (729, 276, 875, 361), (836, 276)),
    ("C2", (1018, 90, 1193, 369), (1153, 68)),
])
out.crop((88, 249, 885, 525)).save(PREPARED / "uart-rtl-output-control.png")
out.crop((700, 68, 1288, 380)).save(PREPARED / "uart-rtl-output-registers.png")
