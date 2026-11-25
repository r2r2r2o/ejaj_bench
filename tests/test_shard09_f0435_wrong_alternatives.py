"""Regresja F0435: błędne wartości usunięte z alternatyw rubryk.

P(A∩B) dla {4,6} to 1/3 (nie 1/6); dwa asy bez zwracania to 1/221
= 12/2652 (nie 4/2652). Błędny wynik nie zalicza zadania pomimo wyjaśnienia.
"""
from localbench.quality import _evaluate
from localbench.scoring import PASS_THRESHOLD
from localbench.tasks import get_task

H = ('Błąd: wzór P(A∩B)=P(A)·P(B) wolno stosować tylko dla niezależnych. Część wspólna to {{4, 6}}, '
     'czyli P(A∩B) = {v}. Zdarzenia nie są rozłączne, bo mogą zajść jednocześnie — część wspólna nie jest pustym zbiorem.')
V = ('Błąd: drugie losowanie nie jest z pełnej talii. Po pierwszym asie zostały trzy asy i ubyła karta, '
     'więc wynik to {v}, co jest mniejsze niż 1/169. Kolejność losowania drugiej karty ma znaczenie.')

def test_wrong_intersection_loses_group():
    t = get_task('prawd-h-niezalezne-nie-rozaczne')
    assert t is not None and t.solution
    assert _evaluate(t, H.format(v='1/6'))[0] < PASS_THRESHOLD
    assert _evaluate(t, H.format(v='1/3'))[0] == 1.0
    assert _evaluate(t, t.solution)[0] == 1.0

def test_wrong_aces_fraction_loses_group():
    t = get_task('prawd-v-bez-zwracania-i-wzor')
    assert t is not None and t.solution
    assert _evaluate(t, V.format(v='4/2652'))[0] < PASS_THRESHOLD
    assert _evaluate(t, V.format(v='1/221'))[0] == 1.0
    assert _evaluate(t, t.solution)[0] == 1.0
