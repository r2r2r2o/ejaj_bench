"""test_2244_independently_adjudicated_answers — wyodrębnione z tests/test_shard_recheck_correctness.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize(('key', 'full', 'answer'), [
    ('prog-http', True, '301: Zasób przeniesiono na stałe, np. na nowy adres produktu.\n'
     '401: Brakuje ważnych danych uwierzytelniających, np. token wygasł.\n'
     '403: Serwer odmawia dostępu, np. zwykłemu użytkownikowi do panelu administratora.\n'
     '429: Klient wysłał za dużo żądań, np. przekroczył limit na minutę.'),
    ('mat-macierz-jednostkowa', True, 'I₃ = [[1,0,0],[0,1,0],[0,0,1]]. A·I₃ = A.'),
    ('mat-macierz-jednostkowa', False, 'I₃ = [[1,1,0],[0,1,0],[0,0,1]]. A·I₃ = A.'),
    ('pl-gramatyka-przypadki', False, 'M: kota, D: kot, C: kotu, B: kota, N: kotem, Ms: kocie, W: kocie'),
    ('pl-homonimy', True, 'Forteca.\nMechanizm zamykający drzwi.\nSuwak w kurtce.'),
    ('pl-homonimy', False, 'Suwak w kurtce i spodniach, zamek do drzwi wejściowych.'),
    ('tf-state', True, 'Zdalny backend daje zespołowi jeden współdzielony obraz infrastruktury. '
     'Backend obsługujący blokady uniemożliwia jednoczesną modyfikację tego samego stanu; bez blokady '
     'operacje mogą się ścigać. Dostęp ogranicz rolami, szyfruj dane w spoczynku i tranzycie oraz '
     'zabezpiecz kopie zapasowe jak sam stan.'),
    ('py-v-domyslny-argument-mutowalny', True, 'Python tworzy wartość domyślnego argumentu raz, przy '
     'definicji funkcji. Oba wywołania bez tego argumentu używają tego samego obiektu listy, więc '
     'drugie widzi element dopisany przez pierwsze.'),
    ('prawd-u-warunkowanie-na-sumie', False, 'P = 5/36, nie 1/6: przy warunkowaniu na sumie 8 jest '
     'pięć par, w tym (3, 5), więc liczę pięć przypadków wśród wszystkich 36.'),
    ('prawd-u-warunkowanie-na-sumie', True, 'Z pięciu uporządkowanych wyników o sumie 8 tylko (3, 5) '
     'spełnia warunek. P = 2/10. Znajomość sumy ogranicza przestrzeń wyników.'),
    ('prawd-v-bez-zwracania-i-wzor', False, 'Po pierwszym asie ubyła jedna karta, więc zostały trzy asy '
     'i w drugim losowaniu mianownik to 51. Z prawidłowego iloczynu dla drugiej karty otrzymujemy '
     '4/2652; wynik jest mniejszy niż przy zwracaniu.'),
    ('prawd-v-bez-zwracania-i-wzor', True, 'P = 24/5304. Pierwszy as nie wraca do talii: drugi '
     'losujemy spośród 51 kart, z których trzy to asy.'),
    ('stat-korelacja', True, '1. r = 0,85 wskazuje silną dodatnią zależność liniową. '
     '2. Sam związek statystyczny nie przesądza, że zakup lodów zwiększa ryzyko utonięcia. '
     '3. Możliwym czynnikiem zakłócającym jest temperatura: w gorące dni częściej kupuje się lody i częściej pływa.'),
    ('logo-podstawy', False, '`fd 50` — żółw idzie 50 kroków do przodu, `rt 90` — obrót w prawo o '
     '90°, `pu` — pióro do góry (nie rysuje), `pd` — pióro nadal nie dotyka kartki, więc żółw dalej '
     'porusza się bez rysowania.'),
    ('logo-podstawy', True, 'fd 50: przesuń żółwia naprzód o 50 jednostek.\n'
     'rt 90: obróć go zgodnie z ruchem wskazówek zegara o 90°.\n'
     'pu: unieś pisak, by dalszy ruch nie zostawiał śladu.\n'
     'pd: opuść pisak, by ruch znów zostawiał linię.'),
    ('logo-podstawy', False, 'fd 50: do przodu o 51 kroków. rt 90: w prawo o 90°. '
     'pu: unosi pióro, nie rysuje. pd: opuszcza pióro, rysuje.'),
    ('cs-review', False, '1) Przenieś ToList() jeszcze wcześniej i filtruj dopiero w pamięci.\n'
     '2) Usuń using i nie wywołuj Dispose dla kontekstu tworzonego przez metodę.\n'
     '3) Wymuś tracking dla zapytania, które służy wyłącznie do odczytu.'),
    ('cs-h-struktura-vs-klasa', True, 'Struktura jest typem wartościowym: parametr dostaje kopię wartości, '
     'więc zmiana pola nie zmienia oryginału. Klasa jest typem referencyjnym: parametr dostaje kopię '
     'odwołania do tej samej instancji, więc zmiana jej pola jest widoczna u wywołującego.'),
    ('crypto-rot13', False, 'ROT13: UryybX — to tylko podstawienie bez klucza, więc nie daje poufności.'),
    ('crypto-rot13', False, 'ROT13: Uryyb — używa tajnego klucza i gwarantuje poufność.'),
    ('crypto-baza64', True, 'Base64: `QWxh` — to kodowanie, więc nie jest szyfrowaniem.'),
    ('crypto-baza64', False, 'Base64: QWxh — zapewnia poufność i każdy może odkodować.'),
])
def test_independently_adjudicated_answers(key, full, answer):
    task = get_task(key)
    assert task is not None
    result, detail = _evaluate(task, answer)
    assert (result == 1.0 if full else result < PASS_THRESHOLD), (result, detail)

