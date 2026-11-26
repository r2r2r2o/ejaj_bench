"""test_0447_square_of_one_transitive_relation_is_not_penalized — wyodrębnione z tests/test_audit_replay_0173_0197.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_square_of_one_transitive_relation_is_not_penalized():
    task=get_task('wniosk-u-rozklad-nie-wynika-ze-zbioru')
    assert _evaluate(task,task.solution+' Złożenie relacji przechodniej z nią samą jest przechodnie.')[0] == 1

