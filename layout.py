# SPDX-License-Identifier: MIT
"""World Ledger / 27 November 2026. All editorial text is embedded."""
from illustrations import INK, PAPER, GOLD, RED, TEAL, icon, gulf_map

STORIES = [
    ('02 / UKRAINE', ['Zelensky rebukes', 'Trump on Putin'],
     ['In a BBC interview, he urges more US',
      'pressure on Russia and says delayed',
      'air-defence missiles are costing lives.'], 'BBC', 'ukraine'),
    ('03 / NEW ZEALAND', ['NZ final count:', 'bloc loses majority'],
     ['Luxon\'s bloc has 65 of 130 seats.',
      'It needs 66; the Opportunity party',
      'holds the key to forming a government.'], 'THE GUARDIAN', 'ballot'),
    ('04 / KENYA', ['Cult leader guilty:', 'over 123 deaths'],
     ['Paul Mackenzie is convicted of',
      'manslaughter in the starvation case.',
      'His lawyer says he will appeal.'], 'AL JAZEERA / REUTERS / AP', 'kenya'),
    ('05 / CANADA', ['Quebec symbols', 'ban largely upheld'],
     ['Supreme Court backs most of Bill 21,',
      'which bars religious symbols for',
      'some public-sector workers.'], 'THE GUARDIAN', 'justice'),
    ('06 / UNITED STATES', ['US storm outages', 'linger into Friday'],
     ['Over 260,000 still without power',
      'by Friday evening; flooding and',
      'flight disruption persist.'], 'BBC', 'storm'),
    ('07 / TECHNOLOGY', ['OpenAI sues Apple', 'over trade secrets'],
     ['Friday court filing alleges stolen',
      'trade secrets and supplier blocking.',
      'These are claims, not court findings.'], 'REUTERS VIA AL JAZEERA', 'chip'),
]


def card(c, x, y, story):
    label, headline, body, source, symbol = story
    c.rect(x,y,466,180,'#f9f6ef')
    c.rect(x,y,3,180,TEAL)
    c.text(x+17,y+8,label,'label',TEAL,max_width=350)
    icon(c,symbol,x+370,y+12)
    for i, line in enumerate(headline):
        c.text(x+17,y+29+i*32,line,'head',INK,max_width=350)
    for i, line in enumerate(body):
        c.text(x+17,y+99+i*22,line,'body',INK,max_width=432)
    c.text(x+17,y+163,source,'source','#606967',max_width=432)


def render(c):
    c.rect(0,0,1024,10,INK)
    c.text(34,21,'WORLD LEDGER','mast',INK,max_width=958)
    # A quiet globe mark balances the masthead without competing with the date.
    c.circle(955,48,28,TEAL)
    c.circle(955,48,25,PAPER)
    c.line(928,48,982,48,TEAL,1.5)
    for latitude in (-13,13):
        c.line(933,48+latitude,977,48+latitude,TEAL,1)
    for direction in (-1,1):
        points = [(955+direction*13*(1-((j-10)/10)**2),22+j*2.6)
                  for j in range(21)]
        for a,b in zip(points,points[1:]):
            c.line(*a,*b,TEAL,1)
    c.circle(969,36,4,RED)
    c.text(37,96,'ONE DAY. SEVEN STORIES. A WORLD IN VIEW.','label',TEAL)
    c.text(588,86,'27 NOVEMBER 2026','date',INK,max_width=402)
    c.line(34,132,990,132,INK,2)
    c.text(37,140,'FRIDAY / GLOBAL NEWS BRIEF','label','#606967')
    c.text(676,140,'REPORTED TODAY / SOURCES BELOW','label','#606967')
    # The lead has a dark field; the lighter cards below form an orderly grid.
    c.rect(34,170,956,239,INK)
    c.text(53,181,'01 / IRAN BLOCKADE','label',GOLD)
    c.text(53,202,'US reports ship','lead',PAPER,max_width=580)
    c.text(53,252,'disabled off Iran','lead',PAPER,max_width=580)
    for i, text in enumerate([
        "Pacific Archer's crew unharmed, US says.",
        'Iran claims a tanker hit in Hormuz;',
        'that claim is not independently verified.',
    ]):
        c.text(54,316+i*23,text,'deck',PAPER,max_width=575)
    c.text(54,389,'REPORTED 27 NOV / AL JAZEERA + AP','source','#c2d3ce')
    gulf_map(c,650,178)
    for index, story in enumerate(STORIES):
        card(c,34+(index%2)*490,424+(index//2)*190,story)
    c.line(34,985,990,985,INK,1)
    c.text(36,991,'27 NOV 2026 / BBC + THE GUARDIAN + AL JAZEERA / ORIGINAL CODE-DRAWN ILLUSTRATIONS','source','#606967')
    return c
