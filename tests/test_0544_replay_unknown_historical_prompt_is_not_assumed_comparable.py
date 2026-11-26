"""test_0544_replay_unknown_historical_prompt_is_not_assumed_comparable — wyodrębnione z tests/test_executable_replay_crosswalk.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import json

def test_replay_unknown_historical_prompt_is_not_assumed_comparable(audit_artifact):
    replay=json.loads(audit_artifact('replay-zalaczonych.json').read_bytes())
    rows=[r for r in replay['cases'] if r['status']=='scored' and 'prompt_changed' not in r]
    assert rows
    assert all(r['same_counted'] is None and 'nieustalona' in r['prompt_comparison'] for r in rows)
    assert any(r['finding']=='F0018' for r in rows)

