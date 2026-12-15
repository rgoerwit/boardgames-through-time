from collections import defaultdict
from html import escape
from heapq import heappop, heappush
from math import atan2, cos, sin
from os import environ
from pathlib import Path
import csv
import re

from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

from genre_panels import GENRE_PANELS


WORK = Path(__file__).resolve().parent
ROOT = WORK.parent
DATA = ROOT / 'data'
OUTPUT = Path(environ.get('POSTER_OUTPUT_DIR', ROOT / 'build'))
OUTPUT.mkdir(parents=True, exist_ok=True)
STEM = 'board-games-through-time'
REPOSITORY_URL = 'https://github.com/rgoerwit/boardgames-through-time'
# Set this to the planned tag when preparing the final artwork in a print release PR.
PRINT_RELEASE_TAG = None
W, H = 3456, 2304
PAPER, WHITE = '#FAF6ED', '#FFFCF6'
INK, MUTED, LINE = '#192B2B', '#4B605D', '#D5D9CB'
TEAL, RUST = '#245A55', '#A75437'
FONT_DIR = Path(environ.get('POSTER_FONT_DIR', '/System/Library/Fonts/Supplemental'))
FONTS = {
    'body': ('Arial.ttf', 'Arial', 'normal'),
    'strong': ('Arial Bold.ttf', 'Arial', 'bold'),
    'headline': ('Georgia.ttf', 'Georgia', 'normal'),
    'cond': ('Arial Narrow Bold.ttf', 'Arial Narrow', 'bold'),
}
for role, (file, _, _) in FONTS.items():
    pdfmetrics.registerFont(TTFont(role, str(FONT_DIR / file)))


def width(s, font, size):
    return pdfmetrics.stringWidth(s, font, size)


def wrap(s, font, size, max_width):
    lines = []
    for section in s.split('\n'):
        line = ''
        for word in section.split():
            test = f'{line} {word}'.strip()
            if line and width(test, font, size) > max_width:
                lines.append(line)
                line = word
            else:
                line = test
        lines.append(line)
    return lines


class Artwork:
    def __init__(self):
        self.pdf = canvas.Canvas(str(OUTPUT / f'{STEM}.pdf'), pagesize=(W, H), pageCompression=1, invariant=1)
        self.pdf.setTitle('Board Games Through Time')
        self.pdf.setSubject('48 × 32 inch poster of documented tabletop design lineages, 1900–2026')
        self.svg = [f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="48in" height="32in" viewBox="0 0 {W} {H}">',
                    '<title>Board Games Through Time</title><desc>A timeline with nine play-style lanes and nine genre close-ups of documented board-game lineages.</desc>']

    def group(self, label):
        self.svg.append(f'<g id="{escape(label, quote=True)}">')

    def end(self):
        self.svg.append('</g>')

    def rect(self, x, y, w, h, fill=None, stroke=None, sw=1, radius=0, dash=None):
        c = self.pdf
        c.setLineWidth(sw)
        c.setDash(dash or [])
        if fill:
            c.setFillColor(colors.HexColor(fill))
        if stroke:
            c.setStrokeColor(colors.HexColor(stroke))
        if radius:
            c.roundRect(x, H-y-h, w, h, radius, stroke=bool(stroke), fill=bool(fill))
        else:
            c.rect(x, H-y-h, w, h, stroke=bool(stroke), fill=bool(fill))
        c.setDash([])
        dash_svg = f' stroke-dasharray="{" ".join(map(str, dash))}"' if dash else ''
        self.svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{fill or "none"}" stroke="{stroke or "none"}" stroke-width="{sw}"{dash_svg}/>')

    def path(self, points, stroke=INK, sw=1, dash=None, fill=None, close=False):
        c = self.pdf
        c.setStrokeColor(colors.HexColor(stroke or INK))
        if fill:
            c.setFillColor(colors.HexColor(fill))
        c.setLineWidth(sw)
        c.setLineJoin(1)
        c.setLineCap(1)
        c.setDash(dash or [])
        p = c.beginPath()
        p.moveTo(points[0][0], H-points[0][1])
        for x, y in points[1:]:
            p.lineTo(x, H-y)
        if close:
            p.close()
        c.drawPath(p, stroke=bool(stroke), fill=bool(fill))
        c.setDash([])
        data = 'M ' + ' L '.join(f'{x:.2f} {y:.2f}' for x, y in points) + (' Z' if close else '')
        dash_svg = f' stroke-dasharray="{" ".join(map(str, dash))}"' if dash else ''
        self.svg.append(f'<path d="{data}" fill="{fill or "none"}" stroke="{stroke or "none"}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"{dash_svg}/>')

    def line(self, x, y, x2, y2, col=LINE, sw=1):
        self.path([(x, y), (x2, y2)], col, sw)

    def text(self, x, y, s, font='body', size=16, color=INK, align='left', href=None):
        c = self.pdf
        c.setFillColor(colors.HexColor(color))
        c.setFont(font, size)
        draw = {'left': c.drawString, 'center': c.drawCentredString, 'right': c.drawRightString}[align]
        draw(x, H-y, s)
        family, weight = FONTS[font][1:]
        anchor = {'left': 'start', 'center': 'middle', 'right': 'end'}[align]
        tag = f'<text x="{x}" y="{y}" fill="{color}" font-family="{family}, sans-serif" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{escape(s)}</text>'
        if href:
            w = width(s, font, size)
            x0 = x - (w if align == 'right' else w/2 if align == 'center' else 0)
            hit = (x0-2, H-y-4, x0+w+2, H-y+size)
            if href.startswith('#'):
                c.linkRect('', href[1:], hit, relative=0, thickness=0)
            else:
                c.linkURL(href, hit, relative=0, thickness=0)
            tag = f'<a xlink:href="{escape(href, quote=True)}">{tag}</a>'
        self.svg.append(tag)

    def paragraph(self, x, y, s, w, size=16, leading=21, color=MUTED, font='body'):
        for i, line in enumerate(wrap(s, font, size, w)):
            self.text(x, y+i*leading, line, font, size, color)
        return y+len(wrap(s, font, size, w))*leading

    def dot(self, x, y, radius, fill, stroke=None, sw=1):
        c = self.pdf
        c.setFillColor(colors.HexColor(fill))
        if stroke:
            c.setStrokeColor(colors.HexColor(stroke))
            c.setLineWidth(sw)
        c.circle(x, H-y, radius, fill=1, stroke=bool(stroke))
        self.svg.append(f'<circle cx="{x}" cy="{y}" r="{radius}" fill="{fill}" stroke="{stroke or "none"}" stroke-width="{sw}"/>')

    def arrow(self, points, kind='Adaptation', col=TEAL, sw=2.3, size=8, halo=None):
        pts = [p for i,p in enumerate(points) if i == 0 or p != points[i-1]]
        dashes = {'Adaptation': None, 'Influence': [8, 5], 'Title or license': [1.5, 5], 'Presumed influence': [1.5, 3, 8, 3]}[kind]
        if halo:
            self.path(pts, halo, sw+5)
        self.path(pts, col, sw, dashes)
        x, y = pts[-1]
        angle = atan2(y-pts[-2][1], x-pts[-2][0])
        down = (-sin(angle), cos(angle))
        back = (x-size*cos(angle), y-size*sin(angle))
        left = (back[0]+size*.48*down[0], back[1]+size*.48*down[1])
        right = (back[0]-size*.48*down[0], back[1]-size*.48*down[1])
        if kind == 'Adaptation':
            self.path([left, (x, y), right], col, 0.8, fill=col, close=True)
        elif kind in {'Influence', 'Presumed influence'}:
            self.path([left, (x, y), right], col, sw)
        else:
            tail = (x-2*size*cos(angle), y-2*size*sin(angle))
            self.path([left, (x,y), right, tail], col, 1.4, fill=WHITE, close=True)

    def finish(self):
        self.pdf.showPage()
        self.pdf.save()
        self.svg.append('</svg>')
        (OUTPUT / f'{STEM}.svg').write_text('\n'.join(self.svg), encoding='utf-8')


def records(*names):
    rows = []
    for name in names:
        with (DATA / name).open(encoding='utf-8', newline='') as source:
            table = csv.reader(source, delimiter='\t', quoting=csv.QUOTE_NONE)
            header = next(table)
            for line, row in enumerate(table, 2):
                if len(row) != len(header):
                    raise ValueError(f'{name}:{line}: expected {len(header)} columns')
                rows.append(row)
    return rows


GAMES = {r[0]: r for r in records('games.tsv', 'modern-games.tsv', 'review-games.tsv', 'present-games.tsv', 'revision-games.tsv', 'euro-games.tsv', 'genre-games.tsv')}
ROLES = {g: role for role, ids in records('poster-roles.tsv') for g in ids.split(',')}
LANE_OVERRIDES = {g: lane for lane, ids in records('revision-lanes.tsv') for g in ids.split(',')}
CROSS_LANES = {game:lane for lane, ids in records('cross-lanes.tsv') for game in ids.split(',')}
MEDIA_SOURCES = {'colossus', 'pcrail', 'dorfpc', 'slaypc'}
DIGITAL_FOOTER = (('dorfpc', 'dorftable', 'Dorfromantik'), ('slaypc', 'slay', 'Slay the Spire'))
RELATIONSHIP_KEY = (
    ('Adaptation', 'Adaptation, revision or sequel', 'Main map + panels'),
    ('Influence', 'Documented design influence', 'Main map + panels'),
    ('Title or license', 'Title, license or shared setting', 'Panels + letter Y'),
    ('Rules parallel', 'Rules comparison · line or ≈', 'Main map + panels'),
)
REL_RECORDS = records('relationships.tsv', 'modern-relationships.tsv', 'review-relationships.tsv', 'present-relationships.tsv', 'revision-relationships.tsv', 'euro-relationships.tsv', 'genre-relationships.tsv')
COMPARE_DISPLAY = {(a,b): nodes.split(',') if nodes else [] for a,b,nodes in records('map-comparison-display.tsv')}
COMPARE_ROWS = records('map-comparisons.tsv')
COMPARE_TAGS = {}
COMPARE_PATHS = {}
COMPARE_NOTES = {}
ISOLATE_SOURCES = {id: (location, rationale) for id,location,rationale in records('map-isolate-sources.tsv')}
REL = {(a,b): (kind,label) for a,b,kind,label,*_ in REL_RECORDS}
REL_SOURCES = {(a,b): src.split()[0] for a,b,*_,src in REL_RECORDS}
for a,b,aliases,reason,mode,source in COMPARE_ROWS:
    REL[a,b] = ('Rules parallel', reason)
    REL_SOURCES.setdefault((a,b), source or GAMES[a][-1].split()[0])

LANES = [
    ('Race & family', 'Racing, dice & risk', 'Speed, bets and whether to stop', '#8B4D2F', '#F5E8DB'),
    ('Words & party', 'Clues, words & cards', 'Clues, sets and short games', '#644B80', '#EEE8F3'),
    ('Hidden roles', 'Hidden roles', 'Secret teams, bluffing and votes', '#985550', '#F2E5E0'),
    ('Abstract', 'Spatial & write-in games', 'Patterns, tiles and individual sheets', '#22675D', '#E4EFE8'),
    ('Conflict', 'Conflict & tactics', 'Contested maps and asymmetric powers', '#8D424E', '#F4E6E6'),
    ('Trade & networks', 'Trade & networks', 'Routes, industry and shared resources', '#325D83', '#E8EFF4'),
    ('Engine & actions', 'Actions & engines', 'Worker placement, economies and spatial engines', '#52642F', '#EDF0DF'),
    ('Cards & combinations', 'Cards & combinations', 'Drafting, tableaux and deckbuilding', '#545383', '#EDEBF5'),
    ('Co-op & campaign', 'Co-op & campaigns', 'Shared problems and longer stories', '#465F6C', '#E8EFF0'),
]
BOUNDS = [304, 616, 864, 1136, 1448, 1784, 2272, 2672, 3064, 3400]
BANDS = [(1900,1959,'1900–59'), (1960,1989,'1960–89'), (1990,1999,'1990s'), (2000,2009,'2000s'),
         (2010,2014,'2010–14'), (2015,2019,'2015–19'), (2020,2022,'2020–22'),
         (2023,2024,'2023–24'), (2025,2026,'2025–26')]
G_TOP, LANE_H, STEP, CARD_H = 304, 136, 8, 40
G_BOTTOM = G_TOP + LANE_H*len(LANES)

SHORT_TITLES = {
    'landlord': 'The Landlord’s Game', 'trivial': 'Trivial Pursuit', 'clue': 'Clue / Cluedo',
    'catan': 'Catan', 'aos': 'Age of Steam', '1830': '1830: Railways &\nRobber Barons',
    'rrt': 'Railroad Tycoon\nThe Boardgame', 'brumb': 'Brass: Birmingham', 'brass': 'Brass',
    'masterpiece': 'Masterpiece', 'sherlock': 'Sherlock Holmes\nConsulting Detective',
    'ttr': 'Ticket to Ride', 'terraform': 'Terraforming Mars',
    'arkham': 'Arkham Horror\nThe Card Game', 'clank': 'Clank!', 'duneimp': 'Dune: Imperium',
    'uprising': 'Dune: Imperium\nUprising', 'middleduel': 'Duel for Middle-earth',
    'sky': 'Sky Team', 'panlegacy': 'Pandemic Legacy\nSeason 1', 'crew': 'The Crew\nPlanet Nine',
    'cozy': 'Cozy Stickerville', 'dorftable': 'Dorfromantik', 'daybreak': 'Daybreak',
    'fellowtrick': 'Fellowship of the\nRing: Trick-Taking', 'twotowers': 'The Two Towers\nTrick-Taking',
    'fate': 'Fate of the Fellowship', 'gang': 'The Gang', 'slay': 'Slay the Spire\nThe Board Game',
    'heat': 'Heat: Pedal to the Metal', 'seti': 'SETI', 'jinxo': 'JinxO / Dito!',
    'sixnimmt': '6 nimmt!', 'cn_duet': 'Codenames Duet', 'mahjong': 'Mahjong',
    'quacks': 'Quacks', 'micro': 'MicroMacro: Crime City', 'castles': 'Castles of Burgundy',
    'taketime': 'Take Time', 'familiar': 'Familiar’s Trouble', 'hameln': 'Hameln Cave',
    'crewdeep': 'The Crew:\nMission Deep Sea', 'ttrlegacy': 'Ticket to Ride\nLegacy',
    'coin': 'Cuba Libre', 'avalon': 'The Resistance: Avalon',
    'onenight': 'One Night Ultimate\nWerewolf', 'sanctuary': 'Sanctuary',
    'exit': 'EXIT: The Game', 'unlock':'Unlock! Escape Adventures',
    'caverna':'Caverna', 'dartmoor':'Forest Shuffle: Dartmoor', 'smoky':'Forest Shuffle:\nSmoky Mountains',
    'folkmonopoly':'Folk Monopoly', 'lr':'Lancashire Railways', 'knizialotr':'Lord of the Rings',
    'pathfinder':'Pathfinder',
    'micro':'MicroMacro', 'crew':'The Crew', 'oath':'Oath', 'android':'Netrunner', 'people':'We the People', 'hannibal':'Hannibal: Rome vs. Carthage',
    '1830':'1830', 'ti4':'Twilight Imperium IV', 'marvelchamp':'Marvel Champions', 'ttrlegacy':'Ticket to Ride Legacy', 'fate':'Fate of the Fellowship', 'epicduels':'Star Wars: Epic Duels', 'onenightjp':'One Night Werewolf',
    'vast':'Vast: The Crystal Caverns', 'colossus':'Shadow of the Colossus',
    'slay':'Slay the Spire', 'racegalaxy':'Race for the Galaxy',
}
TRACE_GAMES = {'everdell', 'arcs', 'unmatched', 'leviathan'}
TRACE_STATIONS = TRACE_GAMES | {'sticheln', 'racegalaxy', 'agricola', 'caylus', 'tannhauser', 'colossus'}
TRACE_EDGES = {('agricola','everdell'), ('epicduels','unmatched'), ('root','arcs'),
               ('gloom','leviathan'), ('marvelchamp','leviathan'), ('brass','brumb'), ('everdell','emerland')}
KEY_GAMES = set('leviathan unmatched everdell terramystica gaia scythe agentavenue tagteam monopoly catan rrt brumb ttr brass hanabi taketime patchwork heat flip sky ark wingspan panlegacy blood toy arcs bomb cozy rebirth ttrlegacy'.split())
STORY = {
    **dict.fromkeys('blood mafia werewolf resistance avalon onenight onenightjp secrethitler coup'.split(),1),
    **dict.fromkeys('monopoly landlord folkmonopoly catan aos 1829 1830 lr rrt brass brumb powergrid ttr ttrlegacy gwt'.split(),2),
    **dict.fromkeys('magic android dominion spiritwarriors2 kingdom duel middleduel clank duneimp uprising sushigo ascension arnak'.split(),3),
    **dict.fromkeys('pandemic knizialotr panlegacy hanabi themind taketime fate gloom frost spirit sky crew fellowtrick colossus leviathan marvelchamp'.split(),4),
    **dict.fromkeys('carcassonne azul cascadia qwixx carto cartoheroes railink railinkc'.split(),5),
    **dict.fromkeys('puertorico racegalaxy rollgalaxy caylus agricola caverna terramystica scythe ark sanctuary terraform wingspan everdell emerland gaia innovationage whitecastle'.split(),6),
    **dict.fromkeys('risk diplomacy twilight people hannibal coin root oath sticheln arcs epicduels vast unmatched ti4'.split(),7),
    **dict.fromkeys('clue scrabble pictionary cranium codenames cn_duet justone mysterium turing hitster'.split(),8),
    **dict.fromkeys('yahtzee kingtokyo life cantstop quacks flamme heat flip hotstreak'.split(),9),
}
NOTE = {
    'gang': 'From Hold’em', 'dorftable': 'From Dorfromantik (PC)', 'slay': 'From PC original',
    'battleship':'From paper grids', 'android':'From 1996 game', 'ti4':'From 1997 edition',
    'jinxo': 'Dito!: 2026 German award', 'rebirth': '2026 Kennerspiel winner',
    'mahjong': 'Draw, discard, make sets', 'sixnimmt': 'BGA: most players [a]',
    'sky': '2 players only', 'toy': '2 players only', 'patchwork': '2 players only',
    'ark': '1–4 players · BGA most hours [a]', 'brumb': 'Sequel to Brass', 'brass': 'Reissued as Brass: Lancashire',
    'wingspan': '1–5 players', 'carto': '1–100 players', 'taketime':'From Hanabi + The Mind',
    'wingspocket': 'A Wingspan adaptation', 'finspan':'Inspired by Wingspan',
    'wyrmspan':'Inspired by Wingspan', 'middleduel':'From 7 Wonders Duel',
    'hues': 'Clues by color', 'endeavor_deep':'Reworks Age of Sail', 'cozy':'Cooperative · 1–6 players',
    'fate':'Reworks the Pandemic system', 'sanctuary':'Reworks Ark Nova',
    'arcs':'Prototype: Root + Sticheln',
    'middleduel':'Drafting + map control', 'gwt':'Deckbuilding + route timing',
    'duneimp':'Deckbuilding + worker placement', 'arnak':'Deckbuilding + worker placement',
    'leviathan':'From Shadow of the Colossus', 'unmatched':'Epic Duels · zones in P7',
    'pathfinder':'From D&D 3.5', 'brpitt':'Expected 2027 fulfillment',
    'colossus':'Video game · giant climbing',
    'crew':'From classic trick-taking', 'knizialotr':'Shared goals, scarce resources',
    'lr':'Also published as Volldampf',
    'gloom':'Dual-use cards', 'marvelchamp':'Cards as resources', 'tannhauser':'Pathfinding zones',
    'vast':'Deep asymmetry',
    'everdell':'Workers + tableau', 'feastodin':'Workers + polyominoes', 'quacks':'Bag-building + push-your-luck',
}


def year(id):
    if id == 'leviathan': return 2024
    if id == 'folkmonopoly': return 1915
    if id == 'mahjong':
        return 1924
    if id == 'ungame':
        return 1972
    if id in ('mafia','werewolf'):
        return {'mafia':1988,'werewolf':1997}[id]
    return int(re.search(r'\b(?:18|19|20)\d{2}\b', GAMES[id][2]).group())
STORY.update(vantage=4, endeavor_deep=6, arkham=4, chainmail=4, dnd=4, pathfinder=4,
             waterdeep=6, arrakis=7, brlanc=2, brpitt=2, apples=8, cah=8, war2004=7, rebellion=7,
             splendor=3, splduel=3)


def stamp(id):
    if id == 'mahjong': return '1920s US'
    if id == 'ungame': return '1970s'
    if id == 'landlord': return '1904 patent'
    if id == 'folkmonopoly': return 'Early 20th c.'
    if id == 'spiritwarriors2': return 'Unpublished prototype'
    if id == 'knizialotr': return '2000 · Knizia'
    if id == 'coin': return '2013 · COIN'
    if id in MEDIA_SOURCES: return f'{year(id)} · VIDEO GAME'
    if id == 'war2004': return '2004 · rev. 2011'
    if id == 'dnd': return '1974 · Gygax & Arneson'
    if id == 'brpitt': return '2026 campaign'
    if id == 'android': return '2012'
    if id in ('mafia','werewolf'): return {'mafia':'Late 1980s','werewolf':'Late 1990s'}[id]
    if id == 'leviathan': return '2024 release'
    if id == 'hitster': return '2022 Jumbo'
    if id == 'resistance': return '2009/10 editions'
    if id in ('risk','monopoly','acquire'): return f'{year(id)} edition'
    return str(year(id))


# Three registers per lane leave channels for the arrows.
ROW_PLANS = {
    ('Race & family',5): [['flamme'], ['quacks'], ['kittens']],
    ('Words & party',2): [['sticheln','apples'], ['sixnimmt'], ['cranium']],
    ('Words & party',5): [['codenames','cn_duet'], ['justone','scout'], ['mysterium','cryptid','wavelength']],
    ('Words & party',6): [['hues','hitster'], ['micro','seasalt'], ['trio','turing']],
    ('Abstract',6): [['cascadia'], ['railinkc'], ['cartoheroes']],
    ('Trade & networks',0): [['pit'], ['landlord'], ['folkmonopoly','monopoly']],
    ('Trade & networks',1): [['acquire','masterpiece'], ['1829'], ['1830']],
    ('Trade & networks',2): [['lr'], ['catan']],
    ('Trade & networks',3): [['aos','rrt'], ['brass'], ['powergrid','ttr']],
    ('Trade & networks',5): [['brlanc'], ['brumb']],
    ('Trade & networks',8): [['brpitt']],
    ('Hidden roles',4): [['onenightjp','onenight'], ['avalon','coup']],
    ('Conflict',2): [['people'], ['elgrande'], ['hannibal']],
    ('Conflict',3): [['epicduels'], ['twilight'], ['war2004']],
    ('Conflict',4): [['coin'], ['risklegacy']],
    ('Conflict',5): [['vast','root'], ['unmatched'], ['rebellion','ti4']],
    ('Conflict',7): [['arcs'], ['arrakis']],
    ('Engine & actions',3): [['puertorico'], ['caylus'], ['agricola']],
    ('Engine & actions',4): [['terramystica','concordia'], ['waterdeep','viticulture'], ['caverna']],
    ('Engine & actions',5): [['gaia','terraform'], ['scythe','everdell'], ['feastodin','gwt']],
    ('Engine & actions',8): [['sanctuary'], ['emerland']],
    ('Cards & combinations',3): [['racegalaxy'], ['spiritwarriors2'], ['dominion']],
    ('Cards & combinations',4): [['kingdom','sushigo'], ['rollgalaxy','splendor'], ['ascension','starrealms','android']],
    ('Cards & combinations',5): [['duel','clank'], ['wingspan']],
    ('Cards & combinations',6): [['duneimp'], ['arnak','splduel']],
    ('Cards & combinations',7): [['uprising','middleduel'], ['wyrmspan','faraway','castlecombo'], ['forest']],
    ('Cards & combinations',8): [['finspan','wingspocket'], ['smoky'], ['dartmoor']],
    ('Co-op & campaign',1): [['dnd'], ['chainmail'], ['sherlock']],
    ('Co-op & campaign',3): [['pathfinder','pandemic'], ['knizialotr'], ['colossus']],
    ('Co-op & campaign',5): [['panlegacy','arkham','themind'], ['exit','gloom','crew'], ['unlock','spirit','marvelchamp']],
    ('Co-op & campaign',6): [['crewdeep'], ['dorftable','frost']],
    ('Co-op & campaign',7): [['sky','bomb'], ['daybreak','gang','slay'], ['leviathan']],
    ('Co-op & campaign',8): [['fate','vantage'], ['fellowtrick','twotowers'], ['taketime','cozy']],
}
ROW_SLOTS = {
    ('Trade & networks',5):[0,1], ('Trade & networks',8):[2],
    ('Race & family',0):[0], ('Race & family',1):[1,2], ('Race & family',4):[0],

    ('Cards & combinations',5): [0,1], ('Engine & actions',6):[0], ('Engine & actions',8):[0,1], ('Trade & networks',7):[2],
    ('Race & family',5): [1,0,2], ('Race & family',6):[1],
    ('Conflict',1):[1], ('Conflict',3):[0,1,2], ('Conflict',4):[1,2], ('Conflict',2):[0,1,2], ('Conflict',7):[1,2],
    ('Co-op & campaign',3):[0,1,2], ('Co-op & campaign',6):[0,1], ('Co-op & campaign',4):[2],
    ('Hidden roles',1):[1], ('Hidden roles',2):[1], ('Hidden roles',3):[2],
    ('Hidden roles',4):[0,2], ('Hidden roles',5):[0], ('Hidden roles',6):[1],
}
X_BIAS = {'aos':.08, 'rrt':.92, 'ttr':.24,'brass':.94,'panlegacy':.13,'fate':.11,
          'fellowtrick':.10,'twotowers':.90,'taketime':.08,'cozy':.94,'vantage':.92,
          'wingspan':.74,'wingspocket':.68,'heat':.70,'flamme':.45,'kingdom':.06,
          'duneimp':.10,'uprising':.08,'root':.81,'arcs':.68,'leviathan':.04,'folkmonopoly':.48,'people':.10,'hannibal':.10,'coin':.50,'oath':.17,'brlanc':.74,'chainmail':.21,'pathfinder':.04,'pandemic':.96,'arrakis':.72}


def plan_cards():
    cells = defaultdict(list)
    for id, row in GAMES.items():
        if ROLES.get(id, row[4]) == 'Map':
            band = next(i for i,(a,b,_) in enumerate(BANDS) if a <= year(id) <= b)
            cells[(LANE_OVERRIDES.get(id,row[5]), band)].append(id)
    cards = {}
    for k, (lane, _, _, _, _) in enumerate(LANES):
        for j, (a,b,_) in enumerate(BANDS):
            ids = sorted(cells[(lane,j)], key=lambda id:(year(id), id))
            if not ids:
                continue
            rows = ROW_PLANS.get((lane,j))
            if rows is None:
                n = (len(ids)+2)//3
                rows = [ids[i:i+n] for i in range(0,len(ids),n)]
            assert sorted(id for row in rows for id in row) == sorted(ids), (lane,j,ids,rows)
            slots = ROW_SLOTS.get((lane,j), {1:[1], 2:[0,2], 3:[0,1,2]}[len(rows)])
            lo, hi = BOUNDS[j]+16, BOUNDS[j+1]-16
            for slot, row in zip(slots, rows):
                ws = []
                for id in row:
                    w = min(216, (hi-lo-24*(len(row)-1))//len(row))
                    if len(row) == 1:
                        w = min(w, 184 if j < 4 else 190)
                    if (lane,j) == ('Cards & combinations',4):
                        w = {'ascension':88,'starrealms':72,'android':96}.get(id,w)
                    if id == 'leviathan':
                        w = 232
                    ws.append(w//8*8)
                prior = lo-24
                for n,(id,w) in enumerate(zip(row,ws)):
                    frac = X_BIAS.get(id, (year(id)-a)/max(1,b-a))
                    x = round((lo+frac*(hi-lo-w))/8)*8
                    x = min(max(x,prior+24), hi-w-sum(ws[n+1:])-24*(len(row)-n-1))
                    center = G_TOP+k*LANE_H+[24,72,112][slot]
                    cards[id] = (x,center-CARD_H//2,w,CARD_H,k,j)
                    prior = x+w
    assert len(cards) == sum(ROLES.get(id,row[4]) == 'Map' for id,row in GAMES.items())
    return cards


CARDS = plan_cards()


def route_grid():
    occupied = set()
    for x,y,w,h,*_ in CARDS.values():
        for gx in range(x//8, (x+w)//8+1):
            for gy in range(y//8, (y+h)//8+1):
                occupied.add((gx,gy))
    return occupied


OBSTACLES = route_grid()
RESERVED_STEPS = set()
RESERVED_POINTS = set()
DIRECT = [(a,b) for a,b,style in records('poster-connectors.tsv') if style == 'Arrow']
PORTS = {('pandemic','panlegacy'):(0,-8), ('risklegacy','panlegacy'):(0,8),
         ('pandemic','fate'):(-16,-8), ('brass','brlanc'):(-9,0), ('werewolf','onenightjp'):(-11,0),
         ('agricola','everdell'):(8,0), ('racegalaxy','wingspan'):(8,-8), ('root','arcs'):(0,-8), ('oath','arcs'):(0,8), ('coin','root'):(0,8), ('vast','root'):(0,-8),
         ('people','twilight'):(0,-8), ('hannibal','twilight'):(0,8),
         ('epicduels','unmatched'):(0,-8), ('tannhauser','unmatched'):(0,8),
         ('gloom','leviathan'):(0,-8), ('marvelchamp','leviathan'):(0,8), ('pictionary','cranium'):(0,8), ('scrabble','cranium'):(0,-8),
         ('kingdom','sushigo'):(-8,0), ('kingdom','duel'):(8,0), ('forest','smoky'):(-8,0), ('forest','dartmoor'):(8,0), ('terramystica','gaia'):(-8,0),
         ('terramystica','scythe'):(0,0), ('terramystica','innovationage'):(8,0), ('wingspan','wyrmspan'):(-8,0), ('wingspan','finspan'):(8,0), ('themind','taketime'):(0,-8)}
MAP_NAMES = {
    'brumb':'Birmingham', 'ttrlegacy':'Rail Legacy', 'terraform':'T. Mars', 'wingspan':'Wingspan', 'themind':'The Mind',
    'arrakis':'War for Arrakis', 'magic':'Magic', 'splduel':'Splendor Duel', 'dnd':'D&D', 'waterdeep':'Waterdeep', 'gwt':'Great Western Trail', 'arnak':'Arnak', 'panlegacy':'Pandemic Legacy', 'risklegacy':'Risk Legacy', 'taketime':'Take Time', 'wingspocket':'Pocket', 'middleduel':'Middle-earth',
    'colossus':'Shadow of the Colossus', 'everdell':'Everdell', 'racegalaxy':'Race for the Galaxy',
    'duel':'7 Wonders Duel', 'fate':'Fate (LOTR)', 'innovationage':'Age of Innovation',
}
JUMPS = defaultdict(list)
for src,dst,style in records('poster-connectors.tsv'):
    if style.startswith('Continuation '):
        letter = style[-1]
        kind = REL[src,dst][0]
        for origin,target,verb in [(src,dst,'to'), (dst,src,'from')]:
            name = MAP_NAMES.get(target, SHORT_TITLES.get(target,GAMES[target][1])).replace('\n',' ')
            JUMPS[origin].append((f'{letter} {verb} {name}',target,kind))
for src, dst, aliases, rationale, mode, evidence in COMPARE_ROWS:
    assert src in GAMES and dst in GAMES and src != dst, (src, dst)
    names = aliases.split(';')
    for id in COMPARE_DISPLAY[src,dst]:
        other = dst if id == src else src
        alias = names[0 if id == dst else -1]
        COMPARE_NOTES.setdefault(id, []).append((other, alias, mode, rationale))
        if mode == 'Named':
            assert id not in COMPARE_TAGS, (id, src, dst)
            COMPARE_TAGS[id] = other, alias
    if mode == 'Line':
        (ax,ay,aw,ah,*_), (bx,by,bw,bh,*_) = CARDS[src], CARDS[dst]
        if ay == by:
            a, b = sorted([(ax,aw),(bx,bw)])
            start,end = (a[0]+a[1]+2, ay+ah/2), (b[0]-2, ay+ah/2)
            assert start[0] < end[0], (src,dst)
            for ix,iy,iw,ih,*_ in CARDS.values():
                assert not (ix < end[0] and ix+iw > start[0] and iy < start[1] < iy+ih), (src,dst,ix,iy)
            COMPARE_PATHS[src,dst] = [start,end]
        elif src == 'exit':
            gap = ax-12
            COMPARE_PATHS[src,dst] = [(ax-2,ay+ah/2),(gap,ay+ah/2),(gap,by+bh/2),(bx-2,by+bh/2)]
        else:
            raise ValueError((src,dst))
assert set(COMPARE_DISPLAY) == {(a,b) for a,b,*_ in COMPARE_ROWS}
NAVY, NAVY_PALE = '#245475', '#E4EEF4'


def path_between(src, dst):
    ax, ay, aw, ah, *_ = CARDS[src]
    bx, by, bw, bh, *_ = CARDS[dst]
    local_gutters = {
        ('caylus','agricola'):18, ('landlord','folkmonopoly'):12, ('1829','1830'):15,
        ('spiritwarriors2','dominion'):18,
        ('puertorico','racegalaxy'):18,
    }
    # Same-band neighbors can share a clear gutter beside the cards.
    if (src,dst) in local_gutters:
        gutter = min(ax,bx)-local_gutters[src,dst]
        start_y,end_y = ay+ah/2,by+bh/2
        return [(ax-1,start_y),(gutter,start_y),(gutter,end_y),(bx-3,end_y)]
    ao, bo = PORTS.get((src,dst),(0,0))
    if (src,dst) == ('knizialotr','pandemic'):
        turn = bx+bw/2
        return [(ax+aw+1,ay+ah/2),(turn,ay+ah/2),(turn,by+bh+2)]
    if (src,dst) == ('chainmail','dnd'):
        gutter = min(ax,bx)-10
        return [(ax-1,ay+ah/2),(gutter,ay+ah/2),(gutter,by+bh/2),(bx-3,by+bh/2)]
    if (src,dst) == ('kingdom','duel'):
        start_y,end_y = ay+ah/2+8,by+bh/2
        return [(ax+aw+1,start_y),(ax+aw+12,start_y),(ax+aw+12,1256),
                (bx-16,1256),(bx-16,end_y),(bx-3,end_y)]
    # Use the open channel between station rows for these two heavily crossed routes.
    if (src,dst) in {('racegalaxy','wingspan'), ('agricola','everdell')}:
        channel = 1304 if src == 'racegalaxy' else 1168
        bend = 1424 if src == 'racegalaxy' else 1464
        start_y,end_y = ay+ah/2+ao,by+bh/2+bo
        return [(ax+aw+1,start_y),(bend,start_y),(bend,channel),
                (bx-16,channel),(bx-16,end_y),(bx-3,end_y)]
    start = ((ax+aw)//8+1, (ay+ah//2+ao)//8)
    stop = (bx//8-2, (by+bh//2+bo)//8)
    if start[0] > stop[0]:
        return None
    x0, x1 = start[0], stop[0]
    y0 = max(G_TOP//8+1,min(start[1],stop[1])-15)
    y1 = min(G_BOTTOM//8-1,max(start[1],stop[1])+15)
    dirs = ((1,0),(0,-1),(0,1))
    root = (*start,0)
    heap, dist, parent = [(0,0,root)], {root:0}, {}
    endpoint = None
    while heap:
        _, cost, state = heappop(heap)
        if dist.get(state) != cost:
            continue
        x,y,d = state
        if (x,y) == stop:
            endpoint = state
            break
        for nd,(dx,dy) in enumerate(dirs):
            pt = (x+dx,y+dy)
            if not(x0<=pt[0]<=x1 and y0<=pt[1]<=y1) or pt in OBSTACLES:
                continue
            step = tuple(sorted(((x,y),pt)))
            if step in RESERVED_STEPS:
                continue
            ncost = cost+1+(1 if nd>0 else 0)+(4 if d!=nd else 0)+(19 if pt in RESERVED_POINTS else 0)
            target = (*pt,nd)
            if ncost < dist.get(target,float('inf')):
                dist[target], parent[target] = ncost, state
                h = abs(stop[0]-pt[0])+2*abs(stop[1]-pt[1])
                heappush(heap,(ncost+h,ncost,target))
    if endpoint is None:
        return None
    grid = []
    while endpoint != root:
        grid.append(endpoint[:2])
        endpoint = parent[endpoint]
    grid.append(start)
    grid.reverse()
    for a,b in zip(grid,grid[1:]):
        RESERVED_STEPS.add(tuple(sorted((a,b))))
    RESERVED_POINTS.update(grid)
    points = [(ax+aw+1,ay+ah//2+ao)] + [(x*8,y*8) for x,y in grid] + [(bx-3,by+bh//2+bo)]
    simplified = [points[0]]
    for a,b,c in zip(points,points[1:],points[2:]):
        if not (a[0] == b[0] == c[0] or a[1] == b[1] == c[1]):
            simplified.append(b)
    simplified.append(points[-1])
    return simplified


def station_box(d, x, y, w, h, lane_index, *, medium=False, highlighted=False, featured=False):
    lane_color, tint = LANES[lane_index][3:]
    if medium:
        d.rect(x,y,w,h,MEDIA_FILL,NAVY,1.5,4,[4,3])
    else:
        d.rect(x,y,w,h,tint if highlighted else WHITE,lane_color if highlighted else '#D3D8CA',
               2.1 if featured else 1.3 if highlighted else .85,6)
    d.rect(x+1,y+7,3,h-14,lane_color,None,0,1)


def masthead(d):
    d.group('Masthead')
    d.rect(0,0,W,H,PAPER)
    d.rect(54,52,14,135,TEAL)
    d.text(95,131,'Board Games Through Time','headline',90)
    d.text(99,182,'Board and card game lineages from the early commercial era to 2026','body',28,MUTED)
    d.text(1230,181,'Blue tabs lead to close-ups below.', 'strong',17,NAVY)
    d.text(1230,204,'Match letters across gaps. “Also” names a second play lane.', 'body',17,INK)
    d.line(1810,57,1810,198,LINE,1.4)
    d.text(1854,77,'How to read the boxes', 'headline',26,INK)
    for y,highlighted,medium,label in [
        (91,False,False,'Left stripe matches the play lane'),
        (123,True,False,'Tinted fill marks a selected starting point'),
        (155,False,True,'Dashed blue outline marks a video game'),
    ]:
        station_box(d,1855,y,56,22,6,medium=medium,highlighted=highlighted)
        d.text(1924,y+16,label,'body',17,INK)
    d.text(1855,199,'Heavier arrows emphasize selected routes.','body',15,MUTED)
    d.line(2656,57,2656,198,LINE,1.4)
    d.group('Relationship key')
    d.text(2690,76,'How to read the links','headline',26,INK)
    d.text(3398,75,'WHERE TO LOOK','strong',12.5,MUTED,'right')
    for idx,(kind,label,scope) in enumerate(RELATIONSHIP_KEY):
        y=105+idx*26
        d.group(f'key-edge/{kind}')
        if kind == 'Rules parallel':
            comparison(d,(2692,y-5),(2767,y-5))
        else:
            d.arrow([(2692,y-5),(2767,y-5)],kind,TEAL)
        d.text(2783,y,label,'body',18,INK)
        d.text(3398,y-1,scope,'strong',14,MUTED,'right')
        d.end()
    d.text(2691,201,'Read forward in time or trace a favorite game back.','body',15,INK)
    d.end()
    d.line(54,213,3400,213,INK,2.0)
    d.text(305,248,'EARLIER GAMES AND SOURCES','strong',18,MUTED)
    d.text(1449,248,'MODERN GAMES  /  2010–2026','strong',20,TEAL)
    d.text(3399,248,'Background shades distinguish earlier and modern time bands','body',15,MUTED,'right')
    for i,(_,_,label) in enumerate(BANDS):
        x, w = BOUNDS[i], BOUNDS[i+1]-BOUNDS[i]
        d.rect(x,263,w,40,'#E9E9DD' if i<4 else '#DCEBE3')
        d.text(x+14,289,label,'strong',20,INK)
        if i:
            d.line(x,263,x,303,WHITE,1.2)
    d.end()


def grid(d):
    d.group('Time bands and play lanes')
    for k,(_,title,sub,col,tint) in enumerate(LANES):
        y = G_TOP+k*LANE_H
        d.rect(54,y,3346,LANE_H,'#F5F1E5' if k%2==0 else '#F8F4EA')
        d.rect(1448,y,1952,LANE_H,'#EEF3EA' if k%2==0 else '#F3F5EC')
        d.rect(54,y,244,LANE_H,tint)
        d.rect(54,y,5,LANE_H,col)
        d.line(54,y,3400,y,'#D5D9CC',1.1)
        fs=min(30,30*204/width(title,'cond',30))
        d.text(77,y+57,title,'cond',fs,col)
        d.paragraph(78,y+86,sub,200,16,21,MUTED)
    for j,x in enumerate(BOUNDS):
        d.line(x,G_TOP,x,G_BOTTOM,'#6E9B8F' if j==4 else '#D7DCD0',3.2 if j==4 else 0.9)
    d.line(54,G_BOTTOM,3400,G_BOTTOM,LINE,1.2)
    d.end()


def network(d):
    d.group('Documented main-map arrows')
    routed, deferred = [], []
    segments = []
    for src,dst in sorted(DIRECT, key=lambda edge: edge not in {('racegalaxy','wingspan'), ('kingdom','duel')}):
        pts = path_between(src,dst)
        if pts:
            d.group(f'edge-{src}-{dst}')
            focused = (src,dst) in TRACE_EDGES
            d.arrow(pts,REL[(src,dst)][0],INK if focused else '#426158',
                    2.85 if focused else 2.15,10.5 if focused else 8,halo='#F6F5EA')
            d.end()
            routed.append((src,dst))
            segments.extend(zip(pts,pts[1:]))
        else:
            deferred.append((src,dst))
    d.end()
    print(f'Map routes drawn ({len(routed)}):', routed)
    assert not deferred, deferred
    d.group('Main-map rules parallels')
    for (src,dst), points in COMPARE_PATHS.items():
        for (x1,y1),(x2,y2) in zip(points,points[1:]):
            for (ax,ay),(bx,by) in segments:
                if y1 == y2 == ay == by:
                    assert max(min(x1,x2),min(ax,bx)) >= min(max(x1,x2),max(ax,bx)), (src,dst,points)
                if x1 == x2 == ax == bx:
                    assert max(min(y1,y2),min(ay,by)) >= min(max(y1,y2),max(ay,by)), (src,dst,points)
        d.group(f'comparison-{src}-{dst}')
        d.path(points,'#F6F5EA',4.4)
        d.path(points,RULES_COLOR,1.9,RULES_DASH)
        d.end()
    d.end()


def stations(d):
    d.group('Game stations')
    for id,(x,y,w,h,k,j) in sorted(CARDS.items(),key=lambda item:(item[1][4],item[1][5],item[1][1],item[1][0])):
        d.group(f'game-{id}')
        strong = id in KEY_GAMES
        lane_color = LANES[k][3]
        station_box(d,x,y,w,h,k,medium=id in MEDIA_SOURCES,highlighted=strong,featured=id in TRACE_GAMES)
        name = SHORT_TITLES.get(id,GAMES[id][1])
        fs = 22 if id in TRACE_GAMES else 17.7 if strong else 16.8
        if id in {'cozy','endeavor_deep','slay'}:
            fs = 12.5 if id == 'slay' else 14.5
        for sz in [fs,16,15.4,14.5,13.8,13.2,12.5]:
            lines = wrap(name,'strong',sz,w-18)
            if len(lines)<=2 and all(width(s,'strong',sz)<=w-18 for s in lines):
                fs=sz
                break
        assert len(lines)<=2 and all(width(s,'strong',fs)<=w-18 for s in lines), (id, lines, w)
        date=stamp(id)
        d.text(x+9,y+11,date,'strong',10,lane_color)
        story = STORY.get(id)
        if story:
            assert width(date,'strong',10)+37<=w, (id,date,story)
            d.rect(x+w-33,y+2,29,14,NAVY,None,0,3)
            d.text(x+w-18.5,y+12,f'P{story}','strong',10.2,'#FFFFFF','center',f'#p{story}')
        d.pdf.bookmarkPage(f'game-{id}',fit='XYZ',left=max(0,x-32),top=H-y+30,zoom=1)
        if id in JUMPS:
            flat = name.replace('\n',' ')
            fs = min(fs, (w-18)*fs/width(flat,'strong',fs))
            d.text(x+9,y+(27 if id in TRACE_GAMES else 24),flat,'strong',fs,INK)
            offset = x+9
            for label,target,kind in sorted(JUMPS[id]):
                if id == 'taketime':
                    label = label.replace(' from ', ' ')
                if id in {'gloom','dnd'}:
                    label = label.replace(' from ', ' ').replace(' to ', ' ')
                size = (13.1 if id in TRACE_STATIONS else 10.5) if len(JUMPS[id])==1 else 9.1
                dash = {'Influence':[3,2], 'Title or license':[1,2]}.get(kind)
                if kind == 'Title or license':
                    d.path([(offset+7,y+34),(offset+9,y+32),(offset+11,y+34),(offset+9,y+36)],
                           NAVY,1,fill=WHITE,close=True)
                d.path([(offset,y+34),(offset+9,y+34)],NAVY,2 if id in TRACE_STATIONS else 1.5,dash)
                inset = 14 if kind == 'Title or license' else 11
                d.text(offset+inset,y+(38 if id in TRACE_STATIONS else 37),label,'strong',size,NAVY,href=f'#game-{target}')
                offset += inset+5 + width(label,'strong',size)
            assert offset-9<=x+w, (id, offset, x+w, JUMPS[id])
        elif id in COMPARE_TAGS:
            other, alias = COMPARE_TAGS[id]
            flat = name.replace('\n',' ')
            title_size = min(fs, fs*(w-18)/width(flat,'strong',fs))
            assert title_size >= 11.5, (id, title_size)
            d.text(x+9,y+25,flat,'strong',title_size,INK)
            label = f'≈ {alias}'
            label_size = min(12.5,12.5*(w-18)/width(label,'strong',12.5))
            assert label_size >= 10.4, (id, label_size)
            href = f'#game-{other}' if other in CARDS else GAMES[other][-1].split()[0]
            if ' · P' in alias:
                href = '#p'+alias.rsplit(' · P',1)[1]
            d.text(x+9,y+37,label,'strong',label_size,RULES_COLOR,href=href)
        elif id in {'flip','vantage','whitecastle'}:
            source_hint = {
                'flip': ('From stud poker · P9', TEAL),
                'vantage': ('From The 7th Continent · P4', TEAL),
                'whitecastle': ('From a shared dice brief · P6', TEAL),
            }
            label, color = source_hint[id]
            size = min(10.5,10.5*(w-18)/width(label,'body',10.5))
            assert len(lines)==1 and size >= 9.2, (id, lines, size)
            d.text(x+9,y+25,lines[0],'strong',fs,INK)
            d.text(x+9,y+37,label,'body',size,color,href=f'#p{story}')
        elif len(lines)==2:
            for i,line in enumerate(lines):
                d.text(x+9,y+23+13*i,line,'strong',fs,INK)
        else:
            d.text(x+9,y+26,lines[0],'strong',fs,INK)
            note = f'Also: {CROSS_LANES[id]}' if id in CROSS_LANES else NOTE.get(id)
            if id in CROSS_LANES:
                size = min(11.6, 11.6*(w-19)/width(note,'strong',11.6))
                d.text(x+9,y+37,note,'strong',size,INK)
            elif note and width(note,'body',10) < w-18:
                d.text(x+9,y+37,note,'body',10,MUTED)
        if id == 'ungame':
            d.dot(x+w-11,y+29,4.2,WHITE,RUST,1.4)
        d.end()
    d.end()


def margin_notes(d):
    d.group('Context and later editions')
    for id, label, details in [
        ('catan','Earlier: Teuber’s prototype','Shared origin with Entdecker'),
    ]:
        x,y,w,h,_,_=CARDS[id]
        d.text(x+3,y+h+17,label,'strong',11.8,TEAL)
        d.paragraph(x+3,y+h+33,details,w-8,11.3,13.5)

    for src, dst, label in [('yahtzee','kingtokyo','Garfield reworked the dice rerolls for direct interaction'), ('flamme','heat','Card-driven racing'), ('root','arcs','Modified Root map for the action prototype'),
                            ('werewolf','blood','Hidden teams and day–night votes')]:
        sx,sy,sw,sh,*_=CARDS[src]
        tx,*_=CARDS[dst]
        x=(sx+sw+tx)/2
        d.text(x,sy+sh/2+(19 if src=='yahtzee' else -11),label,'body',13.5,TEAL,'center')

    d.text(1720,1033,'Revised edition','strong',15,TEAL,'center')
    d.text(1720,1072,'Standalone sequel','strong',15,TEAL,'center')
    d.text(1741,973,'Card-driven duels','strong',13.5,TEAL,'center')
    d.text(915,1164,'Helped popularize German-style games','body',12,TEAL)

    x,y,w,h=3080,991,303,78
    d.rect(x,y,w,h,'#E7EEE7','#B9CDBE',1.1,8)
    d.text(x+16,y+27,'Steam Power','strong',20,INK)
    d.text(x+16,y+43,'2025 retail editions','strong',12,TEAL)
    d.paragraph(x+16,y+59,'From Age of Steam, Brass and an earlier Via Nebula concept.', w-30,13,14)
    d.rect(x+w-45,y+8,33,18,NAVY,None,0,4)
    d.text(x+w-28,y+21,'P2','strong',11,'#FFFFFF','center','#p2')
    d.end()


MEDIA_FILL = '#E5E9EF'
RULES_COLOR = '#80551F'
RULES_DASH = [5, 4]
PRESUMED_COLOR = '#793C78'
PANEL_COLOR = {1:2, 2:5, 3:7, 4:8, 5:3, 6:6, 7:4, 8:1, 9:0}


def comparison(d, start, end):
    d.path([start, end], RULES_COLOR, 1.8, RULES_DASH)


def edge_source(d, start, end, href):
    x1,y1 = start
    x2,y2 = end
    top,bottom = min(y1,y2)-3,max(y1,y2)+3
    d.pdf.linkURL(href,(x1,H-bottom,x2,H-top),relative=0,thickness=0)
    d.svg.append(f'<a xlink:href="{escape(href, quote=True)}"><rect x="{x1}" y="{top}" width="{x2-x1}" height="{bottom-top}" fill="transparent"/></a>')


def panel_edge(d, panel_id, start, end, source, target):
    kind = REL.get((source, target), ('', ''))[0]
    if kind not in {'Adaptation', 'Influence', 'Title or license', 'Rules parallel', 'Presumed influence'}:
        return
    d.group(f'panel-edge/{panel_id}/{source}/{target}')
    if kind == 'Rules parallel':
        comparison(d, start, end)
    else:
        d.arrow([start, end], kind, PRESUMED_COLOR if kind=='Presumed influence' else TEAL, 1.65, 5.5)
    edge_source(d,start,end,REL_SOURCES[source,target])
    d.end()


def draw_strand(d, panel_id, x, y, stride, strand, games, note, shade):
    d.line(x+17,y,x+1081,y,'#DDDCCF',.8)
    tag_width = 158
    max_width = 474
    gap = 25
    cols = []
    for column in games:
        labels = column if isinstance(column,list) else [column]
        items = []
        for label in labels:
            id, _, name = label.partition(':')
            assert id in GAMES, id
            items.append((id, name or SHORT_TITLES.get(id,GAMES[id][1]).replace('\n',' ')))
        cols.append(items)
    widths = [max(width(name,'strong',14) for _,name in col)+12 for col in cols]
    avail = max_width - gap*(len(cols)-1)
    scale = min(1,avail/sum(widths))
    size = 14*scale
    widths = [w*scale for w in widths]
    d.text(x+17,y+stride/2+3.5,strand,'strong',10.6,MUTED)
    left = x+tag_width
    drawn = []
    for col, w in zip(cols,widths):
        station = []
        for i,(id,name) in enumerate(col):
            chip_h = min(14, stride/2-1) if len(col)>1 else 14
            center = y+stride/2 if len(col)==1 else y+stride*(.25+i*.5)
            chip_type = min(size, chip_h-1) if len(col)>1 else size
            if id in MEDIA_SOURCES:
                d.rect(left,center-chip_h/2,w,chip_h,MEDIA_FILL,NAVY,.75,3,[3,2])
            else:
                d.rect(left,center-chip_h/2,w,chip_h,shade,None,0,3)
            href = f'#game-{id}' if id in CARDS else GAMES[id][-1].split()[0]
            d.text(left+5,center+chip_type*.34,name,'strong',chip_type,INK,href=href)
            station.append((id,left,center,w))
        drawn.append(station)
        left += w+gap
    for first, second in zip(drawn,drawn[1:]):
        for i,(origin,ax,ay,aw) in enumerate(first):
            for target,bx,by,_ in second:
                by += (i-(len(first)-1)/2)*7
                panel_edge(d,panel_id,(ax+aw+1,ay),(bx-2,by),origin,target)
    assert width(strand,'strong',10.6) < tag_width-20, strand
    note_size = min(12.4, stride*.54)
    lines = wrap(note,'body',note_size,438)
    assert len(lines)<=2, (strand, lines)
    leading = note_size*.86
    center = y+stride/2+note_size*.27
    for i,line in enumerate(lines):
        baseline = center+leading*(i-(len(lines)-1)/2)
        d.text(x+645,baseline,line,'body',note_size,INK)


def genre_panels(d):
    d.group('Genre close-ups')
    d.text(55,1551,'Follow a branch','headline',23,INK)
    d.text(245,1550,'Match the blue tab to its close-up. In the PDF, click names to return to the map or browse an earlier source. Click panel lines for evidence.', 'body',15,NAVY)
    d.text(2231,1550,'Close-up boxes use their panel color and the same link key.', 'body',15,MUTED)
    for i,(name,subtitle,rows) in enumerate(GENRE_PANELS):
        no = i+1
        x = 54+(i%3)*1120
        y = 1563+(i//3)*209
        panel_id = f'p{no}'
        d.pdf.bookmarkPage(panel_id,fit='XYZ',left=x-12,top=H-y+14,zoom=1)
        d.group(panel_id)
        lane = LANES[PANEL_COLOR[no]]
        d.rect(x,y,1106,204,WHITE,LINE,1.1,9)
        d.rect(x+1,y+1,1104,4,lane[3],None,0,2)
        d.rect(x+17,y+12,35,22,NAVY,None,0,4)
        d.text(x+34.5,y+28,f'P{no}','strong',13,WHITE,'center')
        d.text(x+62,y+32,name,'headline',24,INK)
        d.text(x+1083,y+30,subtitle,'body',14,MUTED,'right')
        stride = 156 / len(rows)
        for j,(strand,games,note) in enumerate(rows):
            draw_strand(d,panel_id,x,y+44+j*stride,stride,strand,games,note,lane[4])
        d.end()
    d.end()


def legend(d):
    d.group('Legend and sources')
    d.line(54,2190,3400,2190,INK,1.5)
    y=2217
    d.text(55,y,'FROM SCREEN TO TABLE', 'strong',15,NAVY)
    for x,(origin,target,title) in zip((330,1700),DIGITAL_FOOTER):
        d.group(f'footer-edge/{origin}/{target}')
        video_label = f'{title} (video game)'
        w = width(video_label,'strong',14) + 18
        d.rect(x,y-16,w,21,MEDIA_FILL,NAVY,1,4,[4,3])
        d.text(x+9,y-1,video_label,'strong',14,INK,href=REL_SOURCES[origin,target])
        d.arrow([(x+w+9,y-5),(x+w+63,y-5)],REL[origin,target][0],TEAL)
        d.text(x+w+73,y,f'{title}: The Board Game','strong',16,INK,href=f'#game-{target}')
        d.end()
    y=2250
    d.dot(59,y-4,5,WHITE,RUST,1.5)
    d.text(73,y,'No documented onward link in this map','body',15,MUTED)
    d.text(540,y,'[a] Board Game Arena, 2025 play recap','body',17,TEAL,href='https://en.boardgamearena.com/news?id=1025')
    d.text(1640,y,'[b] BGG logged plays · 30 days to Nov 27, 2026','body',17,TEAL,href='https://bgmanual.com/lists/most-played-boardgames')
    d.text(3399,y,'Source register and poster notes','strong',16,TEAL,'right',href=f'{REPOSITORY_URL}/blob/main/docs/reconstruction.md')

    if PRINT_RELEASE_TAG:
        edition = f'Print edition {PRINT_RELEASE_TAG}'
        pdf_url = f'{REPOSITORY_URL}/releases/download/{PRINT_RELEASE_TAG}/{STEM}.pdf'
        label = 'Original PDF'
    else:
        edition = 'Working proof'
        pdf_url = f'{REPOSITORY_URL}/releases/latest/download/{STEM}.pdf'
        label = 'Latest published PDF'
    d.group('print-provenance')
    d.text(55,2278,edition,'strong',16,NAVY)
    x = 55 + width(edition,'strong',16) + 22
    d.text(x,2278,f'{label} · {pdf_url}','body',16,TEAL,href=pdf_url)
    d.end()
    d.end()


if __name__ == '__main__':
    art=Artwork()
    masthead(art)
    grid(art)
    network(art)
    stations(art)
    margin_notes(art)
    genre_panels(art)
    legend(art)
    art.finish()
