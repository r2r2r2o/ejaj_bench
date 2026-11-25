"""Regresja F0492: rest-v-201-202 — async-only bez 201/Location przechodzi.

Odpowiedź 202 + monitor w treści (bez Location i bez 201) dostawała 0.6/0 (FN).
Nowy nie narzuca jednego umieszczenia linku do monitora.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("rest-v-201-202")


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_async_only_przechodzi():
    odp = ("Odpowiedź 202 Accepted z typem mediów; w treści URI monitora statusu operacji. "
           "Klient sprawdza postęp przez polling statusu (w toku / gotowe / błąd), "
           "a po zakończeniu dostaje identyfikator docelowego zasobu.")
    assert _evaluate(TASK, odp)[0] == 1.0


def test_bez_monitora_nie_przechodzi():
    odp = "Operacja trwa, więc odpowiedź 202 Accepted; klient czeka na wynik."
    assert _evaluate(TASK, odp)[0] < 2 / 3
