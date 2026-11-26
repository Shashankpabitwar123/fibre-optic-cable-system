"""Validate the published package and export its historical cable catalog.
Run from any directory: python scripts/validate_workbook.py
"""
from pathlib import Path
from zipfile import ZipFile
from tempfile import TemporaryDirectory
from collections import Counter
import csv, hashlib, json
import xml.etree.ElementTree as ET
from tableauhyperapi import HyperProcess, Connection, Telemetry, TableName
ROOT = Path(__file__).resolve().parents[1]
workbook = ROOT / 'tableau/Fibre_Optic_Cable_System.twbx'
with ZipFile(workbook) as package:
    assert package.testzip() is None, 'Package CRC failure'
    twbs = [n for n in package.namelist() if n.endswith('.twb')]
    assert len(twbs) == 1
    tree = ET.fromstring(package.read(twbs[0]))
    extract = next(n for n in package.namelist() if n.endswith('.hyper') and 'oceancontrols' not in n)
    with TemporaryDirectory() as directory:
        path = Path(directory) / 'catalog.hyper'
        path.write_bytes(package.read(extract))
        with HyperProcess(Telemetry.DO_NOT_SEND_USAGE_DATA_TO_TABLEAU) as process:
            with Connection(process.endpoint, str(path)) as connection:
                columns = [c.name.unescaped for c in connection.catalog.get_table_definition(TableName('Extract', 'Extract')).columns]
                rows = [dict(zip(columns, row)) for row in connection.execute_list_query('SELECT * FROM "Extract"."Extract"')]
counts = Counter(row['Kind'] for row in rows)
systems = sorted((row for row in rows if row['Kind'] == 'System'), key=lambda r: r['Cable'])
assert len(systems) == 485
assert len({r['System ID'] for r in systems}) == 485
assert counts['Route'] == 10240
countries = sorted({c for r in systems for c in r['Countries'].split('|') if c})
assert len(countries) == 183
system_ids = {r['System ID'] for r in systems}
for row in rows:
    if row['Kind'] == 'Route':
        assert row['System ID'] in system_ids
        assert row['X'] is not None and row['Y'] is not None
        assert -90 <= 82 - (285-row['Y']) / 2 <= 90
(ROOT / 'data').mkdir(exist_ok=True)
fields = ['System ID', 'Cable', 'Countries', 'Length text', 'Length km', 'Landing places', 'Owners', 'Date listed']
with (ROOT / 'data/cable_catalog.csv').open('w', newline='', encoding='utf-8') as stream:
    writer = csv.DictWriter(stream, fields, extrasaction='ignore')
    writer.writeheader()
    writer.writerows(systems)
report = {
    'passed': True,
    'workbook_sha256': hashlib.sha256(workbook.read_bytes()).hexdigest(),
    'inventory': 'June 2021',
    'systems': len(systems), 'countries_and_territories': len(countries),
    'route_vertices': counts['Route'], 'row_kinds': dict(sorted(counts.items())),
    'worksheets': len(tree.findall('worksheets/worksheet')),
    'scope': 'Package CRC, XML parse, unique system IDs, catalog totals, route references and coordinates. No rendering or interaction assertions.'
}
(ROOT / 'docs/evidence').mkdir(parents=True, exist_ok=True)
(ROOT / 'docs/evidence/validation.json').write_text(json.dumps(report, indent=2) + '\n')
print(json.dumps(report, indent=2))
