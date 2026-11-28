# SPDX-License-Identifier: MIT
"""Original geometric illustrations. Shapes are editorial symbols, not photos."""
import math

INK = '#192c31'
PAPER = '#f4f0e5'
GOLD = '#d9ac5b'
RED = '#b54432'
TEAL = '#357b7c'


def icon(c, name, x, y):
    c.circle(x+37,y+37,39,'#e8e4d8')
    def line(a,b,d,e,color=INK,w=2.0):
        c.line(x+a,y+b,x+d,y+e,color,w)
    def rect(a,b,w,h,color=INK):
        c.rect(x+a,y+b,w,h,color)
    def poly(points,color=INK):
        c.poly([(x+a,y+b) for a,b in points],color)
    if name == 'ukraine':
        poly([(13,14),(60,14),(60,39),(56,52),(37,66),(18,52),(13,39)],TEAL)
        poly([(13,33),(60,33),(60,39),(56,52),(37,66),(18,52),(13,39)],GOLD)
        line(23,25,51,25,PAPER,3)
        line(37,22,37,49,INK,3)
        poly([(31,46),(43,46),(37,55)],INK)
        for a,b in [(20,9),(53,7),(64,22)]:
            line(a,b,a+6,b-6,RED,3)
    elif name == 'ballot':
        rect(13,36,49,28,TEAL)
        poly([(13,36),(23,28),(69,28),(62,36)],INK)
        poly([(28,12),(54,18),(48,43),(22,37)],PAPER)
        line(30,26,35,32,RED,3)
        line(35,32,46,21,RED,3)
        line(26,51,49,51,PAPER,2)
    elif name in ('justice','kenya'):
        rect(33,20,7,41,INK)
        rect(19,60,35,5,INK)
        line(12,26,61,26,INK,3)
        c.circle(x+36.5,y+16,5,GOLD)
        for center in (16,57):
            line(center,26,center-10,44,INK,1.5)
            line(center,26,center+10,44,INK,1.5)
            poly([(center-12,44),(center+12,44),(center+7,51),(center-7,51)],TEAL)
        if name == 'kenya':
            rect(9,69,56,3,RED)
    elif name == 'storm':
        for a,b,r in [(21,29,12),(36,22,17),(53,29,12)]:
            c.circle(x+a,y+b,r,TEAL)
        rect(20,28,35,14,TEAL)
        poly([(38,36),(29,53),(38,53),(31,70),(51,46),(41,46)],GOLD)
        for a in (17,26,57,65):
            line(a,47,a-4,57,TEAL,2)
    elif name == 'chip':
        rect(20,20,36,36,TEAL)
        rect(25,25,26,26,PAPER)
        c.text(x+28,y+28,'AI','map',INK)
        for a in range(25,57,10):
            line(a,13,a,20,INK,2)
            line(a,56,a,63,INK,2)
            line(13,a,20,a,INK,2)
            line(56,a,63,a,INK,2)
        line(17,62,62,17,RED,4)


def gulf_map(c, x, y):
    """Simplified regional locator, explicitly not a navigational chart."""
    sea = '#25464b'
    land = '#426065'
    c.rect(x,y,322,222,sea)
    for i in range(1,8):
        c.line(x+i*40,y,x+i*40,y+222,'#2e5055',.5)
    for i in range(1,6):
        c.line(x,y+i*37,x+322,y+i*37,'#2e5055',.5)
    c.poly([(x,y),(x+322,y),(x+322,y+93),(x+279,y+87),
            (x+231,y+70),(x+195,y+62),(x+158,y+69),
            (x+116,y+65),(x+76,y+37),(x+36,y+20),(x,y+13)],land)
    c.poly([(x,y+80),(x+28,y+102),(x+65,y+107),(x+94,y+101),
            (x+110,y+80),(x+125,y+94),(x+133,y+122),
            (x+188,y+176),(x+205,y+222),(x,y+222)],land)
    c.text(x+204,y+18,'IRAN','map',PAPER)
    c.text(x+36,y+155,'OMAN','map',PAPER)
    c.text(x+7,y+62,'UAE','source','#c2d3ce')
    c.circle(x+137,y+81,5,GOLD)
    c.line(x+143,y+80,x+191,y+60,GOLD,1)
    c.text(x+178,y+43,'HORMUZ','label',GOLD)
    for j in range(8):
        c.line(x+149+j*17,y+99+j*9,x+157+j*17,y+103+j*9,GOLD,2)
    c.text(x+187,y+178,'GULF OF OMAN','label','#c2d3ce')
    # Merchant ship: container deck, bridge, hull and wake.
    sx,sy = x+207,y+131
    c.poly([(sx-33,sy),(sx+40,sy),(sx+27,sy+14),(sx-24,sy+14)],PAPER)
    for i in range(4):
        c.rect(sx-23+i*11,sy-10,9,9,GOLD)
    c.rect(sx+24,sy-22,10,22,PAPER)
    c.line(sx+29,sy-22,sx+29,sy-31,PAPER,2)
    c.line(sx-43,sy+20,sx+31,sy+20,'#779394',1)
    c.text(x+12,y+204,'SCHEMATIC / NOT TO SCALE','source','#c2d3ce')
