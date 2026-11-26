"""test_1671_old_a_loses_mechanism_group — wyodrębnione z tests/test_shard09_f0406_property_tracking.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY_A = 'ef-v-tracking-nadpisuje-zmiany'


OLD_A = (
    "EF Core ŚLEDZI encje w KONTEKŚCIE i przy `SaveChanges` generuje UPDATE całego "
    "wiersza ze wszystkimi zmienionymi polami — nie wie, że ktoś inny zmienił inne "
    "pole, więc zmiana drugiej instancji GINIE (wzorzec „ostatni wygrywa”). "
    "Rozwiązanie: kontrola WSPÓŁBIEŻNOŚCI optymistycznej — kolumna `RowVersion` "
    "(token wersji): przy zapisie EF dokłada warunek „wersja się nie zmieniła”. Gdy "
    "ktoś zapisał wcześniej, wersja się różni i EF rzuca WYJĄTEK "
    "`DbUpdateConcurrencyException` — to jest wykrycie KONFLIKTU. Obsługa: odświeżyć "
    "encję, scalić zmiany pól albo pokazać użytkownikowi komunikat. Samo "
    "`AsNoTracking` nic nie daje — ono tylko wyłącza ŚLEDZENIE przy odczycie."
)


def test_old_a_loses_mechanism_group():
    assert _evaluate(get_task(KEY_A), OLD_A)[0] == 0.75

