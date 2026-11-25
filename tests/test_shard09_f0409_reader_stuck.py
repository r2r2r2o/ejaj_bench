"""Regresja F0409: czytelnik zwraca tę samą instancję; pisarz nie wystarcza.

Stara referencja: 'zwraca obiekty z pamięci, a nie z bazy' + 'osobny kontekst'
jako fix — ale zapytanie czytelnika wykonuje SQL i fixup zwraca tę samą
instancję ze starymi polami; osobny kontekst PISARZA tego nie zmienia.
Nowa: świeży odczyt/AsNoTracking albo Reload (g6).
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

KEY = 'ef-v-executeupdate-i-tracker'
OLD_REFERENCE = (
    "`ExecuteUpdate` wykonuje UPDATE bezpośrednio w bazie, Z POMINIĘCIEM CHANGE "
    "TRACKERA — nie dotyka encji już ŚLEDZONYCH w kontekście. Kontekst trzyma "
    "własną kopię stanu (identity map / pamięć podręczna śledzenia), więc "
    "ponowny odczyt przez ten sam kontekst zwraca obiekty z pamięci, a nie z bazy. "
    "EF nic nie zgubił — po prostu nie ma powodu, żeby wiedzieć, że ktoś zmienił "
    "wiersze poza nim. Poprawki: (1) wykonać `ExecuteUpdate` PRZED wczytaniem "
    "encji do kontekstu albo w OSOBNYM kontekście o krótkim czasie życia; (2) "
    "odczytywać dane bez śledzenia (`AsNoTracking`) — wtedy nie ma kopii, którą "
    "trzeba by odświeżać; (3) jeśli encje muszą zostać w kontekście, jawnie je "
    "ODŚWIEŻYĆ (`Reload`) albo odczytać ponownie w nowym kontekście. Reguła "
    "ogólna: kontekst EF to jednostka pracy z pamięcią, a nie widok na bazę — "
    "każda operacja omijająca trackera (ExecuteUpdate, ExecuteDelete, zapytanie "
    "SQL, wywołanie procedury) wymaga świadomej decyzji, co zrobić ze śledzonym "
    "stanem. Ten sam problem dotyczy transakcji, w których część zmian idzie przez "
    "tracker, a część przez SQL — mieszanie tych dróg jest źródłem „niemożliwych” "
    "stanów."
)

def test_reference_full_credit():
    t = get_task(KEY)
    assert _evaluate(t, t.solution or t.expect or '')[0] == 1.0

def test_reference_blames_reader_side():
    assert 'CZYTAJĄCEGO' in (get_task(KEY).solution or '')

def test_old_reference_loses_reader_group():
    assert _evaluate(get_task(KEY), OLD_REFERENCE)[0] == 0.83
