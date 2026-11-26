"""test_1900_poprawne_wyjasnienie_prefiksu_przechodzi — wyodrębnione z tests/test_shard10_f0464_cbc_nonlinear.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("crypto-v-iv-wielokrotny")


def test_poprawne_wyjasnienie_prefiksu_przechodzi():
    odp = ("CBC: pierwszy blok to E(IV xor P1). Stały IV sprawia, że ten sam początek "
           "jawny daje identyczny początek szyfrogramu — widać wspólny prefiks. "
           "Dlatego IV musi być unikalny, nowy IV za każdym razem.")
    assert _evaluate(TASK, odp)[0] == 1.0

