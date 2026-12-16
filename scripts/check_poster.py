"""Check source tables and the committed print files without rendering fonts."""
import csv
import re
from pathlib import Path
from xml.etree import ElementTree

from pypdf import PdfReader


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data'
ART = ROOT / 'poster'
STEM = 'board-games-through-time'
XLINK = '{http://www.w3.org/1999/xlink}href'


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def read_table(path):
    quoting = csv.QUOTE_NONE if path.parent == DATA else csv.QUOTE_MINIMAL
    with path.open(encoding='utf-8', newline='') as stream:
        rows = csv.reader(stream, delimiter='\t', quoting=quoting)
        header = next(rows, [])
        require(header and all(header) and len(header) == len(set(header)),
                f'{path.name}: invalid or missing header')
        result = []
        for row in rows:
            require(len(row) == len(header), f'{path.name}:{rows.line_num}: expected {len(header)} fields')
            result.append(dict(zip(header, row)))
    return result


def index(rows, fields, label):
    keys = [tuple(row[field] for field in fields) for row in rows]
    require(all(all(key) for key in keys), f'{label}: missing identifier')
    require(len(keys) == len(set(keys)), f'{label}: duplicate identifier')
    return set(keys)


def check_data():
    tables = {path.name: read_table(path) for path in sorted(DATA.glob('*.tsv'))}
    reference = {path.name: read_table(path) for path in sorted((DATA / 'reference').glob('*.tsv'))}
    roster_batches = ('games', 'modern-games', 'review-games', 'present-games',
                      'revision-games', 'euro-games', 'genre-games')
    roster = {}
    for batch in roster_batches:
        name = f'{batch}.tsv'
        rows = tables[name]
        index(rows, ('id',), name)
        roster.update((row['id'], row) for row in rows)
    games = set(roster)
    require(games, 'No roster game IDs')
    published_roster = reference['game-roster.tsv']
    require(index(published_roster, ('id',), 'Game roster') == {(game,) for game in games},
            'Published game-roster IDs differ from the source roster')
    for row in published_roster:
        game = row['id']
        require(all(row.get(field) == value for field, value in roster[game].items()),
                f'{game}: published roster differs from the authoritative game row')
    require(index(reference['game-lineage.tsv'], ('id',), 'Game lineage') == {(game,) for game in games},
            'Published game-lineage IDs differ from the source roster')

    for name, rows in (*tables.items(), *reference.items()):
        for row in rows:
            ids = [value for field, value in row.items()
                   if value and field in ('id', 'first_id', 'second_id', 'source_id', 'target_id')]
            for field in ('game_ids', 'display_game_ids'):
                if row.get(field):
                    ids.extend(row[field].split(','))
            require(set(ids) <= games, f'{name}: unknown game IDs {sorted(set(ids) - games)}')

    pair = ('source_id', 'target_id')
    comparisons = index(tables['map-comparisons.tsv'], ('first_id', 'second_id'), 'Comparisons')
    comparison_displays = index(tables['map-comparison-display.tsv'], ('first_id', 'second_id'),
                                'Comparison placements')
    require(comparisons == comparison_displays, 'Every rules comparison needs one placement record')
    editorial_pairs = comparisons.copy()
    for name, rows in tables.items():
        if name == 'relationships.tsv' or name.endswith('-relationships.tsv'):
            editorial_pairs.update(index(rows, pair, name))
    require(index(reference['relationships.tsv'], pair, 'Relationship register') == editorial_pairs,
            'Published relationship pairs differ from the source tables')

    source_routes = tables['poster-connectors.tsv']
    published_routes = reference['map-routes.tsv']
    require(index(source_routes, pair, 'Source routes') == index(published_routes, pair, 'Published routes'),
            'Published route pairs differ from the source route table')
    require({(r['source_id'], r['target_id'], r['style']) for r in source_routes} ==
            {(r['source_id'], r['target_id'], r['placement']) for r in published_routes},
            'Published route placements differ from the source route table')
    stations = {game for game, in index(reference['map-stations.tsv'], ('id',), 'Published stations')}
    require(all(a in stations and b in stations and a != b
                for a, b in index(published_routes, pair, 'Route endpoints')),
            'A published route is missing a distinct station endpoint')
    # Archived entries can preserve evidence in the register, but cannot reappear on the poster.
    panel_games = {
        game.split(':', 1)[0]
        for row in reference['close-up-rows.tsv']
        for column in row['sequence'].split(' → ')
        for game in column.split(', ')
    }
    review = tables['adjacent-format-review.tsv']
    index(review, ('id',), 'Adjacent-format review')
    for row in review:
        game, decision = row['id'], row['disposition']
        endpoints = set(filter(None, row['board_game_ids'].split(',')))
        require(row['rationale'] and row['sources'], f'{game}: missing rationale or source')
        require(decision in {'Archive', 'Lineage', 'Board format'},
                f'{game}: invalid adjacent-format decision')
        require((decision == 'Lineage') == bool(endpoints) and endpoints <= games - {game},
                f'{game}: invalid board-game endpoint list')
        if decision == 'Archive':
            require(game not in stations | panel_games, f'{game}: archived title appears on the poster')
    return stations, published_routes


def check_artwork(stations, routes):
    svg = ElementTree.parse(ART / f'{STEM}.svg').getroot()
    require(svg.attrib.get('viewBox') == '0 0 3456 2304'
            and svg.attrib.get('width') == '48in' and svg.attrib.get('height') == '32in',
            'SVG dimensions differ from the 48 × 32 inch print specification')
    groups = {node.attrib['id']: node for node in svg.iter() if 'id' in node.attrib}
    require({key[5:] for key in groups if key.startswith('game-')} == stations,
            'SVG station IDs differ from the station manifest')
    require({key for key in groups if key.startswith('edge-')} ==
            {f"edge-{row['source_id']}-{row['target_id']}" for row in routes if row['placement'] == 'Arrow'},
            'Direct arrows in the SVG differ from the route manifest')
    for row in routes:
        if row['placement'] == 'Arrow':
            continue
        a, b = row['source_id'], row['target_id']
        for origin, target in ((a, b), (b, a)):
            require(any(node.get(XLINK) == f'#game-{target}' for node in groups[f'game-{origin}'].iter()),
                    f'Missing continuation link {origin} → {target}')

    pdf = PdfReader(ART / f'{STEM}.pdf')
    require(len(pdf.pages) == 1 and tuple(pdf.pages[0].mediabox) == (0, 0, 3456, 2304),
            'PDF must be one 48 × 32 inch page')
    page = pdf.pages[0]
    annotations = page.get('/Annots', [])
    require(annotations, 'The PDF is missing its navigation and source annotations')

    require({'version-label', 'print-provenance'} <= groups.keys(),
            'The SVG is missing the version near the title or in the footer')
    version = groups['version-label'][0].text
    footer = groups['print-provenance']
    require(footer[0].text == version and page.extract_text().count(version) == 2,
            'The poster title and footer must show the same version in the PDF and SVG')
    tag_pattern = r'print-\d{4}-\d{2}-\d{2}(?:-r\d+)?'
    tagged = re.fullmatch(rf'Print edition ({tag_pattern})', version)
    proof = re.fullmatch(rf'Working proof [a-f0-9]{{12}}(?: · Based on ({tag_pattern}))?', version)
    require(tagged or proof, 'The poster needs a print tag or a working-proof code')
    base_tag = (tagged or proof)[1]
    release_path = f'download/{base_tag}' if base_tag else 'latest/download'
    link = footer[1].get(XLINK)
    require(link and link.endswith(f'/releases/{release_path}/{STEM}.pdf'),
            'The SVG footer must link to the corresponding print download')
    require(any(annot.get_object().get('/A', {}).get('/URI') == link for annot in annotations),
            'The PDF footer must link to the same print download as the SVG')


if __name__ == '__main__':
    station_ids, map_routes = check_data()
    check_artwork(station_ids, map_routes)
    print(f'Checked source and reference TSVs, {len(station_ids)} stations, '
          f'{len(map_routes)} routes and the 48 × 32 inch PDF and SVG.')
