"""test_0026_denied_claim_and_question_are_not_positive_assertions — wyodrębnione z tests/test_audit_composition_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
import pytest
from localbench.tasks import get_task

t=get_task('wniosk-u-rozklad-nie-wynika-ze-zbioru')


@pytest.mark.parametrize('prefix',['Nieprawda, że ','Fałsz: ','Nie jest prawdą, że ','Czy '])
@pytest.mark.parametrize('claim',[
 'złożenie dowolnych dwóch relacji przechodnich jest zawsze przechodnie',
 'kompozycja dowolnych dwóch relacji przechodnich zawsze jest przechodnia',
 'złożenie dowolnych dwóch relacji przechodnich nigdy nie jest przechodnie',
])
def test_denied_claim_and_question_are_not_positive_assertions(prefix,claim):
 assert _evaluate(t,t.solution+' '+prefix+claim+'.')[0] == 1

