"""test_1949_dyskryminowana_para_przechodzi — wyodrębnione z tests/test_shard10_f0473_fn_union_pair.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("ts-v-rozpoznanie-unii-funkcja")


def test_dyskryminowana_para_przechodzi():
    odp = ("Parametry kontrawariantne: unia funkcji nie przyjmie string | number. "
           "Trzeba zawęzić parę razem — dyskryminowana para funkcji i argumentu z tagiem. "
           "Słabsza poprawka to przecięcie, czyli overload sygnatur; nigdy nie rzutowanie, "
           "bo as jest unsound.")
    assert _evaluate(TASK, odp)[0] == 1.0

