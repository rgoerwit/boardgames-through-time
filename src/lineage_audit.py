"""Compare the roster and registered inputs with the current vector artwork."""

from collections import Counter, defaultdict
from pathlib import Path
import json
from xml.etree import ElementTree as ET

import poster as p

DEPENDENCY_TYPES = {'Adaptation', 'Influence', 'Title or license'}

# Play families for records outside the modern guide. Formats named in the
# roster stand on their own when they are not board or card games.
LANE_FAMILIES = {
    'Abstract': 'Spatial tactics & pattern puzzles',
    'Words & party': 'Party clues & social play',
    'Race & family': 'Racing, betting & push-your-luck',
    'Trade & networks': 'Trade, routes & shared infrastructure',
    'Conflict': 'Asymmetric conflict & map control',
    'Co-op & campaign': 'Cooperative crisis, puzzles & campaigns',
    'Cards & combinations': 'Card duels & drafting',
    'Engine & actions': 'Tableau & economic engines',
    'Hidden roles': 'Hidden roles & bluffing',
}
OTHER_FAMILIES = {
    'Spatial tactics & pattern puzzles': 'chess othello connect4 entdecker tigris carcassonne welcome yellowyangtze huang',
    'Trick-taking & short card games': 'hearts holdem familiar hameln sixnimmt sticheln tricktaking returnking tichu',
    'Traditional set collection': 'mahjong',
    'Racing, betting & push-your-luck': ('pachisi snakes checkered stern mensch wiggily chinese sorry chutes candy '
                                      'life magicath magicathorig yahtzee cantstop nightmare atmosapp tokyoduel studvariant camelup'),
    'Trade, routes & shared infrastructure': ('pit landlord folkmonopoly monopoly acquire 1829 1830 catanproto catan '
                                             'lr aos ttr ttreurope rrt brass rotw masterpiece via steampower powergrid '
                                             'funkenschlag shikoku1889 rail1846 chesapeake'),
    'Deduction & logic': 'ships clue battleship scotland sherlock',
    'Party clues & social play': 'scrabble twister trivial pictionary cranium dixit ungame telestrations weareword timeline apples',
    'Asymmetric conflict & map control': ('tactics conquete stratego risk diplomacy cosmic dune elgrande war1977 '
                                         'people hannibal twilight epicduels labyrinth andean tannhauser ti1 blitz war2004 '
                                         'chainmail crescentmoon wizwar treshamciv advancedciv megaciv megaempireswest'),
    'Scenario tactics & sector orders': 'battlecry memoir44',
    'Tabletop role-playing (adjacent format)': 'dnd daggerheart dnd5e pathfinder callcthulhu',
    'Video game (adjacent format)': 'pcrail dorfpc slaypc colossus',
    'Card duels & drafting': 'magic netrunner nullsignal poketcg opcg lorcana unlimited riftbound fairytale',
    'Cooperative crisis, puzzles & campaigns': ('descent pandemic mice knizialotr fallrome lotrlcg seventh '
                                                 'arkham1987 arkham2005 eldritch drakborgen dungeonquest '
                                                 'heroquest doom2004 mansions2011 mansions2016'),
    'Deckbuilding & bag building': ('dominion spiritwarriors2 coreworlds imperiumclassics imperiumlegends '
                                   'imperiumhorizons captainschair'),
    'Worker placement & hybrid strategy': 'caylus agricola orleans orleansstories',
    'Tableau & economic engines': 'racegalaxy civnewdawn endeavor endeavor_sail puertorico sanjuan antike redcathedral',
    'Hidden roles & bluffing': 'mafia werewolf resistance battlestar unfathomable hoax',
    'Actual play (adjacent format)': 'critshow',
}
# One best-fit home plus a stated, play-based justification for supported
# second homes on a map that uses coarser categories.
PREFERRED_LANE = {
    'Tableau & economic engines': 'Engine & actions',
    'Worker placement & hybrid strategy': 'Engine & actions',
    'Deckbuilding & bag building': 'Cards & combinations',
    'Roll-and-write & flip-and-write': 'Abstract',
    'Deduction & logic': 'Words & party',
    'Traditional set collection': 'Words & party',
    'Trick-taking & short card games': 'Words & party',
    **{family: lane for lane,family in LANE_FAMILIES.items()
       if family not in {'Tableau & economic engines'}},
}
SECOND_HOME = {
    'Cards & combinations': {
        'splendor': 'Shared market and permanent discounts',
        'wingspan': 'Bird cards drive the engine', 'wyrmspan': 'Dragon cards drive the engine',
        'finspan': 'Fish cards drive the engine', 'wingspocket': 'Cards-only version',
        'forest': 'Multi-use card tableau', 'dartmoor': 'Multi-use card tableau',
        'smoky': 'Multi-use card tableau', 'castlecombo': 'Draft a spatial card tableau',
        'faraway': 'Draft cards into a reverse-scoring tableau',
        'rollgalaxy': 'Dice-driven offshoot of the Race tableau',
        'racegalaxy': 'Multi-use card tableau',
        'duneimp': 'Agent placement uses the cards in the deck',
        'uprising': 'Agent placement uses the cards in the deck',
        'arnak': 'Travel icons on cards unlock action spaces',
    },
    'Co-op & campaign': {
        'crew': 'Cooperative trick-taking missions', 'crewdeep': 'Cooperative trick-taking missions',
        'fellowtrick': 'Cooperative trick-taking chapters', 'twotowers': 'Cooperative trick-taking chapters',
        'gang': 'Cooperative inference using poker hands', 'colossus': 'Video-game input to Leviathan Wilds',
        'dnd': 'RPG input to tactical campaigns',
        'chainmail': 'Wargame source for the RPG branch', 'sherlock': 'Shared investigation across a case book',
    },
    'Conflict': {
        'toy': 'Tactical tiles directly contest territory', 'android': 'Asymmetric attacker–defender duel',
        'tagteam': 'Programmed cards resolve a character fight',
    },
    'Words & party': {
        'mysterium': 'Interpret visual clues together', 'agentavenue': 'Short bluffing and deduction duel',
    },
    'Engine & actions': {'gwt': 'Improving the cattle deck drives an economic route game'},
    'Race & family': {'kittens': 'Risk-management card game in the risk lane'},
}
# Importance reflects the documented contribution to the target. Use a stable
# scan order for joint credits that do not establish separate weights.
ORDERS = {
    'diplomacy': 'chess hearts', 'aos': 'lr 1829', 'rrt': 'aos pcrail',
    'cranium': 'scrabble pictionary', 'panlegacy': 'pandemic risklegacy',
    'gloom': 'dnd descent mice', 'wingspan': 'racegalaxy terraform',
    'fate': 'pandemic fallrome war1977', 'fellowtrick': 'familiar hameln',
    'root': 'coin vast', 'twilight': 'people hannibal',
    'steampower': 'via aos brass',
    'ascension': 'dominion magic', 'sushigo': 'fairytale kingdom', 'slaypc': 'dominion ascension',
    'secrethitler': 'werewolf avalon', 'unmatched': 'epicduels tannhauser',
    'leviathan': 'colossus gloom marvelchamp pandemic', 'everdell': 'agricola racegalaxy',
    'dominion': 'spiritwarriors2 magic', 'arcs':'sticheln root oath', 'marvelchamp':'lotrlcg arkham',
}
CO_CREDITS = {
    'cranium': 'Two co-credited prompt-game inputs',
    'slaypc': 'Two cited physical deckbuilders',
    'gloom': 'Three jointly named tabletop inspirations',
    'fellowtrick': 'Two jointly named trick-taking games',
    'twilight': 'Two jointly named foundations for the card system',
    'sushigo': 'Two jointly named pass-drafting references',
    'secrethitler': 'Two named hidden-role precedents',
    'arcs': 'One prototype using a modified map and borrowed cards',
}
# Every prose entry is checked against the rendered SVG, since a note may
# disappear when a card wraps. Panel drawings are read from the real graph.
CAPTIONS = {
    ('ti1','ti4'): ('game-ti4','Series began in 1997','Map caption'),
    ('dorfpc','dorftable'): ('game-dorftable','From Dorfromantik (PC)','Map caption + footer'),
    ('slaypc','slay'): ('game-slay','From PC original','Map caption + footer'),
    ('catanproto','catan'): ('Context and later editions','Earlier: Teuber’s prototype','Map caption'),
    ('via','steampower'): ('Context and later editions','Via Nebula','Map caption'),
    ('aos','steampower'): ('Context and later editions','From Age of Steam, Brass','Map caption'),
    ('brass','steampower'): ('Context and later editions','From Age of Steam, Brass','Map caption'),
    ('wingspan','finspan'): ('game-finspan','Inspired by Wingspan','Map caption'),
    ('endeavor_sail','endeavor_deep'): ('game-endeavor_deep','Reworks Age of Sail','Map caption'),
    ('dnd','gloom'): ('p4','D&D and Mice and Mystics also inspired Gloomhaven.','P4 caption'),
    ('mice','gloom'): ('p4','D&D and Mice and Mystics also inspired Gloomhaven.','P4 caption'),
    ('ships','battleship'): ('game-battleship','From paper grids','Map caption'),
    ('lr','aos'): ('p2','Lancashire Railways shaped Age of Steam','P2 caption'),
    ('1829','aos'): ('p2','18xx track laying and Lancashire Railways shaped Age of Steam','P2 caption'),
    ('conquete','risk'): ('p7','Risk began as La Conquête du Monde','P7 caption'),
    ('funkenschlag','powergrid'): ('p2','Power Grid reworks the original Funkenschlag','P2 caption'),
    ('puertorico','sanjuan'): ('p6','Puerto Rico led to San Juan','P6 caption'),
}


def panel_slots(groups):
    offsets = defaultdict(set)
    for key in groups:
        if key.startswith('panel-edge/'):
            _,panel,source,target = key.split('/')
            if p.REL[source,target][0] in DEPENDENCY_TYPES:
                offsets[source,target].add(int(panel[1:]))
    return offsets


def audit():
    modern = {id:family for id,family,*_ in p.records('modern-guide.tsv')}
    overrides = {id:family for family,ids in OTHER_FAMILIES.items() for id in ids.split()}
    assert set(overrides) == p.GAMES.keys() - modern.keys()
    incoming = defaultdict(list)
    presumed = defaultdict(list)
    for source, target, kind, label, *_ in p.REL_RECORDS:
        if kind in DEPENDENCY_TYPES:
            incoming[target].append((source,kind,label))
        elif kind == 'Presumed influence':
            presumed[target].append((source,label))
    for target, inputs in incoming.items():
        if len(inputs)>1:
            order = ORDERS[target].split()
            assert sorted(order)==sorted(source for source,*_ in inputs), (target,order,inputs)
            inputs.sort(key=lambda item: order.index(item[0]))
    assert set(ORDERS) == {id for id,inputs in incoming.items() if len(inputs)>1}
    drawing = ET.parse(p.OUTPUT / f'{p.STEM}.svg')
    groups = {node.attrib['id']:node for node in drawing.iter() if 'id' in node.attrib}
    assert {key[5:] for key in groups if key.startswith('game-')} == set(p.CARDS)
    captions = {}
    for pair, (group, quote, where) in CAPTIONS.items():
        text = ' '.join(node.text or '' for node in groups[group].iter() if node.tag.endswith('}text'))
        if quote in text:
            captions[pair] = where
    panel_edges = panel_slots(groups)
    main = {(a,b):style for a,b,style in p.records('poster-connectors.tsv')}
    for (a,b),style in main.items():
        if style == 'Arrow':
            assert f'edge-{a}-{b}' in groups
        else:
            for frm,to in [(a,b),(b,a)]:
                assert any(node.attrib.get('{http://www.w3.org/1999/xlink}href') == f'#game-{to}'
                           for node in groups[f'game-{frm}'].iter())
    drawn_panel_pairs = {(a,b) for key in groups if key.startswith('panel-edge/')
                        for _,_,a,b in [key.split('/')]}
    footer_pairs = {(a,b) for a,b,_ in p.DIGITAL_FOOTER}
    assert all(f'footer-edge/{a}/{b}' in groups for a,b in footer_pairs)
    full_map_kinds = {p.REL[pair][0] for pair,mode in main.items() if mode == 'Arrow'}
    if p.COMPARE_PATHS or p.COMPARE_TAGS:
        full_map_kinds.add('Rules parallel')
    panel_kinds = {p.REL[pair][0] for pair in drawn_panel_pairs}
    letter_kinds = {p.REL[pair][0] for pair,mode in main.items() if mode != 'Arrow'}
    footer_kinds = {p.REL[pair][0] for pair in footer_pairs}
    drawn_kinds = full_map_kinds | panel_kinds | letter_kinds | footer_kinds
    assert {key.removeprefix('key-edge/') for key in groups if key.startswith('key-edge/')} == drawn_kinds
    for kind,_,scope in p.RELATIONSHIP_KEY:
        if scope == 'Main map + panels':
            assert kind in full_map_kinds and kind in panel_kinds, kind
        elif scope == 'Panels + letter Y':
            assert kind in panel_kinds and kind not in full_map_kinds
            assert [mode for pair,mode in main.items() if p.REL[pair][0] == kind] == ['Continuation Y']
    drawn_pairs = set(main) | drawn_panel_pairs | footer_pairs
    for video in p.MEDIA_SOURCES:
        assert any(video in (a,b) and p.REL[a,b][0] in {'Adaptation','Influence'}
                   and (b if video == a else a) not in p.MEDIA_SOURCES
                   for a,b in drawn_pairs), video
    main_endpoints = {id for pair in main for id in pair}
    reviewed = {id for id in p.CARDS if p.year(id) >= 2010 and id not in main_endpoints}
    covered = set(p.COMPARE_NOTES) | set(p.ISOLATE_SOURCES)
    reduced = {}
    for a,b,_,_,mode,_ in p.COMPARE_ROWS:
        printed = p.COMPARE_DISPLAY[a,b]
        for id,other in ((a,b),(b,a)):
            if id not in reviewed or id in covered:
                continue
            if mode == 'Register':
                reduced[id] = ('Relationships', f'{p.GAMES[other][1]} comparison in register')
            elif mode == 'Named' and printed:
                reduced[id] = ('Partner card', f'≈ appears on {p.GAMES[other][1]}')
    assert reviewed == covered | reduced.keys(), (reviewed - covered - reduced.keys(), covered - reviewed)
    for id,(other,alias) in p.COMPARE_TAGS.items():
        group = groups[f'game-{id}']
        assert any(node.text == f'≈ {alias}' for node in group.iter()), (id, alias)
        assert any(node.tag.endswith('}a') for node in group.iter()), id
    for src,dst in p.COMPARE_PATHS:
        assert f'comparison-{src}-{dst}' in groups
    for id,(slot,_) in p.ISOLATE_SOURCES.items():
        if slot.startswith('P'):
            assert any(node.text == slot for node in groups[f'game-{id}'].iter()), (id, slot)
        else:
            assert any(target == id and where.startswith('Map caption') for (_,target),where in captions.items()), id
    rows, summary = [], Counter()
    summary['Recent stations reviewed for isolates'] = len(reviewed)
    summary['Recent stations with map rules parallels'] = len(p.COMPARE_NOTES)
    summary['Recent stations with source handoff'] = len(p.ISOLATE_SOURCES)
    summary['Recent stations with comparison on partner or in register'] = len(reduced)
    for id,row in p.GAMES.items():
        _,title,edition,era,role,*_ = row
        family = modern[id] if id in modern else overrides[id]
        category_source = 'Modern game guide' if id in modern else 'Roster mechanics reviewed'
        role = p.ROLES.get(id,role)
        has_card = id in p.CARDS
        lane_key = p.LANES[p.CARDS[id][-2]][0] if has_card else None
        lane = p.LANES[p.CARDS[id][-2]][1] if has_card else None
        fit, reason = 'Outside main map', None
        if lane_key:
            if lane_key == PREFERRED_LANE.get(family):
                fit = 'Fits lane'
            elif id in SECOND_HOME.get(lane_key,{}):
                fit = 'Fits secondary lane'
                reason = SECOND_HOME[lane_key][id]
            else:
                fit = 'Review lane'
                reason = f'Primary family usually uses {PREFERRED_LANE.get(family, "adjacent format")}'
            summary[fit] += 1
        parts = []
        for source,kind,label in incoming[id]:
            pair = (source,id)
            on_map = main.get(pair)
            closeups = sorted(panel_edges.get(pair, ()))
            caption = captions.get(pair)
            if on_map:
                where = 'Map arrow' if on_map == 'Arrow' else 'Map letter '+on_map[-1]
            elif caption and caption.startswith('Map'):
                where = caption
            elif closeups:
                where = ' / '.join(f'P{number} drawing' for number in closeups)
            elif caption:
                where = caption
            else:
                where = 'Register only'
            parts.append((source,kind,label,where))
        if not has_card:
            verdict = 'Outside main map'
        elif not parts:
            verdict = 'No registered predecessor'
        elif parts[0][-1].startswith('Map'):
            verdict = 'Rank 1 on main map'
        elif parts[0][-1].startswith('P'):
            matched_panel = f'P{p.STORY[id]} ' if id in p.STORY else ''
            verdict = ('Rank 1 in close-up' if matched_panel and matched_panel in parts[0][-1]
                       else 'Rank 1 in close-up · tab mismatch')
        else:
            verdict = 'Rank 1 in register only'
        if has_card:
            summary[verdict] += 1
            summary['Registered inputs on map targets'] += len(parts)
            for *_,where in parts:
                summary['Map input'] += where.startswith('Map')
                summary['Panel input'] += where.startswith('P')
                summary['Register-only input'] += where == 'Register only'
        box_style = None
        if has_card:
            box_style = ('Video game · dashed outline' if id in p.MEDIA_SOURCES
                         else 'Tinted · selected starting point' if id in p.KEY_GAMES else 'Standard')
        rows.append(dict(id=id,title=title,boxStyle=box_style,category=family,categorySource=category_source,
                         edition=edition,era=era,role=role,lane=lane,fit=fit,reason=reason,inputs=parts,
                         verdict=verdict,rankNote=CO_CREDITS.get(id), tab=p.STORY.get(id),
                         alsoFits=p.CROSS_LANES.get(id), presumed=presumed[id],
                         compare=p.COMPARE_NOTES.get(id,[]), sourceHandoff=p.ISOLATE_SOURCES.get(id) or reduced.get(id)))
    assert all(id in p.CARDS for id in p.CROSS_LANES)
    for id, other_lane in p.CROSS_LANES.items():
        words = ' '.join(item.text or '' for item in groups[f'game-{id}'].iter() if item.tag.endswith('}text'))
        assert f'Also: {other_lane}' in words, (id, other_lane, words)
    return dict(rows=rows, summary=summary, laneLabels={lane: title for lane,title,*_ in p.LANES})


if __name__ == '__main__':
    result = audit()
    Path(p.OUTPUT/'lineage-audit.json').write_text(json.dumps(result,ensure_ascii=False))
    print(json.dumps(result['summary'],ensure_ascii=False,indent=2))
    for row in result['rows']:
        if row['fit']=='Review lane' or row['verdict']=='Rank 1 in register only':
            print(row['id'], row['category'], row['lane'], row['verdict'], row['inputs'], sep=' | ')
