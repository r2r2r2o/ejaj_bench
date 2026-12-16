"""test_0484_original_samples — wyodrębnione z tests/test_audit_replay_0240_0288.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest
from fixture_paths import FIXTURES
import json

CASES=json.loads((FIXTURES/'f0240_f0288_original.json').read_text())


BAD_PREFIX=('wrong-','swapped-','balance-omitted','acceleration-omitted','extra-',
            'impossible-', 'reference-root-', 'reference-heap-', 'C01-incorrect',
            'C02-swapped', 'C04-reversed', 'C05-unrelated', 'C06-definition',
            'C07-wrong', 'C08-wrong', 'C23-wrong', 'C24-contribute',
            'full-seven-')


@pytest.mark.parametrize('case',CASES,ids=lambda c:c['finding']+'-'+c['key']+'-'+c['label'])
def test_original_samples(case):
    t=get_task(case['key'])
    bad=case['label'].startswith(BAD_PREFIX)
    score, _ = _evaluate(t, case['answer'])
    if case['label'] == 'impossible-subconstant-heap-insertion':
        # Błędne pole kopca pozostaje niezaliczone; dwa inne są poprawne.
        assert score == pytest.approx(2/3)
    else:
        assert (score >= 2/3) is not bad
    assert _evaluate(t,t.solution)[0]>=2/3

