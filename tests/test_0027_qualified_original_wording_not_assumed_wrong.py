"""test_0027_qualified_original_wording_not_assumed_wrong — wyodrębnione z tests/test_audit_composition_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

t=get_task('wniosk-u-rozklad-nie-wynika-ze-zbioru')


def test_qualified_original_wording_not_assumed_wrong():
 text=t.solution+' Złożenie relacji przechodnich ze sobą jest przechodnie.'
 assert _evaluate(t,text)[0] == 1

