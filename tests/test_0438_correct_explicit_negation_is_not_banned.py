"""test_0438_correct_explicit_negation_is_not_banned — wyodrębnione z tests/test_audit_replay_0141_0143.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_correct_explicit_negation_is_not_banned():
    t=get_task('dane-u-kpi-nie-monotoniczne')
    sentence=' Iloraz nie rośnie, gdy mianownik rośnie przy słabszym wzroście licznika.'
    assert _evaluate(t,t.solution+sentence)[0]==1

