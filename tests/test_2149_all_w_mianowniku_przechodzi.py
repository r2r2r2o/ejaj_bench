"""test_2149_all_w_mianowniku_przechodzi — wyodrębnione z tests/test_shard10_f0518_allselected.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("pbi-pulapka-dax-filtr")


def test_all_w_mianowniku_przechodzi():
    odp = ("Bez czyszczenia mianownik liczy to samo co licznik. Poprawnie: DIVIDE(SUM(kwota), "
           "CALCULATE(SUM(kwota), ALL(tabela))) — ALL czyści kontekst filtru w mianowniku.")
    assert _evaluate(TASK, odp)[0] == 1.0

