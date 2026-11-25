"""Regresja F0489: rest-idempotencja — PATCH warunkowo, nie „tak".

RFC 5789 nie gwarantuje idempotencji PATCH (merge bywa, przyrostowe nie).
Bezwarunkowe „PATCH: tak" bez kwalifikacji tnie do 0.5.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("rest-idempotencja")


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_bezwarunkowe_tak_nie_przechodzi():
    odp = ("GET: tak, POST: nie, PUT: tak, PATCH: tak "
           "(powtórzenie tego samego merge powoduje ten sam stan), DELETE: tak.")
    assert _evaluate(TASK, odp)[0] < 2 / 3


def test_zalezy_przechodzi():
    odp = "GET: tak, POST: nie, PUT: tak, PATCH: zależy od dokumentu, DELETE: tak."
    assert _evaluate(TASK, odp)[0] == 1.0


def test_wzorzec_mowi_o_rfc():
    assert "5789" in (TASK.solution or "")
