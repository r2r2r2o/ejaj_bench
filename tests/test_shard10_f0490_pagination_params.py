"""Regresja F0490: nazwy parametrów zapytania i pole odpowiedzi."""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("rest-paginacja")
assert TASK is not None


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_bez_parametrow_nie_przechodzi():
    odp = ("Użyj paginacji kursorowej (keyset): zamiast offset stosuj kursor oparty na kluczu "
           "sortowania, bo offset przy zmieniających się danych powoduje duplikaty i pominięcia. "
           "W odpowiedzi zwróć pole next_cursor (null na końcu).")
    assert _evaluate(TASK, odp)[0] < 2 / 3


def test_jeden_parametr_nie_przechodzi():
    odp = ("Paginacja kursorowa (keyset) — offset daje duplikaty i pominięcia. "
           "Parametr: `cursor`; odpowiedź zawiera next_cursor.")
    assert _evaluate(TASK, odp)[0] < 2 / 3


def test_query_string_przechodzi():
    odp = ("Paginacja kursorowa (keyset) — offset daje duplikaty i pominięcia. "
           "Żądanie: GET /items?limit=50&cursor=abc; odpowiedź zawiera next_cursor.")
    assert _evaluate(TASK, odp)[0] == 1.0


def test_poprawne_nazwy_bez_backtickow_przechodza():
    odp = ("Użyj paginacji kursorowej, aby uniknąć duplikatów. "
           "Parametry zapytania: limit i cursor. Pole w odpowiedzi: next_cursor.")
    assert _evaluate(TASK, odp)[0] == 1.0


def test_nazwy_uzyte_w_zadaniu_nie_sa_parametrami():
    odp = ("Użyj paginacji kursorowej (`GET`, `items`), aby uniknąć duplikatów. "
           "Pole w odpowiedzi: `next_cursor`.")
    assert _evaluate(TASK, odp)[0] < 2 / 3


def test_nazwy_inne_niz_we_wzorcu_przechodza():
    odp = ("Paginacja kursorowa zapobiega pominięciom. "
           "Parametry zapytania to pageSize oraz after; w odpowiedzi zwróć pole continuation.")
    assert _evaluate(TASK, odp)[0] == 1.0


def test_parametr_w_odpowiedzi_nie_liczy_sie_jako_wejscie():
    odp = ("Paginacja kursorowa zapobiega duplikatom. Parametr: `limit`. "
           "W odpowiedzi zwróć pola `items` i `next_cursor`.")
    assert _evaluate(TASK, odp)[0] < 2 / 3


def test_odpowiedz_bez_nazwanego_pola_nie_przechodzi():
    odp = ("Paginacja kursorowa zapobiega pominięciom. "
           "Parametry: limit i cursor. Zwróć pole w odpowiedzi.")
    assert _evaluate(TASK, odp)[0] < 2 / 3


def test_kontrakt_klient_serwer_bez_etykiet_przechodzi():
    odp = ("Keyset zapobiega duplikatom przy zmianach danych. "
           "Klient przesyła pageSize i after, a serwer zwraca nextCursor.")
    assert _evaluate(TASK, odp)[0] == 1.0


def test_odmowa_zwrocenia_kursora_nie_przechodzi():
    odp = ("Paginacja kursorowa zapobiega pominięciom. Parametry: limit i cursor. "
           "W odpowiedzi nie zwracaj next_cursor.")
    assert _evaluate(TASK, odp)[0] < 2 / 3
