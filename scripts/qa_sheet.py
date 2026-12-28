"""
Build a labeled thumbnail contact sheet from a directory of QA screenshots so we
can visually inspect 12+ GSP constructions in a single image check.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path
from PIL import Image, ImageDraw


def make_contact_sheet(images: list[Path], out_path: Path, cols: int = 4, thumb_w: int = 480, thumb_h: int = 360) -> Path:
    images = [p for p in images if p.exists()]
    if not images:
        raise ValueError("No images provided")
    rows = math.ceil(len(images) / cols)
    pad = 12
    label_h = 28
    sheet_w = cols * (thumb_w + pad) + pad
    sheet_h = rows * (thumb_h + label_h + pad) + pad
    sheet = Image.new("RGB", (sheet_w, sheet_h), (240, 242, 245))
    draw = ImageDraw.Draw(sheet)

    for idx, p in enumerate(images):
        r, c = divmod(idx, cols)
        x = pad + c * (thumb_w + pad)
        y = pad + r * (thumb_h + label_h + pad)
        im = Image.open(p).convert("RGB").resize((thumb_w, thumb_h), Image.Resampling.LANCZOS)
        sheet.paste(im, (x, y + label_h))
        draw.rectangle([x, y, x + thumb_w, y + label_h], fill=(30, 35, 45))
        draw.text((x + 8, y + 7), p.stem, fill=(255, 255, 255))

    out_path.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out_path)
    return out_path


if __name__ == "__main__":
    out = Path(sys.argv[1])
    imgs = sorted(Path(p) for p in sys.argv[2:])
    make_contact_sheet(imgs, out)
    print("Contact sheet saved:", out)
