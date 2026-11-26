"""test_1035_historical_findings_not_conflated_with_current_repairs — wyodrębnione z tests/test_rejestr_zadan_01_07.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from collections import Counter
import json
import pytest

@pytest.fixture
def registry(audit_artifact):
    return json.loads(audit_artifact('rejestr-zadan-01-07.json').read_bytes())


def test_historical_findings_not_conflated_with_current_repairs(registry):
    rows=registry['tasks']; c=Counter(r['audit_status_historyczny'] for r in rows)
    assert c=={'finding':471,'no_specific_issue_found':763}
    assert all(r['weryfikacja_pelna']=='niepotwierdzona' for r in rows)
    t={r['key']:r for r in rows}
    assert t['kod-fizzbuzz']['audit_status_historyczny']=='no_specific_issue_found'
    assert 'F0011' in t['kod-fizzbuzz']['ustalenia_przekrojowe_f0001_f0017']
    assert 'F0288' in t['en-v-article-generic']['ustalenia_z_naglowkow']
    assert t['ds-topk-kod']['jawny_znany_ograniczony_przypadek'].startswith('F0250')
    assert t['linux-xargs']['kontrola_syntetyczna_shard07']

