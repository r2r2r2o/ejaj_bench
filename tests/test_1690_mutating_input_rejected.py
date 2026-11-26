"""test_1690_mutating_input_rejected — wyodrębnione z tests/test_shard09_f0412_scalar_matrix.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'py-pulapka-plytka-kopia'


def test_mutating_input_rejected():
    t = get_task(KEY)
    bad = 'def gleboka(macierz):\n    macierz[0][0] = 0\n    return [list(w) for w in macierz]'
    assert _evaluate(t, bad)[0] == 0.0

