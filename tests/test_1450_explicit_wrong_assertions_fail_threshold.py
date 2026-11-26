"""test_1450_explicit_wrong_assertions_fail_threshold — wyodrębnione z tests/test_shard08_domain_bindings_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

BAD=[
 ('wiedza-h-przeliczniki','a) 1 KM = 1024 W; b) 1 KiB = 735,5 B; c) 0 K = -273,15 °C. Przedrostki binarne.'),
 ('wiedza-u-fizyka-szacowanie','Objętość V=L*W*H m3. Gęstość to 1000 kg/m3. Pojemność to L*W*H litrów, a masa to 1000 L*W*H ton.'),
 ('wiedza-h-daty-porzadek','Druk 1789 XVIII, Konstantynopol 1492 XV, Kolumb 1453 XV, rewolucja 1440 XV. Najbliższa para druk i rewolucja: 13 lat.'),
 ('mac-u-mnozenie-macierzy-kolejnosc','Wymiary to 10, 1000, 5. Łączność i kolejność, dynamiczne programowanie. Koszt lewej strony 7 500 000, koszt prawej strony 75 000.'),
]


@pytest.mark.parametrize('key,answer',BAD[1:])
def test_explicit_wrong_assertions_fail_threshold(key,answer):
 assert _evaluate(get_task(key),answer)[0] < PASS_THRESHOLD

