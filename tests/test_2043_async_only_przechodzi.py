"""test_2043_async_only_przechodzi — wyodrębnione z tests/test_shard10_f0492_async_only.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("rest-v-201-202")


def test_async_only_przechodzi():
    odp = ("Odpowiedź 202 Accepted z typem mediów; w treści URI monitora statusu operacji. "
           "Klient sprawdza postęp przez polling statusu (w toku / gotowe / błąd), "
           "a po zakończeniu dostaje identyfikator docelowego zasobu.")
    assert _evaluate(TASK, odp)[0] == 1.0

