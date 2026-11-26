"""test_0052_unrelated_dni_not_broadly_matched — wyodrębnione z tests/test_audit_dst_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

task=get_task('kod-v-strefy-czasowe-dst')


def test_unrelated_dni_not_broadly_matched():
    text='DST, UTC i strefa. Ostatni zapis należy sprawdzić.'
    assert _evaluate(task,text)[0]<1

