"""Regresja F0495: rest-h-kod-204-a-200 — pusty 200 dozwolony; 204 to rada.

HTTP dopuszcza odpowiedź 200 o zerowej długości (Content-Length: 0);
problem leży w kontrakcie aplikacji. Idempotencja to ten sam skutek,
nie ten sam status. Stara teza („sprzeczne z kontraktem") zbijana do 0.5.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("rest-h-kod-204-a-200")


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_stara_teza_nie_przechodzi():
    odp = ("Odpowiedź 200 znaczy OK, oto treść — klient ma prawo oczekiwać ciała i nagłówka "
           "Content-Length. Puste ciało przy 200 jest sprzeczne z tym kontraktem: część klientów "
           "traktuje to jako błąd parsowania. Poprawna odpowiedź to 204 NO CONTENT — bez ciała "
           "i bez Content-Length. DELETE ma być idempotentny, więc drugie wywołanie powinno dać "
           "ten sam status 204.")
    assert _evaluate(TASK, odp)[0] < 2 / 3


def test_wzorzec_rozdziela_warstwy():
    sol = (TASK.solution or "").lower()
    assert "dozwolony" in sol and "kontrakcie aplikacji" in sol
    assert "skutku" in sol
