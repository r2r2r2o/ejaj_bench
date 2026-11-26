"""test_1036_stored_counts_are_not_a_sum_of_overlapping_categories — wyodrębnione z tests/test_rejestr_zadan_01_07.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import json
import pytest

@pytest.fixture
def registry(audit_artifact):
    return json.loads(audit_artifact('rejestr-zadan-01-07.json').read_bytes())


def test_stored_counts_are_not_a_sum_of_overlapping_categories(registry):
    s=registry['summary'];rows=registry['tasks']
    assert s['has_original_replay_record']==sum(bool(r['oryginalne_przyklady_replay']) for r in rows)
    assert s['has_scored_text_replay']==sum(any(c['status']=='scored' for c in r['oryginalne_przyklady_replay']) for r in rows)
    assert s['has_separate_executable_witness']==sum(bool(r['osobne_dowody_wykonywalne']) for r in rows)
    assert s['reference_selfcheck_1']==sum(r['test_wlasnego_wzorca']['score']==1 for r in rows)
    assert s['has_synthetic_shard07']==65

