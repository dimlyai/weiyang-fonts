"""Rebuild, validate, and package the Weiyang fonts."""
import argparse
import base64
import hashlib
import html
import json
import os
import string
import unicodedata
import subprocess
import sys
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from fontTools.ttLib import TTFont
from fontTools.pens.areaPen import AreaPen

from font_io import LICENSE, LICENSE_URL, ROOT, out

FACES = {
    'Title': 'WeiyangLiProof04-Title',
    'Text': 'WeiyangLiProof04-Text',
    'Heng': 'WeiyangShuhei-Heng',
    'Reading': 'WeiyangShuheiReading-Heng',
}
SOURCES = ROOT / 'sources'


def is_han(c):
    return unicodedata.name(c, "").startswith("CJK UNIFIED IDEOGRAPH-")


def verify(face, name):
    """Compare the two binary formats after decoding WOFF2."""
    with TTFont(out / (name + '.ttf'), checkChecksums=2) as ttf, \
            TTFont(out / (name + '.woff2'), checkChecksums=2) as web:
        cmap = ttf.getBestCmap()
        assert cmap == web.getBestCmap()
        assert ttf['hmtx'].metrics == web['hmtx'].metrics
        assert ttf.getGlyphOrder() == web.getGlyphOrder()
        assert set(string.ascii_letters + string.digits + ' ') <= set(map(chr, cmap))
        for font in (ttf, web):
            assert font['name'].getDebugName(6) == name
            assert font['name'].getDebugName(13) == LICENSE
            assert font['name'].getDebugName(14) == LICENSE_URL
            assert font['head'].unitsPerEm == 1000
            assert font['OS/2'].fsType == 0
            features = {r.FeatureTag for r in font['GPOS'].table.FeatureList.FeatureRecord}
            assert 'kern' in features
            if face in ('Heng', 'Reading'):
                assert 'palt' in features
                assert len({font['hmtx'][cmap[i]][0] for i in range(48, 58)}) == 1
        glyphs = ttf.getGlyphSet()
        for code, glyph in cmap.items():
            if chr(code).isspace():
                continue
            a, b = ttf['glyf'][glyph], web['glyf'][glyph]
            assert a.getCoordinates(ttf['glyf']) == b.getCoordinates(web['glyf']), glyph
            pen = AreaPen(glyphs)
            glyphs[glyph].draw(pen)
            assert abs(pen.value) > 700, glyph
            if is_han(chr(code)):
                assert 0 <= a.xMin < a.xMax <= ttf['hmtx'][glyph][0] == 1000, glyph
        chars = ''.join(map(chr, sorted(cmap)))
        han = ''.join(c for c in chars if is_han(c))
        if face in ('Heng', 'Reading'):
            assert len(han) == 8235 and len(chars) == 8360
        print(f'{name} · {len(han)} Han · {len(chars)} code points')
        return chars


def proof(sets):
    """Embed released WOFF2 files and their real character maps for offline use."""
    page = (SOURCES / 'specimen.html').read_text(encoding='utf-8')
    for face, stem in FACES.items():
        data = base64.b64encode((out / (stem + '.woff2')).read_bytes()).decode('ascii')
        page = page.replace('@@' + face + '@@', 'data:font/woff2;base64,' + data)
    maps = json.dumps(sets, ensure_ascii=False).replace('<', r'\u003c')
    page = page.replace('@@CHARSETS@@', maps).replace('@@OFL@@', html.escape(LICENSE))
    assert '@@' not in page and page.count('data:font/woff2;base64,') == len(FACES)
    (ROOT / 'index.html').write_text(page, encoding='utf-8', newline='\n')


def archive():
    """Include only the public specimens, license, fonts, and sources."""
    paths = ['LICENSE', 'README.md', 'index.html', 'requirements.txt', 'docs/specimen.png']
    paths += ['sources/' + f for f in ('li.py', 'font_io.py', 'specimen.html', 'build.py')]
    paths += ['fonts/' + f + ext for f in FACES.values() for ext in ('.ttf', '.woff2')]
    paths += ['fonts/li-charset.txt', 'fonts/charset.txt', 'fonts/weiyang.css']
    paths += ['sources/shuhei/' + f for f in (
        'base.ttx.gz', 'batch1.py', 'batch2.py', 'batch3.py', 'batch4.py',
        'pen.py', 'position.py', 'build.py', 'selection.txt', '设计说明.csv', 'additions.json'
    )]
    dest = ROOT / 'dist'
    dest.mkdir(exist_ok=True)
    filename = dest / 'Weiyang-Fonts.zip'
    with ZipFile(filename, 'w') as archive:
        for path in sorted(paths):
            info = ZipInfo('Weiyang-Fonts/' + path)
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            archive.writestr(info, (ROOT / path).read_bytes(), compress_type=ZIP_DEFLATED)
    with ZipFile(filename) as archive:
        assert archive.testzip() is None and len(archive.namelist()) == len(paths)
    print(filename.name, hashlib.sha256(filename.read_bytes()).hexdigest())


def main():
    if not __debug__:
        raise SystemExit('Run without -O so that font checks are enabled.')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--zip', action='store_true', help='write dist/Weiyang-Fonts.zip')
    args = parser.parse_args()
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1', PYTHONUTF8='1', SOURCE_DATE_EPOCH='1798243200')
    for script in ('li.py', 'shuhei/build.py'):
        subprocess.run([sys.executable, str(SOURCES / script)], cwd=ROOT, env=env, check=True)
    sets = {face: verify(face, stem) for face, stem in FACES.items()}
    assert sets['Title'] == sets['Text'] and sets['Heng'] == sets['Reading']
    for face, filename in [('Title', 'li-charset.txt'), ('Heng', 'charset.txt')]:
        (out / filename).write_text(sets[face] + '\n', encoding='utf-8', newline='\n')
    proof(sets)
    if args.zip:
        archive()


if __name__ == '__main__':
    main()
