"""test_2184_f0528_ref_is_1 — wyodrębnione z tests/test_shard10_f0528_ub_no_outcome.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

T1 = get_task("cpp-h-brak-wirtualnego-destruktora")


def test_f0528_ref_is_1():
    assert _evaluate(T1, T1.solution or "")[0] == 1.0

