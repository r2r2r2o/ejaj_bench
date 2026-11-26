"""test_2153_sumx_wystarczy_nie_przechodzi — wyodrębnione z tests/test_shard10_f0519_dax_relationship.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("pbi-h-metryka-nie-liczy")


SUMX_FIX = ("Kolumna obliczana liczy na poziomie wiersza przy odświeżaniu, a miara w kontekście "
            "filtrów w chwili zapytania. Aby uzyskać wartość dla wiersza, wystarczy przepisać "
            "sumę na SUMX — iterator wiersz po wierszu naprawi wynik.")


def test_sumx_wystarczy_nie_przechodzi():
    assert _evaluate(TASK, SUMX_FIX)[0] < 2 / 3

