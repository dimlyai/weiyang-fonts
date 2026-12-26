"""Output shared by both families. The Open Font License is included in every font."""
from pathlib import Path

from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parents[1]
out = ROOT / 'fonts'
LICENSE = (ROOT / 'LICENSE').read_text(encoding='utf-8').strip()
PROJECT = 'https://github.com/dimlyai/weiyang-fonts'
LICENSE_URL = 'https://openfontlicense.org/'


def save_font(font, stem):
    out.mkdir(exist_ok=True)
    font['OS/2'].fsType = 0
    names = font['name']
    for index, text in {
        0: LICENSE.splitlines()[0],
        8: 'The Weiyang Fonts Project Authors',
        11: PROJECT,
        13: LICENSE,
        14: LICENSE_URL,
    }.items():
        names.setName(text, index, 3, 1, 0x409)
    dest = out / (stem + '.ttf')
    font.recalcTimestamp = False
    font.save(dest)
    with TTFont(dest, recalcTimestamp=False) as web:
        web.flavor = 'woff2'
        web.save(dest.with_suffix('.woff2'))
