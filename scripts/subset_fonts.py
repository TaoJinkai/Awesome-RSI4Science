#!/usr/bin/env python3
"""Subset the figure fonts into scripts/fonts/.

The figures are drawn with three SIL OFL 1.1 fonts from github.com/google/fonts:
ofl/bodonimoda (Bodoni Moda), ofl/jost (Jost) and ofl/notoserifsc (Noto Serif SC).
Download the variable .ttf files and OFL.txt files into one directory, then run

    python scripts/subset_fonts.py <that directory>

Latin fonts keep printable ASCII plus a few typographic marks. The Chinese font
keeps only the CJK characters that occur in scripts/build.py, so rerun this
script after adding Chinese text to a figure.
"""

import pathlib
import shutil
import sys

from fontTools import subset
from fontTools.ttLib import TTFont

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "scripts" / "fonts"
LATIN = set(range(0x20, 0x7F)) | {0xA0, 0xB7, 0xD7, 0xE9, 0x2013, 0x2014, 0x2018, 0x2019, 0x201C, 0x201D, 0x2026}
FONTS = [  # source file, output file, licence file
    ("BodoniModa[opsz,wght].ttf", "BodoniModa.ttf", "OFL-BodoniModa.txt", "BodoniModa-OFL.txt"),
    ("BodoniModa-Italic[opsz,wght].ttf", "BodoniModa-Italic.ttf", None, None),
    ("Jost[wght].ttf", "Jost.ttf", "OFL-Jost.txt", "Jost-OFL.txt"),
    ("NotoSerifSC[wght].ttf", "NotoSerifSC.ttf", "OFL-NotoSerifSC.txt", "NotoSerifSC-OFL.txt"),
]
ALIASES = {"BodoniModa[opsz,wght].ttf": "BodoniModa.ttf", "BodoniModa-Italic[opsz,wght].ttf": "BodoniModa-Italic.ttf",
           "Jost[wght].ttf": "Jost.ttf", "NotoSerifSC[wght].ttf": "NotoSerifSC.ttf"}


def find(src, name):
    for cand in (name, ALIASES.get(name, name)):
        if (src / cand).exists():
            return src / cand
    sys.exit("missing %s in %s" % (name, src))


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    src = pathlib.Path(sys.argv[1])
    cjk = {ord(c) for c in (ROOT / "scripts" / "build.py").read_text(encoding="utf-8") if ord(c) >= 0x2E80}
    OUT.mkdir(parents=True, exist_ok=True)
    for name, out, lic_out, lic_src in FONTS:
        opts = subset.Options()
        opts.layout_features = ["kern", "liga", "lnum", "pnum", "tnum", "case", "ccmp", "calt", "mark", "mkmk"]
        opts.name_IDs = ["*"]
        opts.notdef_outline = True
        opts.hinting = False
        font = TTFont(find(src, name))
        sub = subset.Subsetter(opts)
        sub.populate(unicodes=sorted(LATIN | (cjk if "Noto" in name else set())))
        sub.subset(font)
        font.save(OUT / out)
        if lic_out:
            lic = src / lic_src if (src / lic_src).exists() else src / "OFL.txt"
            shutil.copyfile(lic, OUT / lic_out)
        print("%-24s %7d bytes" % (out, (OUT / out).stat().st_size))


if __name__ == "__main__":
    main()
