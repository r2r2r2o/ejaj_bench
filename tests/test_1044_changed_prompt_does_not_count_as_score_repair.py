"""test_1044_changed_prompt_does_not_count_as_score_repair — wyodrębnione z tests/test_replay_prompt_comparability.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import json

def test_changed_prompt_does_not_count_as_score_repair(audit_artifact):
    data=json.loads(audit_artifact('replay-zalaczonych.json').read_bytes())
    rows=[row for row in data['cases'] if row['status']=='scored']
    f1=next(row for row in rows if row['finding']=='F0001')
    assert f1['prompt_changed'] and f1['same_counted'] is None
    assert all(row['same_counted'] is None for row in rows if row.get('prompt_changed') is not False)
    assert all(row['same_counted'] in (True,False) for row in rows if row.get('prompt_changed') is False)
    assert any('prompt_changed' not in row and row['same_counted'] is None for row in rows)

