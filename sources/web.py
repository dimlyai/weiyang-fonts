"""Build CSS unicode-range shards for the two matching Shuhei families."""
import hashlib
import re
import unicodedata
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED, ZipInfo

from fontTools import subset
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
FONTS = ROOT / "fonts"
WEB = ROOT / "web"
FACES = {"weiyang.css": "Weiyang Shuhei", "reading.css": "Weiyang Shuhei Reading"}
VERSION = "1.042"


def ranges(codes):
    runs = []
    for cp in sorted(codes):
        if runs and cp == runs[-1][1] + 1:
            runs[-1][1] = cp
        else:
            runs.append([cp, cp])
    return ",".join(f"U+{lo:X}" + (f"-{hi:X}" if lo != hi else "") for lo, hi in runs)


def read_ranges(css):
    result = set()
    for part in css.split(","):
        match = re.fullmatch(r"U\+([0-9A-F]+)(?:-([0-9A-F]+))?", part)
        assert match
        first, last = match.groups()
        result.update(range(int(first, 16), int(last or first, 16) + 1))
    return result


def split(cmap):
    han = {u for u in cmap if unicodedata.name(chr(u), "").startswith("CJK UNIFIED IDEOGRAPH-")}
    text = Path(__file__).with_name("web-sets.txt").read_text("utf8")
    chars = "".join(text.splitlines())
    assert set(map(ord, chars)) == han and len(chars) == len(han) == 8235
    # Keep all Latin and punctuation together for kerning, palt and contextual alternates.
    return [set(cmap) - han] + [set(map(ord, line)) for line in text.splitlines()]


def make_shard(blob, codes):
    options = subset.Options()
    options.layout_features = ["*"]
    options.name_IDs = ["*"]
    options.name_languages = ["*"]
    options.name_legacy = True
    options.notdef_outline = True
    options.recalc_timestamp = False
    options.glyph_names = True
    with TTFont(BytesIO(blob), recalcTimestamp=False) as face:
        job = subset.Subsetter(options=options)
        job.populate(unicodes=codes)
        job.subset(face)
        face.flavor = "woff2"
        buf = BytesIO()
        face.save(buf)
        return buf.getvalue()


def check_shard(data, codes, full, is_base):
    with TTFont(BytesIO(data), checkChecksums=2) as part:
        assert part.getBestCmap() == {cp: full.getBestCmap()[cp] for cp in codes}
        for key in (0, 5, 13, 14):
            assert part["name"].getDebugName(key) == full["name"].getDebugName(key)
        for table, attrs in (("head", ("unitsPerEm",)), ("hhea", ("ascent", "descent", "lineGap")),
                             ("OS/2", ("usWeightClass", "sTypoAscender", "sTypoDescender"))):
            for attr in attrs:
                assert getattr(part[table], attr) == getattr(full[table], attr)
        for name in part.getGlyphOrder():
            a, b = part["glyf"], full["glyf"]
            assert a[name].getCoordinates(a) == b[name].getCoordinates(b), name
            assert part["hmtx"][name] == full["hmtx"][name], name
        if is_base:
            for table in ("GPOS", "GSUB"):
                def features(font):
                    return {f.FeatureTag for f in font[table].table.FeatureList.FeatureRecord}
                assert features(full) == features(part)


def matched_families(main, other):
    assert main.getBestCmap() == other.getBestCmap()
    for tag in ("glyf", "loca", "hmtx", "hhea", "OS/2", "GPOS", "GSUB"):
        assert main.getTableData(tag) == other.getTableData(tag), tag
    assert all(f["name"].getDebugName(5) == "Version " + VERSION for f in (main, other))


def build():
    blob = (FONTS / "WeiyangShuhei-Heng.ttf").read_bytes()
    files = {"LICENSE": (ROOT / "LICENSE").read_bytes()}
    blocks = []
    covered = set()
    with TTFont(BytesIO(blob)) as full, TTFont(FONTS / "WeiyangShuheiReading-Heng.ttf") as other:
        matched_families(full, other)
        groups = split(full.getBestCmap())
        for i, codes in enumerate(groups):
            assert codes and not covered.intersection(codes)
            covered.update(codes)
            spec = ranges(codes)
            assert read_ranges(spec) == codes
            data = make_shard(blob, codes)
            check_shard(data, codes, full, i == 0)
            token = hashlib.sha256(data).hexdigest()[:12]
            label = "base" if i == 0 else "ui" if i == 1 else f"han-{i:02d}"
            path = f"woff2/{label}.{token}.woff2"
            files[path] = data
            print(label, len(codes), len(data), flush=True)
            blocks.append(
                '@font-face{font-family:"__FAMILY__";font-style:normal;font-weight:400;'
                f'font-display:swap;src:url("./{path}") format("woff2");unicode-range:{spec};}}'
            )
        assert covered == set(full.getBestCmap()) and len(covered) == 8360
    for name, family in FACES.items():
        css = f"/* Weiyang Shuhei {VERSION} | SIL OFL 1.1 | see LICENSE */\n"
        css += "\n".join(blocks).replace("__FAMILY__", family) + "\n"
        files[name] = css.encode("utf8")
    return files


def main():
    if not __debug__:
        raise SystemExit("Run without -O to enable all checks.")
    files = build()
    files["README.md"] = (WEB / "README.md").read_bytes()
    (WEB / "woff2").mkdir(parents=True, exist_ok=True)
    for name, data in files.items():
        if name != "README.md":
            (WEB / name).write_bytes(data)
    dist = ROOT / "dist"
    dist.mkdir(exist_ok=True)
    dest = dist / f"Weiyang-Shuhei-Web-{VERSION}.zip"
    with ZipFile(dest, "w") as archive:
        for name, data in sorted(files.items()):
            info = ZipInfo("weiyang/" + name)
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            archive.writestr(info, data, compress_type=ZIP_DEFLATED)
    with ZipFile(dest) as archive:
        assert archive.testzip() is None and len(archive.namelist()) == len(files)
    print(dest.name, hashlib.sha256(dest.read_bytes()).hexdigest())


if __name__ == "__main__":
    main()
