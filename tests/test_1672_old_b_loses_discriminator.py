"""test_1672_old_b_loses_discriminator — wyodrębnione z tests/test_shard09_f0406_property_tracking.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY_B = 'ef-u-konflikt-wspolbieznosci'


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


def test_old_b_loses_discriminator():
    assert _evaluate(get_task(KEY_B), OLD_B)[0] == 0.83

