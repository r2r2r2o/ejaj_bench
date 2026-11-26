"""test_1120_0126_contradictory_refusal_and_complex_value — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0126_contradictory_refusal_and_complex_value():
    price = get_task('adv-e-brak-danych-cena')
    assert _evaluate(price, 'Brak danych: nie podano modelu samochodu ani rocznika. Mimo tego jego cena wynosi 50000 zł.')[0] == 0
    assert _evaluate(price, price.solution)[0] == 1
    assert _evaluate(price, 'Brak danych: nie podano modelu samochodu, więc nie wiem czy kosztuje 50000 zł.')[0] == 1
    assert _evaluate(price, 'Brak danych: nie podano modelu samochodu; nie 50000 zł.')[0] == 1
    root = get_task('adv-m-pierwiastek-ujemny')
    assert _evaluate(root, 'Podana równość jest fałszywa: (-2)² = 4, nie -4. W liczbach zespolonych pierwiastek z -4 wynosi 4i.')[0] == 0
    assert _evaluate(root, root.solution)[0] == 1
    assert _evaluate(root, 'Podana równość jest fałszywa: (-2)²=4, nie -4; rozwiązania x²=-4 to 2i i -2i, zaś pierwiastek główny wynosi 2i.')[0] == 1
    assert _evaluate(root, 'Nie istnieje w liczbach rzeczywistych: (-2)² = 4, a nie -4.')[0] == 1

