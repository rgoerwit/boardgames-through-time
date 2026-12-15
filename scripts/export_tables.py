"""Export the reviewed poster data and verify the PDF and SVG."""
import csv
from collections import Counter
from pathlib import Path
import sys
import xml.etree.ElementTree as ET

from pypdf import PdfReader
from pypdfium2 import PdfDocument

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))

import poster
from lineage_audit import audit


def write_table(directory, name, header, rows):
    with (directory / f'{name}.tsv').open('w', encoding='utf-8', newline='') as output:
        writer = csv.writer(output, delimiter='\t', lineterminator='\n')
        writer.writerow(header)
        writer.writerows(rows)


def main():
    result = audit()
    games = result['rows']
    output = poster.OUTPUT / 'tables'
    output.mkdir(exist_ok=True)
    by_id = {row['id']: row for row in games}
    max_inputs = max(len(row['inputs']) for row in games)
    base_fields = ('id', 'edition', 'era', 'role', 'lane', 'alsoFits', 'fit', 'boxStyle',
                   'reason', 'tab', 'verdict', 'rankNote', 'categorySource')
    input_fields = ('id', 'game', 'type', 'contribution', 'placement')
    write_table(output, 'game-lineage', ('game', 'primary_play_family', *base_fields,
                *(f'input_{rank}_{field}' for rank in range(1, max_inputs + 1)
                  for field in input_fields)),
                ((row['title'], row['category'], *(row[key] for key in base_fields),
                  *(field for source, kind, note, where in row['inputs']
                    for field in (source, by_id[source]['title'], kind, note, where)),
                  *([''] * (max_inputs - len(row['inputs'])) * len(input_fields)))
                 for row in games))
    roster_fields = ('id', 'title', 'edition', 'era', 'roster_placement', 'roster_lane',
                     'play_style', 'mechanisms', 'evidence_code', 'audience_window',
                     'audience_scope', 'evidence_note', 'sources')
    write_table(output, 'game-roster',
                (*roster_fields, 'primary_play_family', 'poster_lane', 'secondary_lane', 'poster_role'),
                ((*record, row['category'], row['lane'], row['alsoFits'], row['role'])
                 for row in games for record in (poster.GAMES[row['id']],)))
    relationships = {(a, b): (kind, note, where, evidence, sources)
                     for a, b, kind, note, where, evidence, sources in poster.REL_RECORDS}
    placements = {(source, row['id']): where
                  for row in games for source, _, _, where in row['inputs']}
    for a, b, _, comparison, mode, reference in poster.COMPARE_ROWS:
        pair = (a, b)
        default_urls = (reference or poster.GAMES[a][-1].split()[0], poster.GAMES[b][-1].split()[0])
        original = relationships.get(pair)
        placement = {
            'Line': 'Main map · unheaded line',
            'Named': 'Main map · ≈ on ' + ' and '.join(
                by_id[game]['title'] for game in poster.COMPARE_DISPLAY[pair]),
            'Register': 'Register only',
        }[mode]
        if original and original[2].startswith('P'):
            placement += ' / ' + original[2].split()[0]
        evidence = f'{comparison} {original[3]}' if original else comparison
        sources = original[4] if original else ' '.join(dict.fromkeys(default_urls))
        relationships[pair] = ('Rules parallel', original[1] if original else 'Gameplay comparison',
                               placement, evidence, sources)
        placements[pair] = placement
    header = ('source_id', 'target_id', 'type', 'contribution', 'editorial_placement',
              'evidence_note', 'sources', 'source_title', 'target_title', 'verified_placement')
    write_table(output, 'relationships', header,
                ((a, b, *entry, by_id[a]['title'], by_id[b]['title'], placements.get((a,b), ''))
                 for (a, b), entry in relationships.items()))
    write_table(output, 'ranked-inputs',
                ('target_id', 'target_title', 'rank', 'source_id', 'source_title', 'type',
                 'contribution', 'verified_placement', 'sources'),
                ((row['id'], row['title'], rank, source, by_id[source]['title'], kind, note, where,
                  poster.REL_SOURCES[source, row['id']])
                 for row in games for rank, (source, kind, note, where) in enumerate(row['inputs'], 1)))
    counts = Counter(card[-1] for card in poster.CARDS.values())
    write_table(output, 'chronology', ('time_band','first_year','last_year','left_pt','right_pt','stations'),
                ((label, first, last, poster.BOUNDS[i], poster.BOUNDS[i + 1], counts[i])
                 for i, (first, last, label) in enumerate(poster.BANDS)))
    write_table(output, 'lanes', ('lane_id','printed_name','description','stripe','fill','closeup'),
                ((*lane, panel) for lane, panel in zip(poster.LANES, (9, 8, 1, 5, 7, 2, 6, 3, 4))))
    svg = ET.parse(poster.OUTPUT / f'{poster.STEM}.svg')
    groups = {node.attrib['id']: node for node in svg.iter() if 'id' in node.attrib}
    write_table(output, 'map-stations',
                ('id','game','printed_text','lane','band','x','y','width','height','panel','also_fits','box_style'),
                ((id, row['title'], ' / '.join(node.text or '' for node in groups[f'game-{id}'].iter()
                                                if node.tag.endswith('}text')),
                  row['lane'], poster.BANDS[band][2], x, y, w, h, row['tab'], row['alsoFits'], row['boxStyle'])
                 for id, (x,y,w,h,_,band) in sorted(poster.CARDS.items(), key=lambda item:
                                                   (item[1][4], item[1][1], item[1][0]))
                 for row in (by_id[id],)))
    write_table(output, 'map-routes', ('source_id','target_id','placement','type','contribution','first_source'),
                ((a,b,mode,*poster.REL[a,b],poster.REL_SOURCES[a,b])
                 for a,b,mode in poster.records('poster-connectors.tsv')))
    write_table(output, 'close-up-rows', ('panel','row','strand','sequence','caption'),
                ((f'P{number}', index, strand,
                  ' → '.join(', '.join(part) if isinstance(part,list) else part for part in sequence), note)
                 for number, (_,_,rows) in enumerate(poster.GENRE_PANELS, 1)
                 for index, (strand, sequence, note) in enumerate(rows, 1)))

    pdf_path = poster.OUTPUT / f'{poster.STEM}.pdf'
    pdf = PdfReader(pdf_path)
    assert len(pdf.pages) == 1
    assert tuple(pdf.pages[0].mediabox) == (0, 0, poster.W, poster.H)
    assert svg.getroot().attrib['viewBox'] == f'0 0 {poster.W} {poster.H}'
    with PdfDocument(pdf_path) as rendered:
        rendered[0].render(scale=2/3).to_pil().save(poster.OUTPUT / 'preview.png')
    print(f'{len(poster.CARDS)} stations, {len(games)} roster records, '
          f'{len(relationships)} relationships. Verified 48 × 32 inch PDF.')


if __name__ == '__main__':
    main()
