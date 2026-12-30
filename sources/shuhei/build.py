"""Rebuild both Weiyang Shuhei families from editable TTX and stroke sources."""
import gzip
import json
import hashlib
from io import BytesIO
from pathlib import Path

import pathops
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.svgLib.path import parse_path
from fontTools.ttLib import TTFont

import position
import batch3
import batch4

SOURCE = Path(__file__).resolve().parent
OUTPUT = SOURCE.parents[1] / "fonts"
VERSION = "1.042"


def outline(strokes, *, extension=False):
    combined = pathops.Path()
    for _, commands in strokes:
        stroke = pathops.Path()
        parse_path(commands, stroke.getPen())
        stroke.simplify(clockwise=True)
        combined.addPath(stroke)
    combined.simplify(clockwise=True)
    pen = TTGlyphPen(None)
    combined.draw(TransformPen(Cu2QuPen(pen, 0.45), (1, 0, 0, -1, 0, 870)))
    if extension:
        # Preserve the explicit quadratic points used by the extension masters.
        svg = SVGPathPen(None)
        pen.glyph().draw(svg, None)
        pen = TTGlyphPen(None)
        parse_path(svg.getCommands(), pen)
    g = pen.glyph(dropImpliedOnCurves=not extension)
    g.recalcBounds(None)
    return g


def apply_family(f, reading):
    suffix = "Reading" if reading else ""
    stem = "WeiyangShuhei" + suffix + "-Heng"
    family = "Weiyang Shuhei" + (" Reading" if reading else "")
    local = "未央书黑" + (" 阅读" if reading else "")
    names = {1: family, 3: stem + " " + VERSION, 4: family + " Regular",
             5: "Version " + VERSION, 6: stem, 16: family}
    for n in f["name"].names:
        if n.nameID in names:
            text = local if n.langID == 2052 and n.nameID in (1, 16) else names[n.nameID]
            n.string = text.encode(n.getEncoding())
    f["head"].fontRevision = float(VERSION)
    return stem


def verify(f, path):
    with TTFont(path, checkChecksums=2) as result:
        assert f.getBestCmap() == result.getBestCmap()
        assert f.getGlyphOrder() == result.getGlyphOrder()
        assert f["hmtx"].metrics == result["hmtx"].metrics
        assert result["name"].getDebugName(6) == path.stem
        for table in ("GSUB", "GPOS", "OS/2"):
            assert result.getTableData(table) == f.getTableData(table)
        for name in f.getGlyphOrder():
            a, b = f["glyf"], result["glyf"]
            assert a[name].getCoordinates(a) == b[name].getCoordinates(b), name
        print(path.name, len(result.getBestCmap()), hashlib.sha256(path.read_bytes()).hexdigest(), flush=True)


def main():
    if not __debug__:
        raise RuntimeError("Enable Python assertions to run font validation")
    OUTPUT.mkdir(exist_ok=True)
    f = TTFont(recalcTimestamp=False)
    with gzip.open(SOURCE / "base.ttx.gz", "rb") as base:
        f.importXML(BytesIO(base.read()))
    groups = (SOURCE / "selection.txt").read_text("utf8").splitlines()
    assert list(map(len, groups)) == [16, 16, 21, 19]
    assert len(set("".join(groups))) == 72
    cmap = f.getBestCmap()
    assert len(cmap) == 7083 and len(f.getGlyphOrder()) == 7089
    for chars, master in zip(groups, (position, position, batch3, batch4)):
        for c in chars:
            n = cmap[ord(c)]
            assert f["glyf"][n].numberOfContours == 0
            g = outline(master.fit(c))
            assert 0 <= g.xMin < g.xMax <= 1000 and g.numberOfContours > 0
            f["glyf"][n] = g
            f["hmtx"][n] = (1000, g.xMin)
    additions = json.loads((SOURCE / "additions.json").read_text("utf8"))
    assert len(additions) == 1277 and not set(map(ord, additions)).intersection(cmap)
    order = f.getGlyphOrder()[:]
    for c, strokes in additions.items():
        cp = ord(c)
        name = f"uni{cp:04X}" if cp <= 0xFFFF else f"u{cp:05X}"
        assert name not in order
        g = outline(strokes, extension=True)
        assert 0 <= g.xMin < g.xMax <= 1000 and g.numberOfContours > 0, c
        f["glyf"][name] = g
        f["hmtx"][name] = (1000, g.xMin)
        order.append(name)
        for table in f["cmap"].tables:
            if table.isUnicode() and (cp <= 0xFFFF or table.format == 12):
                table.cmap[cp] = name
    f.setGlyphOrder(order)
    assert len(order) == len(set(order)) == 8366
    assert len(f.getBestCmap()) == 8360
    for reading in (False, True):
        stem = apply_family(f, reading)
        for ext in ("ttf", "woff2"):
            f.flavor = None if ext == "ttf" else ext
            path = OUTPUT / (stem + "." + ext)
            f.save(path)
            verify(f, path)


if __name__ == "__main__":
    main()
