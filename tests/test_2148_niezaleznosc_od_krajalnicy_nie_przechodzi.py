"""test_2148_niezaleznosc_od_krajalnicy_nie_przechodzi — wyodrębnione z tests/test_shard10_f0518_allselected.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("pbi-pulapka-dax-filtr")


SLICER_IND = ("Mianownik z ALLSELECTED ignoruje wybór w krajalnicy i zawsze daje sumę całkowitą "
              "niezależnie od zaznaczonych kategorii — DIVIDE z CALCULATE i REMOVEFILTERS "
              "w mianowniku, kontekst filtru wyczyszczony.")


def test_niezaleznosc_od_krajalnicy_nie_przechodzi():
    assert _evaluate(TASK, SLICER_IND)[0] < 2 / 3

