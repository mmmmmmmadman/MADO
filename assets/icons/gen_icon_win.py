"""MADO Windows icon (mado.ico), styled like V2A 空島: only the central circle.

- Source: icon_1024.png (made by gen_icon.py; the macOS squircle version stays as is)
- Everything outside the ring is transparent; the white disc, ring and 「窓」 inside are kept
- Ring outer radius is already 431.5 @1024 (same as 空島), so no rescale
- 4x supersampled mask, LANCZOS downscale; ICO entries all PNG
"""
from pathlib import Path
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
SRC = HERE / "icon_1024.png"

SIZE = 1024
OUTER_R = 432.0   # ring outer edge 431.5 + 0.5 px to keep its antialiased edge
SS = 4


def make_master():
    src = Image.open(SRC).convert("RGBA")
    s = SIZE * SS
    mask = Image.new("L", (s, s), 0)
    c = s / 2
    r = OUTER_R * SS
    ImageDraw.Draw(mask).ellipse([c - r, c - r, c + r, c + r], fill=255)
    mask = mask.resize((SIZE, SIZE), Image.LANCZOS)
    alpha = Image.composite(src.getchannel("A"), Image.new("L", (SIZE, SIZE), 0), mask)
    src.putalpha(alpha)
    return src


def make_ico(master, dst):
    sizes = [256, 128, 64, 48, 32, 24, 16]
    images = [master.resize((sz, sz), Image.LANCZOS) for sz in sizes]
    images[0].save(dst, format="ICO",
                   sizes=[(sz, sz) for sz in sizes],
                   append_images=images[1:])


def main():
    master = make_master()
    master.resize((256, 256), Image.LANCZOS).save(HERE / "mado_win_256.png")
    make_ico(master, HERE / "mado.ico")
    print("wrote mado.ico, mado_win_256.png")


if __name__ == "__main__":
    main()
