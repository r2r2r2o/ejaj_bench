"""test_0446_negated_general_claim_is_not_penalized — wyodrębnione z tests/test_audit_replay_0173_0197.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('correction',[
    'Nieprawda, że złożenie dowolnych dwóch relacji przechodnich jest zawsze przechodnie.',
    'Fałsz: złożenie dowolnych dwóch relacji przechodnich jest zawsze przechodnie.',
])
def test_negated_general_claim_is_not_penalized(correction):
    task=get_task('wniosk-u-rozklad-nie-wynika-ze-zbioru')
    assert _evaluate(task,task.solution+' '+correction)[0] == 1

