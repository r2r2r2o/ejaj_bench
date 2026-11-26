"""test_1702_single_remedy_loses_second_path_group — wyodrębnione z tests/test_shard09_f0415_gil_scope.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

U = 'py-u-gil-a-watki'


SINGLE_REMEDY = ('Przyczyną jest GIL: jeden wątek naraz liczy na CPU. Wątki pomagają przy I/O i czekaniu. '
                 'Droga wyjścia: procesy (multiprocessing).')


def test_single_remedy_loses_second_path_group():
    assert _evaluate(get_task(U), SINGLE_REMEDY)[0] == 0.8

