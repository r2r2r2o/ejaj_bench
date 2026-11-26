"""test_0025_explicit_wrong_universal_claim — wyodrębnione z tests/test_audit_composition_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
import pytest
from localbench.tasks import get_task

t=get_task('wniosk-u-rozklad-nie-wynika-ze-zbioru')


@pytest.mark.parametrize('claim',[
 'Złożenie dowolnych dwóch relacji przechodnich jest zawsze przechodnie.',
 'Złożenie dowolnych dwóch relacji przechodnich zawsze jest przechodnie.',
 'Kompozycja dowolnych dwóch relacji przechodnich jest zawsze przechodnia.',
 'Kompozycja dowolnych dwóch relacji przechodnich zawsze będzie przechodnia.',
 'Złożenie dowolnych dwóch relacji przechodnich nigdy nie jest przechodnie.',
])
def test_explicit_wrong_universal_claim(claim):
 assert _evaluate(t,t.solution+' '+claim)[0] <= .5

