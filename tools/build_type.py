# SPDX-License-Identifier: MIT
"""Optional development utility. Pillow is NOT used by the entry runtime.
Rasterize the locally installed DejaVu fonts into a compact, portable glyph atlas.
"""
import json
from pathlib import Path
import zlib
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
FONT_DIR = Path('/usr/share/fonts/truetype/dejavu')
STYLES = {
    'mast': ('DejaVuSerif-Bold.ttf', 59),
    'lead': ('DejaVuSerif-Bold.ttf', 44),
    'head': ('DejaVuSans-Bold.ttf', 31),
    'date': ('DejaVuSans-Bold.ttf', 30),
    'body': ('DejaVuSans.ttf', 18),
    'deck': ('DejaVuSans.ttf', 19),
    'label': ('DejaVuSans-Bold.ttf', 12),
    'source': ('DejaVuSans.ttf', 12),
    'map': ('DejaVuSans-Bold.ttf', 13),
    'number': ('DejaVuSans-Bold.ttf', 32),
}


def main():
    data = bytearray()
    result = {}
    for style, (filename, size) in STYLES.items():
        font = ImageFont.truetype(str(FONT_DIR / filename), size*2)
        glyphs = {}
        for code in range(32, 127):
            char = chr(code)
            left, top, right, bottom = font.getbbox(char, anchor='lt')
            advance = round(font.getlength(char))
            image = Image.new('L', (max(1,int(right-left)),max(1,int(bottom-top))), 0)
            ImageDraw.Draw(image).text((-left,-top),char,font=font,fill=255,anchor='lt')
            # anchor='lt' makes every glyph's visible top zero; restore the
            # baseline-relative offset to keep capitals and descenders aligned.
            _, natural_top, _, _ = font.getbbox(char)
            glyphs[char] = [len(data),image.width,image.height,left,natural_top,advance]
            data.extend(image.tobytes())
        result[style] = {'height':size*2, 'glyphs':glyphs}
    target = ROOT / 'assets'
    target.mkdir(exist_ok=True)
    (target/'type.json').write_text(json.dumps(result,separators=(',',':'))+'\n')
    (target/'type.bin').write_bytes(zlib.compress(data,9))
    print(f'Font atlas: {len(data)} mask bytes -> {(target/"type.bin").stat().st_size} compressed bytes')


if __name__ == '__main__':
    main()
