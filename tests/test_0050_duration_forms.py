"""test_0050_duration_forms — wyodrębnione z tests/test_audit_dst_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
import pytest
from localbench.tasks import get_task

task=get_task('kod-v-strefy-czasowe-dst')


@pytest.mark.parametrize('duration',['30 dni kalendarzowych','720 godzin','24 godzin','doba'])
def test_duration_forms(duration):
    text=f'DST zmienia lokalny czas w strefie; {duration} i oś UTC wymagają ustalenia semantyki.'
    assert _evaluate(task,text)[0]==1

