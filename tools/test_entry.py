# SPDX-License-Identifier: MIT
"""Standard-library checks for the actual image and deterministic renderer."""
import hashlib
import json
from pathlib import Path
import struct
import sys
import zlib

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.dont_write_bytecode = True
from layout import STORIES, render
from raster import Canvas


def inspect_png(data):
    assert data[:8] == b'\x89PNG\r\n\x1a\n'
    assert len(data) <= 1048576
    offset, names, compressed = 8, [], bytearray()
    while offset < len(data):
        length = struct.unpack('>I', data[offset:offset+4])[0]
        name = data[offset+4:offset+8]
        payload = data[offset+8:offset+8+length]
        checksum = struct.unpack('>I', data[offset+8+length:offset+12+length])[0]
        assert checksum == zlib.crc32(name+payload)&0xffffffff
        names.append(name.decode())
        if name == b'IHDR':
            assert struct.unpack('>IIBBBBB',payload) == (1024,1024,8,2,0,0,0)
        if name == b'IDAT':
            compressed.extend(payload)
        offset += 12+length
    assert offset == len(data)
    assert names == ['IHDR','IDAT','IEND']
    pixels = zlib.decompress(compressed)
    assert len(pixels) == 1024*(1+1024*3)
    assert all(pixels[y*3073] == 0 for y in range(1024))
    return {'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest(),
            'dimensions':[1024,1024],'chunks':names,'crc':'all valid'}


def main():
    c = render(Canvas('#f4f0e5'))
    assert len(STORIES) == 6  # plus the lead
    assert len(c.text_boxes) == 62
    for x,y,w,h,text in c.text_boxes:
        assert x >= 0 and y >= 0 and x+w <= 1024 and y+h <= 1024, text
    # Every headline fits before the illustration; every body fits its card.
    for _, lines, body, _, _ in STORIES:
        assert all(c.width(line,'head') <= 350 for line in lines)
        assert all(c.width(line,'body') <= 432 for line in body)
    for style, font in c.fonts.items():
        for char,(off,w,h,ox,oy,advance) in font['glyphs'].items():
            assert 0 <= off <= off+w*h <= len(c.masks), (style,char)
            assert advance >= 0
    a = c.png()
    b = render(Canvas('#f4f0e5')).png()
    assert a == b, 'Nondeterministic render'
    result = inspect_png(a)
    if len(sys.argv) > 1:
        assert Path(sys.argv[1]).read_bytes() == a, 'Entrypoint output differs'
    print(json.dumps({'result':'PASS','text_rows':len(c.text_boxes),
                      'determinism':'two renders byte-identical',**result},indent=2))


if __name__ == '__main__':
    main()
