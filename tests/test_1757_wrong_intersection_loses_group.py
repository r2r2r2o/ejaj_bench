"""test_1757_wrong_intersection_loses_group — wyodrębnione z tests/test_shard09_f0435_wrong_alternatives.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task

H = ('Błąd: wzór P(A∩B)=P(A)·P(B) wolno stosować tylko dla niezależnych. Część wspólna to {{4, 6}}, '
     'czyli P(A∩B) = {v}. Zdarzenia nie są rozłączne, bo mogą zajść jednocześnie — część wspólna nie jest pustym zbiorem.')


def test_wrong_intersection_loses_group():
    t = get_task('prawd-h-niezalezne-nie-rozaczne')
    assert t is not None and t.solution
    assert _evaluate(t, H.format(v='1/6'))[0] < PASS_THRESHOLD
    assert _evaluate(t, H.format(v='1/3'))[0] == 1.0
    assert _evaluate(t, t.solution)[0] == 1.0

