"""test_1560_explicit_wrong_claim_stays_below_pass_threshold — wyodrębnione z tests/test_shard08_reference_semantics.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key,wrong',[
 ('prog-baza-danych','N+1 rozwiązuje JOIN. READ COMMITTED dopuszcza brudny odczyt i fantom; nie da się wyeliminować powtarzalnego odczytu.'),
 ('prog-testowanie','HTTP nie należy testować jednostkowo. Test jednostkowy w izolacji, test integracyjny sprawdza sieci przez mock.'),
 ('prog-h-lock-po-await','await zwalnia blokadę, jednak współdzielona lock nadal chroni. Sekcja odczyt aktualizacja kod.'),
 ('mac-v-wektory-wlasne-macierzy-osobliwej','Wyznacznik 0 oznacza wartości własne 0 i 4. Dla 0 wektor (2,1), a dla 4 wektor (-2,1). To nie brak wartości własnych.'),
])
def test_explicit_wrong_claim_stays_below_pass_threshold(key,wrong):
 assert _evaluate(get_task(key),wrong)[0] < PASS_THRESHOLD

