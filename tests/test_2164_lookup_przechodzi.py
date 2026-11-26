"""test_2164_lookup_przechodzi — wyodrębnione z tests/test_shard10_f0522_related_lookup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("pbi-h-kolumna-obliczana")


LOOKUP = ("RELATED to odszukanie wiele-do-jednego z bieżącego wiersza faktu w kontekście "
          "wiersza — lookup po kluczu relacji, niezależnie od tego, że zwykły filtr płynie "
          "jeden-do-wielu. Agregacja po wierszach potomnych bywa kolumną (stała przy "
          "odświeżeniu) albo miarą w obliczeniach z filtrami.")


def test_lookup_przechodzi():
    assert _evaluate(TASK, LOOKUP)[0] == 1.0

