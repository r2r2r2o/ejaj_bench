"""test_1693_finite_list_rejected — wyodrębnione z tests/test_shard09_f0413_generator_interface.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'py-generator-fib'


FINITE_LIST = 'def fib():\n    return [0, 1, 1, 2, 3, 5, 8, 13]'


def test_finite_list_rejected():
    assert _evaluate(get_task(KEY), FINITE_LIST)[0] == 0.0

