"""test_2047_bez_alternatyw_przechodzi — wyodrębnione z tests/test_shard10_f0493_outbox_no_alternatives.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("rest-u-outbox")


def test_bez_alternatyw_przechodzi():
    odp = ("Wzorzec outbox: w tej samej transakcji co dane zapisujemy rekord do tabeli, "
           "a osobny relay (publisher przez polling) wysyła zdarzenia. Dostarczanie "
           "at-least-once, więc konsument idempotentny na duplikaty; wadą opóźnienie "
           "(lag) między zapisem a publikacją.")
    assert _evaluate(TASK, odp)[0] == 1.0

