"""test_2156_nadpisywanie_przechodzi — wyodrębnione z tests/test_shard10_f0520_calculate_overwrite.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("pbi-v-kontekst-filtru")


OVERWRITE = ("Filtr jawny w CALCULATE nadpisuje (overwrite) filtr zewnętrzny na tej samej "
             "kolumnie, a KEEPFILTERS daje przecięcie (intersection). Filtry z innych kolumn "
             "i podział na kategorie w wierszu zostają, więc wynik zależy od osi wizualizacji.")


def test_nadpisywanie_przechodzi():
    assert _evaluate(TASK, OVERWRITE)[0] == 1.0

