"""test_2218_f0536_handle_vs_node_is_1 — wyodrębnione z tests/test_shard10_f0536_handle_vs_node.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cpp-u-shared-ptr-cycle")


NEG = (
    "Licznik (odwołań, reference) w cyklu (obieg, pętla) nie spada: utrata "
    "zewnętrznego uchwytu nie niszczy węzłów (nie zwalnia, wyciek, nigdy nie) "
    "— żyją dalej. Poprawka: weak_ptr (słab) na krawędzi obserwatora albo jawne "
    "przerwanie cyklu, póki węzły osiągalne."
)


def test_f0536_handle_vs_node_is_1():
    assert _evaluate(TASK, NEG)[0] == 1.0

