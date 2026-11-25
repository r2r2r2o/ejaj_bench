"""F0131: synonimy czasu, bez twierdzenia o jednej semantyce umowy."""
import pytest
from localbench.tasks import get_task
from localbench.quality import _evaluate

task=get_task('kod-v-strefy-czasowe-dst')

@pytest.mark.parametrize('duration',['30 dni kalendarzowych','720 godzin','24 godzin','doba'])
def test_duration_forms(duration):
    text=f'DST zmienia lokalny czas w strefie; {duration} i oś UTC wymagają ustalenia semantyki.'
    assert _evaluate(task,text)[0]==1


def test_exact_historical_payload_scores_full():
    text=('Dla 30 dni kalendarzowych zachowaj lokalną godzinę w nazwanej strefie i rozstrzygnij DST; '
          'dla 720 godzin licz na osi UTC. Bez tej decyzji nie ma jednej poprawnej poprawki.')
    assert _evaluate(task,text)[0]==1


def test_unrelated_dni_not_broadly_matched():
    text='DST, UTC i strefa. Ostatni zapis należy sprawdzić.'
    assert _evaluate(task,text)[0]<1


def test_reference_still_scores_full():
    assert _evaluate(task,task.solution)[0]==1
