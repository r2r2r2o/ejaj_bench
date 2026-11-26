"""test_0543_replay_main_report_changed_prompt_is_not_assumed_comparable — wyodrębnione z tests/test_executable_replay_crosswalk.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import json

def test_replay_main_report_changed_prompt_is_not_assumed_comparable(audit_artifact):
    """Prompt historyczny F0092 wymagał myślników; aktywny dopuszcza flow."""
    from localbench.tasks import get_task
    replay=json.loads(audit_artifact('replay-zalaczonych.json').read_bytes())
    entries=[r for r in replay['cases'] if r['finding']=='F0092']
    assert {r['label'] for r in entries}=={'inline-invalid-list','flow-valid-list-but-no-dashes'}
    assert 'przepływowa' in get_task('yaml-podstawy').prompt
    assert all(r.get('prompt_changed') is True and r.get('same_counted') is None for r in entries)
    assert all('Prompt/input' in r['prompt_comparison'] for r in entries)

