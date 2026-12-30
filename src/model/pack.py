"""Crop the raw renders, save them as small WebP files and record where each one goes."""
import json
import os
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
from PIL import Image

OUT = Path(__file__).resolve().parents[2] / "render"
RAW = Path(os.environ.get("MODEL_OUT", OUT / "raw"))
PASSING = {f"nodux-{q}" for q in range(1, 5)}      # large frames that are on screen for a tenth of a second


def fade(alpha, reach=26):
    """Let the shadows die out before the edge of the crop, so no figure sits on a faint rectangle."""
    a, (h, w) = alpha.astype("float32"), alpha.shape
    x, y = np.arange(w), np.arange(h)
    edge = np.minimum(np.minimum(x, w - 1 - x)[None], np.minimum(y, h - 1 - y)[:, None]).clip(0, reach) / reach
    soft = edge * edge * (3 - 2 * edge) * ((a - 3) / 12).clip(0, 1)
    solid = ((a - 60) / 60).clip(0, 1)
    return (a * (solid + (1 - solid) * soft)).round().astype("uint8")


def pack(f):
    im = Image.open(f)
    box, k = im.getchannel("A").point(lambda a: 0 if a < 5 else a).getbbox(), 840 / im.width
    im = im.crop(box)
    im.putalpha(Image.fromarray(fade(np.asarray(im.getchannel("A")))))
    if f.stem in PASSING:
        im = im.resize((round(im.width * .6), round(im.height * .6)), Image.LANCZOS)
    im.save(OUT / f"{f.stem}.webp", quality=86, alpha_quality=100, method=5)
    return f.stem, [round(v * k, 2) for v in (box[0], box[1], box[2] - box[0], box[3] - box[1])]


for old in OUT.glob("*.*"):
    old.unlink()
with ThreadPoolExecutor(6) as pool:
    places = dict(pool.map(pack, sorted(RAW.glob("*.png"))))
for f in RAW.glob("*.json"):
    own = {k: v for k, v in places.items() if k.split("-")[0] == f.stem}
    (OUT / f.name).write_text(json.dumps(json.loads(f.read_text()) | {"images": own}))
