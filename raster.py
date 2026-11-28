# SPDX-License-Identifier: MIT
"""Small deterministic RGB rasterizer; no display server or imaging library."""
import json
import math
from pathlib import Path
import struct
import zlib

SCALE = 2
WIDTH = HEIGHT = 1024


def rgb(value):
    return tuple(bytes.fromhex(value.lstrip('#'))) if isinstance(value, str) else value


class Canvas:
    def __init__(self, background):
        self.w = WIDTH * SCALE
        self.h = HEIGHT * SCALE
        self.pixels = bytearray(bytes(rgb(background)) * (self.w * self.h))
        root = Path(__file__).resolve().parent / 'assets'
        self.fonts = json.loads((root / 'type.json').read_text())
        self.masks = zlib.decompress((root / 'type.bin').read_bytes())
        self.text_boxes = []

    def rect(self, x, y, w, h, color):
        x0, y0 = max(0, round(x*SCALE)), max(0, round(y*SCALE))
        x1, y1 = min(self.w, round((x+w)*SCALE)), min(self.h, round((y+h)*SCALE))
        if x1 <= x0 or y1 <= y0:
            return
        row = bytes(rgb(color)) * (x1-x0)
        for yy in range(y0, y1):
            off = (yy*self.w+x0)*3
            self.pixels[off:off+len(row)] = row

    def poly(self, points, color):
        pts = [(x*SCALE, y*SCALE) for x, y in points]
        low = max(0, math.floor(min(y for x, y in pts)))
        high = min(self.h, math.ceil(max(y for x, y in pts)))
        for yy in range(low, high):
            sy = yy + .5
            cuts = []
            for a, b in zip(pts, pts[1:]+pts[:1]):
                if (a[1] <= sy < b[1]) or (b[1] <= sy < a[1]):
                    cuts.append(a[0]+(sy-a[1])*(b[0]-a[0])/(b[1]-a[1]))
            cuts.sort()
            for a, b in zip(cuts[::2], cuts[1::2]):
                x0, x1 = max(0, math.ceil(a-.5)), min(self.w, math.ceil(b-.5))
                if x1 > x0:
                    off = (yy*self.w+x0)*3
                    self.pixels[off:off+(x1-x0)*3] = bytes(rgb(color))*(x1-x0)

    def circle(self, x, y, radius, color):
        self.poly([(x+radius*math.cos(a*math.tau/80),
                    y+radius*math.sin(a*math.tau/80)) for a in range(80)], color)

    def line(self, x0, y0, x1, y1, color, width=1):
        length = math.hypot(x1-x0, y1-y0)
        if not length:
            return
        dx, dy = -(y1-y0)*width/length/2, (x1-x0)*width/length/2
        self.poly([(x0+dx,y0+dy),(x1+dx,y1+dy),
                   (x1-dx,y1-dy),(x0-dx,y0-dy)], color)

    def width(self, text, style):
        glyphs = self.fonts[style]['glyphs']
        return sum(glyphs[c][5] for c in text) / SCALE

    def text(self, x, y, text, style, color, max_width=None):
        font = self.fonts[style]
        width = self.width(text, style)
        if max_width is not None and width > max_width + .1:
            raise ValueError(f'Text overflow: {text!r}: {width:.1f} > {max_width}')
        self.text_boxes.append((x, y, width, font['height']/SCALE, text))
        pen = round(x*SCALE)
        top = round(y*SCALE)
        cr, cg, cb = rgb(color)
        for char in text:
            off, gw, gh, ox, oy, advance = font['glyphs'][char]
            for gy in range(gh):
                yy = top + oy + gy
                if not 0 <= yy < self.h:
                    continue
                for gx in range(gw):
                    alpha = self.masks[off+gy*gw+gx]
                    xx = pen + ox + gx
                    if alpha and 0 <= xx < self.w:
                        p = (yy*self.w+xx)*3
                        inv = 255-alpha
                        self.pixels[p] = (self.pixels[p]*inv+cr*alpha+127)//255
                        self.pixels[p+1] = (self.pixels[p+1]*inv+cg*alpha+127)//255
                        self.pixels[p+2] = (self.pixels[p+2]*inv+cb*alpha+127)//255
            pen += advance
        return width

    def png(self):
        raw = bytearray()
        p, w = self.pixels, self.w
        for y in range(HEIGHT):
            raw.append(0)
            for x in range(WIDTH):
                a = ((y*2)*w+x*2)*3
                b = a+w*3
                for channel in range(3):
                    raw.append((p[a+channel]+p[a+3+channel]+p[b+channel]+p[b+3+channel]+2)//4)
        def chunk(kind, data):
            return struct.pack('>I',len(data))+kind+data+struct.pack('>I',zlib.crc32(kind+data)&0xffffffff)
        header = struct.pack('>IIBBBBB', WIDTH, HEIGHT, 8, 2, 0, 0, 0)
        return b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',header)+chunk(b'IDAT',zlib.compress(raw,9))+chunk(b'IEND',b'')
