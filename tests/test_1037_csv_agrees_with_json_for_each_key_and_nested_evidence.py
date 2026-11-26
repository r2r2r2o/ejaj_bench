"""test_1037_csv_agrees_with_json_for_each_key_and_nested_evidence — wyodrębnione z tests/test_rejestr_zadan_01_07.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import csv
import json
import pytest

@pytest.fixture
def registry(audit_artifact):
    return json.loads(audit_artifact('rejestr-zadan-01-07.json').read_bytes())


def test_csv_agrees_with_json_for_each_key_and_nested_evidence(registry, audit_artifact):
    with audit_artifact('rejestr-zadan-01-07.csv').open(encoding='utf-8',newline='') as f:
        csv_rows=list(csv.DictReader(f))
    rows=registry['tasks']
    assert len(csv_rows)==len(rows)==1234
    for c,j in zip(csv_rows,rows):
        assert c['key']==j['key'] and c['shard']==j['shard']
        for field in ('ustalenia_z_tabeli','ustalenia_z_naglowkow',
                      'ustalenia_przekrojowe_f0001_f0017','oryginalne_przyklady_replay',
                      'osobne_dowody_wykonywalne','test_wlasnego_wzorca'):
            assert json.loads(c[field])==j[field], (j['key'],field)

