"""test_0445_explicit_general_composition_false_claim_rejected — wyodrębnione z tests/test_audit_replay_0173_0197.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_explicit_general_composition_false_claim_rejected():
    task=get_task('wniosk-u-rozklad-nie-wynika-ze-zbioru')
    bad=task.solution+' Złożenie dowolnych dwóch relacji przechodnich jest zawsze przechodnie.'
    assert _evaluate(task,bad)[0] < 2/3

