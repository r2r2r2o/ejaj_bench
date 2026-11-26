"""test_2186_f0528_sibling_ref_is_1 — wyodrębnione z tests/test_shard10_f0528_ub_no_outcome.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

T2 = get_task("cpp-h-wirtualny-destruktor")


def test_f0528_sibling_ref_is_1():
    assert _evaluate(T2, T2.solution or "")[0] == 1.0

