"""Build the client marks for the homepage logo row.

Every mark ends up as a single-colour shape the page paints with currentColor,
so the row reads as one set instead of four pasted screenshots. Two routes get
there, because the source material is not the same shape:

  SVG    Three of the four have no logo file carrying their name. Their name
         is TEXT, set on their own site in a named face at a named weight and
         a named tracking, so we outline the real letterforms at exactly those
         settings. Reproduction, not invention: each one cites the file and
         line it came from, and if you cannot cite it, do not ship it.

  PNG    Iglisi Watch and ProAffy have real artwork. Iglisi's wordmark is
         white on transparent, so its alpha is already the shape we want.
         ProAffy's symbol sits on a flat near-white ground that has to be
         knocked out first, which also opens the white gaps between the
         blobs. That is correct: the gaps should read as paper.

ProAffy is the only mark in 2 parts, and that is the fix for a real bug. Their
symbol carries no text at all, so when the row wrapped it sat a word-space from
the IntimoBruna wordmark and read as a glyph belonging to it. A symbol with its
own name beside it cannot borrow anybody else's.

Every part is consumed the same way, as a CSS mask painted with currentColor,
so the row inherits one ink colour and one hover colour. They stay separate
files rather than inline SVG because the outlines are KBs of path data that do
not belong in every byte of the homepage.

Run from the project root:  python assets/logo/build_client_marks.py

Deliberately NOT part of build.ps1. Marks change when a client changes, which
is roughly never, and the outputs are committed.
"""
import io
import os
import re

from PIL import Image
from fontTools.misc.transform import Transform
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

NL = chr(10)
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "clients")
SRC = os.path.join(OUT, "source")
WORKSPACE = os.path.abspath(os.path.join(HERE, "..", "..", ".."))


def rel(*parts):
    """A path inside a sibling project; its folder is matched whatever number the workspace puts before it."""
    top = next((d for d in sorted(os.listdir(WORKSPACE)) if re.sub(r"^\d+ ", "", d) == parts[0]), parts[0])
    return os.path.join(WORKSPACE, top, *parts[1:])


# ---------------------------------------------------------------- outlines --

def load(path, wght):
    f = TTFont(path)
    if "fvar" in f:
        instantiateVariableFont(f, {"wght": wght}, inplace=True)
    else:
        # a static face already IS the weight; refuse a silent mismatch
        got = f["OS/2"].usWeightClass
        assert got == wght, f"{path}: static weight {got}, wanted {wght}"
    return f


def rnd(d, p=1):
    """SVGPathPen emits long floats. One decimal is well under a pixel here."""
    return re.sub(r"-?\d+\.\d+",
                  lambda m: f"{float(m.group()):.{p}f}".rstrip("0").rstrip("."), d)


def wordmark(font_path, wght, text, tracking_em, size=100):
    """Set text on the baseline and return (path_data, viewBox) cropped to ink.

    tracking_em is CSS letter-spacing. CSS adds it after every character
    including the last; a wordmark should not carry that trailing gap, so the
    advance after the final glyph is dropped.
    """
    font = load(font_path, wght)
    upem = font["head"].unitsPerEm
    scale = size / upem
    cmap = font.getBestCmap()
    glyphs = font.getGlyphSet()
    hmtx = font["hmtx"]
    track = tracking_em * size

    paths, x = [], 0.0
    left = top = 1e9
    right = bottom = -1e9
    for ch in text:
        gname = cmap[ord(ch)]
        pen = SVGPathPen(glyphs)
        # y flips: font space is up-positive, SVG is down-positive.
        glyphs[gname].draw(TransformPen(pen, Transform().translate(x, 0).scale(scale, -scale)))
        d = pen.getCommands()
        if d:
            paths.append(rnd(d))
        bp = BoundsPen(glyphs)
        glyphs[gname].draw(bp)
        if bp.bounds:
            x0, y0, x1, y1 = bp.bounds
            left = min(left, x + x0 * scale)
            right = max(right, x + x1 * scale)
            top = min(top, -y1 * scale)
            bottom = max(bottom, -y0 * scale)
        x += hmtx[gname][0] * scale + track

    w, h = right - left, bottom - top
    body = NL.join(f'  <path d="{d}"/>' for d in paths)
    # Consumed as a CSS mask, so only the alpha matters and the fill is thrown
    # away. width/height give it an intrinsic size, without which mask-size
    # contain has nothing to scale against.
    return (f'<svg xmlns="http://www.w3.org/2000/svg" '
            f'width="{w:.1f}" height="{h:.1f}" '
            f'viewBox="{left:.1f} {top:.1f} {w:.1f} {h:.1f}" fill="#000">' + NL +
            body + NL + '</svg>' + NL), (w, h)


# ------------------------------------------------------------------ alphas --

def save_mask(img, name, max_w):
    """Crop to the ink, cap the width, and keep only the alpha channel.

    The result is painted by CSS, so its colour is thrown away. Storing black
    under the alpha compresses to almost nothing.
    """
    box = img.getchannel("A").getbbox()
    assert box, name + ": image is fully transparent"
    img = img.crop(box)
    if img.width > max_w:
        h = round(img.height * max_w / img.width)
        img = img.resize((max_w, h), Image.LANCZOS)
    alpha = img.getchannel("A")
    out = Image.merge("RGBA", (Image.new("L", img.size, 0),) * 3 + (alpha,))
    path = os.path.join(OUT, name)
    out.save(path, "PNG", optimize=True)
    return img.size, os.path.getsize(path)


def knockout(img, lo=225, hi=245):
    """Turn a flat light ground into transparency, keeping antialiased edges.

    Luma at or above hi is fully out, at or below lo fully in, linear between,
    so the curve edges do not go to staircase.
    """
    img = img.convert("RGB")
    luma = img.convert("L")
    lut = [0 if v >= hi else 255 if v <= lo else round(255 * (hi - v) / (hi - lo))
           for v in range(256)]
    return Image.merge("RGBA", img.split() + (luma.point(lut),))


# -------------------------------------------------------------------- main --

def main():
    os.makedirs(OUT, exist_ok=True)
    os.makedirs(SRC, exist_ok=True)
    report = []

    # Victoria Boutique. Her nav mark, on all 12 pages of her site and not
    # restyled at any breakpoint: the single word VICTORIA, Cormorant Garamond
    # 500, 0.2em. butik Viktoria/styles.css:171.
    #
    # We shipped "VICTORIA BOUTIQUE" at these settings once. That took the text
    # from her footer (.footer-logo, styles.css:913, weight 300 at 0.22em, gold)
    # and set it at the nav's weight and tracking. The combination is on no page
    # she owns, which makes it an invention. Rule 38.
    svg, size = wordmark(
        rel("butik Viktoria", "assets", "fonts",
            "CormorantGaramond-500-normal-latin.woff2"),
        500, "VICTORIA", 0.20)
    io.open(os.path.join(OUT, "victoria-boutique.svg"), "w",
            encoding="utf-8", newline=NL).write(svg)
    report.append(("victoria-boutique.svg", f"{size[0]:.0f}x{size[1]:.0f}", len(svg)))

    # Intimo Bruna. Her own header wordmark: Playfair Display 700 at 0.01em.
    # Intimo Bruna/styles.css line 193. One word, as she writes it everywhere.
    svg, size = wordmark(
        rel("Intimo Bruna", "assets", "fonts", "playfair-display-latin.woff2"),
        700, "IntimoBruna", 0.01)
    io.open(os.path.join(OUT, "intimo-bruna.svg"), "w",
            encoding="utf-8", newline=NL).write(svg)
    report.append(("intimo-bruna.svg", f"{size[0]:.0f}x{size[1]:.0f}", len(svg)))

    # Iglisi Watch. The wordmark the shop actually uses in its own header,
    # white on transparent, so the alpha channel is already the mark.
    iglisi = Image.open(rel("watch-repair-shop", "mina.github.io",
                            "logo.png")).convert("RGBA")
    size, nbytes = save_mask(iglisi, "iglisi-watch.png", 440)
    report.append(("iglisi-watch.png", f"{size[0]}x{size[1]}", nbytes))

    # ProAffy. Their homepage h1 IS the brand name, set in Space Grotesk 700
    # at -0.02em (proaffy.com assets/css/styles.css:353-359, --font-accent
    # defined line 33). Same class of evidence as the other two: a named face,
    # a named weight, a named tracking, on the brand name at display size.
    #
    # Space Grotesk is SIL OFL and is NOT in their repo, which we do not hold,
    # so the face itself is committed under clients/source/ rather than read
    # out of a client checkout like the other two.
    svg, size = wordmark(
        os.path.join(SRC, "SpaceGrotesk-700.ttf"), 700, "ProAffy", -0.02)
    io.open(os.path.join(OUT, "pro-affy-word.svg"), "w",
            encoding="utf-8", newline=NL).write(svg)
    report.append(("pro-affy-word.svg", f"{size[0]:.0f}x{size[1]:.0f}", len(svg)))

    # The symbol. Flat #F7F7F7 ground, knocked out to alpha.
    affy_src = os.path.join(HERE, "..", "..", "proaffy logo.jpeg")
    if os.path.exists(affy_src):
        kept = os.path.join(SRC, "proaffy-logo.jpeg")
        if not os.path.exists(kept):
            io.open(kept, "wb").write(io.open(affy_src, "rb").read())
    affy = Image.open(os.path.join(SRC, "proaffy-logo.jpeg"))
    size, nbytes = save_mask(knockout(affy), "pro-affy.png", 180)
    report.append(("pro-affy.png", f"{size[0]}x{size[1]}", nbytes))

    # Census Properties. Their brand specification is published with the site,
    # at censusproperties.com/assets/brand/spec.json: fonts.CENSUS is Spectral
    # 500, and proportions_in_F.census_tracking is 0.20. The large line of the
    # lockup is the word CENSUS on its own, so that is the mark. The
    # PROPERTIES and DURRES label beneath it measures 0.247 of a cap height in
    # the same file, which is about 4px at the size this row renders, and a
    # label nobody can read is worse than no label. Victoria is the same call:
    # one word, the one her own nav shows.
    #
    # Both faces below are OFL and are subset to the letters their wordmark
    # uses, 8 and 10 KB instead of 267 and 441. Committed here with their
    # licences, like Space Grotesk above, rather than read out of a client
    # checkout, so this script runs for anyone holding only this repo.
    svg, size = wordmark(
        os.path.join(SRC, "Spectral-Medium-500-subset.ttf"), 500, "CENSUS", 0.20)
    io.open(os.path.join(OUT, "census-properties.svg"), "w",
            encoding="utf-8", newline=NL).write(svg)
    report.append(("census-properties.svg", f"{size[0]:.0f}x{size[1]:.0f}", len(svg)))

    # Vila Flamuri. The wordmark in their own header, at
    # vilaflamuri.com/assets/css/styles.css, rule .brand__name: the display
    # face at weight 600, letter-spacing 0.08em, uppercased by text-transform.
    # The display face is Newsreader, named two rules above it. Newsreader is
    # variable, so it is instanced at 600 rather than approximated by the
    # nearest static cut.
    svg, size = wordmark(
        os.path.join(SRC, "Newsreader-VF-subset.ttf"), 600, "VILA FLAMURI", 0.08)
    io.open(os.path.join(OUT, "vila-flamuri.svg"), "w",
            encoding="utf-8", newline=NL).write(svg)
    report.append(("vila-flamuri.svg", f"{size[0]:.0f}x{size[1]:.0f}", len(svg)))

    # Toni Konstruksion. The wordmark in their own header, at
    # tonikonstruksion.al/assets/css/styles.css, rule .brand__name: Barlow
    # Condensed 800, letter-spacing 0.01em. OFL, subset to its letters.
    svg, size = wordmark(
        os.path.join(SRC, "BarlowCondensed-ExtraBold-800-subset.ttf"), 800, "Toni Konstruksion", 0.01)
    io.open(os.path.join(OUT, "toni-konstruksion.svg"), "w",
            encoding="utf-8", newline=NL).write(svg)
    report.append(("toni-konstruksion.svg", f"{size[0]:.0f}x{size[1]:.0f}", len(svg)))

    for name, dims, n in report:
        print(f"  {name:28s} {dims:>12s}  {n:>6,} bytes")


if __name__ == "__main__":
    main()
