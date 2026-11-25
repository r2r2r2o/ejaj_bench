"""Regresja F0406: tracking na poziomie właściwości; utrata wymaga mechanizmu.

Domyślnie EF porównuje ze snapshotem per-właściwość — niezmienione lokalnie
pole nie trafia do SET. Zadanie A: prompt pyta wprost o mechanizm (cały-wiersz
usunięty z grup). Zadanie B: scenariusz ma jawny mechanizm (Update na
odłączonej encji); dyskryminator g6.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY_A = 'ef-v-tracking-nadpisuje-zmiany'
KEY_B = 'ef-u-konflikt-wspolbieznosci'
PROPERTY_LEVEL = (
    "EF śledzi na poziomie właściwości względem snapshotu; niezmieniona lokalnie cena nie trafia do SET. "
    "Utrata tylko przy konflikcie o to samo pole albo pełnym Update na odłączonej encji. Wykrycie: RowVersion, "
    "wyjątek DbUpdateConcurrencyException; obsługa: odśwież, scal albo pokaż komunikat."
)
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
OLD_B = (
    "EF Core działa domyślnie w trybie „OSTATNI ZAPIS WYGRYWA” i to nie jest "
    "przypadek: bez znacznika wersji nie ma czym wykryć konfliktu. Encja jest "
    "ŚLEDZONA w kontekście drugiej sesji od momentu ODCZYTU; gdy ktoś zapisuje "
    "zmianę opisu, EF generuje `UPDATE` obejmujący WSZYSTKIE ZMIENIONE względem "
    "śledzonego stanu właściwości — a cenę też uważa za zmienioną, bo śledzony "
    "obraz ma starą wartość, a baza nową; EF o tym nie wie, więc wpisuje swoją. "
    "Stąd „cena wraca do starej”. Poprawka: dodać CONCURRENCY TOKEN — kolumnę "
    "`rowversion` (SQL Server) albo `xmin` (PostgreSQL) skonfigurowaną jako "
    "`IsRowVersion()`/`IsConcurrencyToken()`. Wtedy `UPDATE` dostaje warunek "
    "`WHERE wersja = @stara`; jeśli wiersz się zmienił, zapis modyfikuje 0 wierszy "
    "i EF rzuca `DbUpdateConcurrencyException`. Kluczowe jest to, co zrobisz z "
    "tym WYJĄTKIEM: trzeba go OBSŁUŻYĆ — ODCZYTAĆ świeże dane, pokazać "
    "użytkownikowi konflikt, ewentualnie PONOWIĆ operację na nowych wartościach. "
    "Sam token bez obsługi tylko zamienia ciche nadpisanie na błąd 500. Dodatkowo "
    "warto unikać zapisywania CAŁEGO obiektu: aktualizacja pojedynczych pól "
    "(`ExecuteUpdate`) albo DTO z wybranymi kolumnami zmniejsza powierzchnię "
    "konfliktu, ale nie zastępuje tokenu."
)

def test_reference_a_full_credit():
    t = get_task(KEY_A)
    assert _evaluate(t, t.solution or t.expect or '')[0] == 1.0

def test_reference_b_full_credit():
    t = get_task(KEY_B)
    assert _evaluate(t, t.solution or t.expect or '')[0] == 1.0

def test_property_level_correction_full_credit():
    # było 0.5 raw → 0 effective
    assert _evaluate(get_task(KEY_A), PROPERTY_LEVEL)[0] == 1.0

def test_prompt_b_names_detached_update():
    p = get_task(KEY_B).prompt or ''
    assert 'ODŁĄCZON' in p and 'Update' in p

def test_old_a_loses_mechanism_group():
    assert _evaluate(get_task(KEY_A), OLD_A)[0] == 0.75

def test_old_b_loses_discriminator():
    assert _evaluate(get_task(KEY_B), OLD_B)[0] == 0.83
