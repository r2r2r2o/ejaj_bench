"""Regresja F0488: rest-status-codes — 422 tylko po udanym parsowaniu.

Stary regex pozwalał na 422 przy niepoprawnym JSON, a 422 zakłada poprawną
składniowo treść. Nowy wiąże kody z etykietami; jawne 422 w slocie JSON
tnie do 0.5 (przy polu 422 jest legalne).
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("rest-status-codes")


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_json_422_nie_przechodzi():
    odp = ("sukces: 201, brak pola: 400, niepoprawny JSON: 422, konflikt: 409, "
           "brak uwierzytelnienia: 401, limit: 429")
    assert _evaluate(TASK, odp)[0] < 2 / 3


def test_pole_422_przechodzi():
    odp = ("sukces: 201, brak pola: 422, niepoprawny JSON: 400, konflikt: 409, "
           "brak uwierzytelnienia: 401, limit: 429")
    assert _evaluate(TASK, odp)[0] == 1.0


def test_zamiana_kodow_czesciowo():
    # Konwencja F0439: proporcjonalnie — 4/6 poprawnych to 0.67 (próg).
    odp = ("sukces: 201, brak pola: 409, niepoprawny JSON: 400, konflikt: 400, "
           "brak uwierzytelnienia: 401, limit: 429")
    assert _evaluate(TASK, odp)[0] == 0.67
