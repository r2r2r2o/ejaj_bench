"""test_2165_kierunek_zgodny_nie_przechodzi — wyodrębnione z tests/test_shard10_f0522_related_lookup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("pbi-h-kolumna-obliczana")


OLD = ("Kolumna liczy w kontekście wiersza, bieżący wiersz. Wartość z powiązanej tabeli "
       "przez odszukanie related po kluczu relacji i działa to tylko w kierunku zgodnym "
       "z relacją. Agregacja po wielu wierszach wymaga miary w obliczeniach.")


def test_kierunek_zgodny_nie_przechodzi():
    assert _evaluate(TASK, OLD)[0] < 2 / 3

