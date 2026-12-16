"""test_0419_history_and_corrected — wyodrębnione z tests/test_audit_replay_0036_0047.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest
from fixture_paths import FIXTURES
import json

CASES=json.loads((FIXTURES/'f0036_f0047_original_references.json').read_text())


@pytest.mark.parametrize('case',CASES,ids=lambda c:c['finding'])
def test_history_and_corrected(case):
    t=get_task(case['key'])
    score = _evaluate(t, case['answer'])[0]
    if case['finding'] == 'F0047':
        # Wspólny wymiar i klucz są poprawne mimo błędnego wymogu wspólnego ziarna faktów.
        assert score == 2/3
    else:
        assert score < 2/3
    assert _evaluate(t,t.solution)[0]==1
    assert _evaluate(t,t.prompt)[0]<2/3

