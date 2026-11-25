"""Regresja F0493: rest-u-outbox — pełny wzorzec bez sag dostaje całość.

Prompt prosi o wzorzec i wady; grupa alternatyw (saga/2PC) ścinała pełną
odpowiedź do 0.83. Grupa usunięta.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("rest-u-outbox")


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_bez_alternatyw_przechodzi():
    odp = ("Wzorzec outbox: w tej samej transakcji co dane zapisujemy rekord do tabeli, "
           "a osobny relay (publisher przez polling) wysyła zdarzenia. Dostarczanie "
           "at-least-once, więc konsument idempotentny na duplikaty; wadą opóźnienie "
           "(lag) między zapisem a publikacją.")
    assert _evaluate(TASK, odp)[0] == 1.0


def test_bez_relay_czesciowo():
    # Konwencja F0439: proporcjonalnie — 4/5 to 0.8.
    odp = "Outbox: zapis atomowy w transakcji, dostarczanie at-least-once z duplikatami i lag."
    assert _evaluate(TASK, odp)[0] == 0.8
