"""test_1979_standard_i_potomkowie_przechodza — wyodrębnione z tests/test_shard10_f0479_rfc9535.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("json-u-jsonpath")


def test_standard_i_potomkowie_przechodza():
    odp = ("a) $..c daje 1, 2, 3 — descendant rekurencyjnie na dowolnym poziomie. "
           "b) Ścieżka dokładna tylko w a.b. "
           "c) $..* zwraca wszystkich potomków poza korzeniem — skan całego drzewa, kosztowne. "
           "d) RFC 9535 to standard; starsze implementacje mają dialekty.")
    assert _evaluate(TASK, odp)[0] == 1.0

