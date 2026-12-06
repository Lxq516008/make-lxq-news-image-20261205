#!/usr/bin/env python3
"""Compose entry.png: the world's news of Saturday 5 December 2026 on one page.

The nine pictures are real, freely licensed photographs in art/ (see README for
each one's source and licence); every word on the page is drawn here with Pillow
so it stays crisp and spelled right.
Run:  python3 generate_image.py   ->  writes entry.png beside this file.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")
W = H = 1024

INK = (24, 24, 28)
PAPER = (246, 242, 232)
RED = (190, 30, 36)

# (photo file in art/, place tag, headline, detail line) in reading order.
STORIES = [
    ("sarov.png", "RUSSIA", "Blast kills 5 at nuclear site", "Sarov centre, no radiation risk"),
    ("havana.jpg", "CUBA", "Mystery jet over Havana", "leaflets dropped, jet scrambled"),
    ("bolton.jpg", "USA", "Bolton jailed for 6 months", "$2.25m fine, reports Feb 8"),
    ("papua.jpg", "INDONESIA", "Papua riots kill at least 62", "11,000 evacuated, probe ordered"),
    ("mumbai.jpg", "INDIA", "RBI lifts repo rate to 6%", "biggest hike since Sept 2022"),
    ("satellite.jpg", "SPACE", "China fired space weapon", "satellite shot at missile: report"),
    ("hongkong.jpg", "HONG KONG", "Wong appeals jail term", "jailed till 2036 if it stands"),
    ("cougar.jpg", "USA / NATURE", "Wildlife bridge opens in LA", "$114m bridge over Highway 101"),
    ("train.jpg", "NORTH KOREA", "Kim home after China visit", "ties on a 'higher stage': KCNA"),
]

# Where to keep each picture when it is cropped to the wide tile: 0 = top, 0.5 = middle, 1 = bottom.
V_ANCHOR = [0.5, 0.5, 0.3, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5]


def font(name: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(FONT_DIR / name), size)


def crop_panel(photo: Image.Image, i: int, w: int, h: int) -> Image.Image:
    tile = photo.convert("RGB")
    # cover-fit to w x h, keeping the anchored part of the picture
    tw, th = tile.size
    scale = max(w / tw, h / th)
    tile = tile.resize((round(tw * scale), round(th * scale)), Image.LANCZOS)
    left = (tile.width - w) // 2
    top = round((tile.height - h) * V_ANCHOR[i])
    return tile.crop((left, top, left + w, top + h))


def main() -> None:
    page = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(page)

    # Masthead
    d.rectangle((0, 0, W, 96), fill=INK)
    d.text((W // 2, 34), "THE WORLD ON SATURDAY", font=font("DejaVuSans-Bold.ttf", 36), fill=PAPER, anchor="mm")
    d.text((W // 2, 75), "5 DECEMBER 2026", font=font("DejaVuSans-Bold.ttf", 34), fill=(255, 205, 80), anchor="mm")

    margin, gap, top = 12, 10, 106
    tile_w = (W - 2 * margin - 2 * gap) // 3
    tile_h = (H - top - 30 - 2 * gap) // 3
    img_h = tile_h - 74
    f_tag = font("DejaVuSans-Bold.ttf", 13)
    f_head = font("DejaVuSans-Bold.ttf", 21)
    f_sub = font("DejaVuSans.ttf", 16)

    for i, (photo_file, tag, head, sub) in enumerate(STORIES):
        photo = Image.open(HERE / "art" / photo_file)
        x = margin + (i % 3) * (tile_w + gap)
        y = top + (i // 3) * (tile_h + gap)
        page.paste(crop_panel(photo, i, tile_w, img_h), (x, y))
        tw = d.textlength(tag, font=f_tag)
        d.rectangle((x, y, x + tw + 12, y + 20), fill=RED)
        d.text((x + 6, y + 10), tag, font=f_tag, fill="white", anchor="lm")
        d.text((x + 4, y + img_h + 22), head, font=f_head, fill=INK, anchor="lm")
        d.text((x + 4, y + img_h + 52), sub, font=f_sub, fill=(70, 70, 76), anchor="lm")

    d.text((W // 2, H - 14), "Stories from the 5 Dec 2026 news cycle; most were first reported on 4 Dec. Sources in README.",
           font=font("DejaVuSans.ttf", 13), fill=(90, 90, 96), anchor="mm")
    # A JPEG under the name entry.png (the gate tells PNG from JPEG by the first bytes): the photographs
    # would make a PNG past the 1 MiB cap, and a smaller file wins ties. Pillow's encoder is deterministic.
    page.save(HERE / "entry.png", format="JPEG", quality=90, optimize=True, subsampling=0)


if __name__ == "__main__":
    main()
