"""test_2187_f0528_sibling_standard_is_1 — wyodrębnione z tests/test_shard10_f0528_ub_no_outcome.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

T2 = get_task("cpp-h-wirtualny-destruktor")


NEG2 = (
    "Usunięcie przez wskaźnik bazy bez wirtualnego destruktora to zachowanie "
    "niezdefiniowane; standard nie gwarantuje wyniku. W praktyce destruktor "
    "pochodnej nie zostanie wywołany (wyciek); poprawka: destruktor musi być "
    "wirtualny albo chroniony."
)


def test_f0528_sibling_standard_is_1():
    assert _evaluate(T2, NEG2)[0] == 1.0

