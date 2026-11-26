"""test_2185_f0528_standard_no_outcome_is_1 — wyodrębnione z tests/test_shard10_f0528_ub_no_outcome.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

T1 = get_task("cpp-h-brak-wirtualnego-destruktora")


NEG1 = (
    "Standard nie gwarantuje żadnego konkretnego wyniku: delete przez wskaźnik "
    "bazy bez wirtualnego destruktora to zachowanie niezdefiniowane (undefined). "
    "W praktyce bywa tylko destruktor bazowy i wyciek zasobów; poprawka: "
    "virtual ~ albo chroniony destruktor."
)


def test_f0528_standard_no_outcome_is_1():
    assert _evaluate(T1, NEG1)[0] == 1.0

