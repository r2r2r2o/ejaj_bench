"""test_0051_exact_historical_payload_scores_full — wyodrębnione z tests/test_audit_dst_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

task=get_task('kod-v-strefy-czasowe-dst')


def test_exact_historical_payload_scores_full():
    text=('Dla 30 dni kalendarzowych zachowaj lokalną godzinę w nazwanej strefie i rozstrzygnij DST; '
          'dla 720 godzin licz na osi UTC. Bez tej decyzji nie ma jednej poprawnej poprawki.')
    assert _evaluate(task,text)[0]==1

