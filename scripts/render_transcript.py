#!/usr/bin/env python3
"""Render een terminal-transcript als PNG die op een screenshot lijkt.

Gebruik:
    python3 render_transcript.py transcript.txt uit.png
    python3 render_transcript.py transcript.txt uit.png --seed 7
    python3 render_transcript.py transcript.txt uit.png --no-prompt

Het transcript is de letterlijke stdout en stderr van commando's die je echt
hebt gedraaid, inclusief de promptregels. Dit script voegt geen inhoud toe.
"""

from __future__ import annotations

import argparse
import random
import sys
from pathlib import Path

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:  # pragma: no cover
    sys.exit("Pillow ontbreekt: python3 -m pip install pillow")

BG = (34, 38, 50)        # #222632
FG = (231, 231, 231)     # #e7e7e7
CURSOR = (200, 205, 215)

FONT_KANDIDATEN = [
    "/System/Library/Fonts/Menlo.ttc",
    "/System/Library/Fonts/SFNSMono.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
    "C:/Windows/Fonts/consola.ttf",
]


def kies_font(expliciet: str | None) -> str:
    if expliciet:
        return expliciet
    for pad in FONT_KANDIDATEN:
        if Path(pad).exists():
            return pad
    sys.exit("Geen monospace font gevonden, geef er een op met --font")


def lees_regels(pad: str) -> list[str]:
    tekst = Path(pad).read_text(encoding="utf-8").rstrip("\n")
    if not tekst:
        sys.exit(f"'{pad}' is leeg")
    return tekst.split("\n")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("transcript", help="tekstbestand met de echte output")
    ap.add_argument("output", help="waar de PNG moet komen")
    ap.add_argument("--seed", type=int, default=0, help="andere margecombinatie")
    ap.add_argument("--font-size", type=int, default=19)
    ap.add_argument("--line-height", type=int, default=29)
    ap.add_argument("--font", help="pad naar een .ttf of .ttc")
    ap.add_argument("--font-index", type=int, default=0, help="index in een .ttc")
    ap.add_argument("--no-prompt", action="store_true", help="geen prompt met cursor")
    ap.add_argument("--min-width", type=int, default=700)
    args = ap.parse_args()

    regels = lees_regels(args.transcript)
    if not args.no_prompt:
        regels = regels + ["$ "]

    # Zelfde seed geeft hetzelfde resultaat, zodat een render reproduceerbaar is.
    zaad = args.seed or (hash(args.transcript) & 0xFFFF)
    rnd = random.Random(zaad)
    links = rnd.randint(12, 20)
    rechts = rnd.randint(70, 150)
    boven = rnd.randint(10, 15)
    onder = rnd.randint(28, 46)

    font = ImageFont.truetype(kies_font(args.font), args.font_size, index=args.font_index)
    regel_hoogte = args.line_height

    tekst_breedte = int(max(font.getlength(regel) for regel in regels))
    breedte = max(args.min_width, links + tekst_breedte + rechts)
    hoogte = boven + len(regels) * regel_hoogte + onder

    img = Image.new("RGB", (breedte, hoogte), BG)
    teken = ImageDraw.Draw(img)

    laatste = len(regels) - 1 if not args.no_prompt else len(regels)
    for nummer, regel in enumerate(regels[:laatste]):
        teken.text((links, boven + nummer * regel_hoogte), regel, font=font, fill=FG)

    if not args.no_prompt:
        y = boven + laatste * regel_hoogte
        teken.text((links, y), "$ ", font=font, fill=FG)
        cursor_x = links + int(font.getlength("$ ")) + 2
        teken.rectangle(
            [cursor_x, y + 3, cursor_x + 9, y + 21],
            fill=CURSOR,
        )

    img.save(args.output)
    print(f"{args.output} {breedte}x{hoogte} ({len(regels)} regels, seed {zaad})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
