"""test_1034_assignment_cardinality_and_unique_keys — wyodrębnione z tests/test_rejestr_zadan_01_07.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from collections import Counter
import json
import pytest

@pytest.fixture
def registry(audit_artifact):
    return json.loads(audit_artifact('rejestr-zadan-01-07.json').read_bytes())


def test_assignment_cardinality_and_unique_keys(registry):
    rows=registry['tasks']; counts=Counter(r['shard'] for r in rows)
    assert counts=={'01':164,'02':194,'03':177,'04':182,'05':179,'06':155,'07':183}
    assert len(rows)==len({r['key'] for r in rows})==1234
    assert all(r['istnieje_w_aktywnym_rejestrze'] for r in rows)

