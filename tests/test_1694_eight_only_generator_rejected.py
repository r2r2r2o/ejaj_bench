"""test_1694_eight_only_generator_rejected — wyodrębnione z tests/test_shard09_f0413_generator_interface.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'py-generator-fib'


EIGHT_ONLY = 'def fib():\n    for x in [0, 1, 1, 2, 3, 5, 8, 13]:\n        yield x'


def test_eight_only_generator_rejected():
    assert _evaluate(get_task(KEY), EIGHT_ONLY)[0] == 0.0

