"""test_1682_old_reference_loses_reader_group — wyodrębnione z tests/test_shard09_f0409_reader_stuck.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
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


def test_old_reference_loses_reader_group():
    # Karta 755 (partia 738–764): mechanizm ½ + dwie poprawki po stronie czytającego ¼ + ¼, minus ¼ za radę
    # „ExecuteUpdate w osobnym kontekście” (kontekst pisarza nie odświeża śledzonych encji czytelnika).
    assert _evaluate(get_task(KEY), OLD_REFERENCE)[0] == 0.75

