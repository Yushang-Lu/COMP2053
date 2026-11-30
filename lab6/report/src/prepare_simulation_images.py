"""Extract readable waveform panels from the user's original Vivado images.

No waveform pixels or signal values are redrawn. The off-screen cursor's Value
column and unrelated tracks are omitted; retained tracks share the original
horizontal time alignment. Original screenshots remain unchanged in images/.
"""

from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
IMAGES = ROOT / "images"
OUTPUT = IMAGES / "simulation"
OUTPUT.mkdir(exist_ok=True)


def panel(source, target, time_range, rows):
    im = Image.open(IMAGES / source).convert("RGB")
    x0, x1 = time_range
    label_x0, label_x1 = 4, 177
    bands = [(94, 126)] + [(126 + 25 * n, 151 + 25 * n) for n in rows]
    canvas = Image.new("RGB", (label_x1 - label_x0 + 4 + x1 - x0,
                               sum(y1 - y0 for y0, y1 in bands)), "white")
    y = 0
    for y0, y1 in bands:
        canvas.paste(im.crop((label_x0, y0, label_x1, y1)), (0, y))
        canvas.paste(im.crop((x0, y0, x1, y1)), (label_x1 - label_x0 + 4, y))
        y += y1 - y0
    canvas.save(OUTPUT / target)


# Full received frame, split in time so signal names and bit values stay legible.
receive_rows = [0, 1, 2, 3, 4, 12, 13, 14, 15, 16, 17]
panel("wave_1.png", "receive-frame-a.png", (360, 820), receive_rows)
panel("wave_1.png", "receive-frame-b.png", (820, 1278), receive_rows)

# Keep the 10 ns pulse plus the nearby clock edges and state/count values.
panel("wave_2.png", "receive-valid-detail.png", (500, 1010),
      [0, 1, 2, 3, 4, 12, 13, 14, 15, 17])

# Keep button, serial output, decoded byte and send-control tracks in their
# original order. The second panel enlarges the two identical final bytes.
# In wave_3, send_press starts at row 21 (y = 651), and send_count at row 25.
send_rows = [2, 4, 12, 21, 22, 23, 24, 25]
panel("wave_3.png", "send-message-a.png", (360, 766), send_rows)
panel("wave_3.png", "send-message-b.png", (766, 1171), send_rows)
panel("wave_3.png", "send-tail-detail.png", (930, 1171), [4, 22, 23, 24, 25])
