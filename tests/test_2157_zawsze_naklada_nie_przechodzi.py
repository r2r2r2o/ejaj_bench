"""test_2157_zawsze_naklada_nie_przechodzi — wyodrębnione z tests/test_shard10_f0520_calculate_overwrite.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("pbi-v-kontekst-filtru")


LAYERS = ("Miara liczy się w kontekście filtrów wizualizacji. Filtr nałożony jawnie w formule "
          "zawsze nakłada się na kontekst zewnętrzny i nigdy nie nadpisuje, więc wynik zależy "
          "od podziału na kategorie w wierszu.")


def test_zawsze_naklada_nie_przechodzi():
    assert _evaluate(TASK, LAYERS)[0] < 2 / 3

