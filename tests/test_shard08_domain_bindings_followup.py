"""Kontrprzykłady z poprawnymi hasłami, lecz źle powiązanymi wartościami."""
import pytest
from localbench.quality import _evaluate
from localbench.scoring import effective_score
from localbench.tasks import get_task

BAD=[
 ('wiedza-h-przeliczniki','a) 1 KM = 1024 W; b) 1 KiB = 735,5 B; c) 0 K = -273,15 °C. Przedrostki binarne.'),
 ('wiedza-u-fizyka-szacowanie','Objętość V=L*W*H m3. Gęstość to 1000 kg/m3. Pojemność to L*W*H litrów, a masa to 1000 L*W*H ton.'),
 ('wiedza-h-daty-porzadek','Druk 1789 XVIII, Konstantynopol 1492 XV, Kolumb 1453 XV, rewolucja 1440 XV. Najbliższa para druk i rewolucja: 13 lat.'),
 ('mac-u-mnozenie-macierzy-kolejnosc','Wymiary to 10, 1000, 5. Łączność i kolejność, dynamiczne programowanie. Koszt lewej strony 7 500 000, koszt prawej strony 75 000.'),
]
@pytest.mark.parametrize('key,answer',BAD)
def test_misbinding_is_not_full(key,answer):
 assert _evaluate(get_task(key),answer)[0]<1

@pytest.mark.parametrize('key,answer',BAD[1:])
def test_explicit_wrong_assertions_fail_threshold(key,answer):
 assert effective_score(_evaluate(get_task(key),answer)[0])==0

@pytest.mark.parametrize('key',sorted({x[0] for x in BAD}))
def test_references(key):
 t=get_task(key);assert _evaluate(t,t.solution)[0]==1


def test_historical_guard_alone_allows_approximate_date_and_new_order():
 from localbench.tasks._shard08_semantic import historical_binding
 check=historical_binding(lambda *_:(1.,''))
 answer='Konstantynopol 1453 XV, druk 1455 XV, Kolumb 1492 XV, rewolucja 1789 XVIII.'
 assert check(answer)[0]==1
