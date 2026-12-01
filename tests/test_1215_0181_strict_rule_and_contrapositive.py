"""test_1215_0181_strict_rule_and_contrapositive — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import json
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0181_strict_rule_and_contrapositive():
    import json
    from fixture_paths import FIXTURES
    task = get_task('wniosk-v-kontrapozycja-w-regulaminie')
    old = json.loads((FIXTURES / 'shard04_reference_cases.json').read_text())[task.key]
    for late in (False, True):
        for reviewed in (False, True):
            rule = not late or not reviewed
            contraposition = not reviewed or not late
            assert rule == contraposition
            if late and reviewed:
                assert not rule
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5
    assert _evaluate(task, old)[0] < 2/3

