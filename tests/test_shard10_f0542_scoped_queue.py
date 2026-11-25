"""Regresja F0542: potwierdzenie KOLEJKI to nie dowód przetworzenia biznesowego.

Niezawodność liczona do granicy mechanizmu; wygaśnięcie + dead-letter.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("wcf-v-kolejka-niezawodna")
NEG = (
    "Niezawodność zależy od mechanizmu: trwałe kolejkowanie (kolejka, "
    "przechowywan, bufor) z ponownym (ponown) dostarczeniem i potwierdzeniem "
    "(potwierdzen, ack, gwarancja), wygaśnięcie i dead-letter; duplikaty "
    "(powtórzen, dwa razy) wymagają idempotentności po kluczu. Potwierdzenie "
    "kolejki to nie dowód przetwarzania biznesowego. Koszt: narzut, opóźnienie, "
    "złożoność, wydajność."
)


def test_f0542_ref_is_1():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_f0542_prompt_is_0():
    assert _evaluate(TASK, TASK.prompt or "")[0] == 0.0


def test_f0542_scoped_queue_is_1():
    assert _evaluate(TASK, NEG)[0] == 1.0


def test_f0542_solution_says_granica():
    assert "GRANIC" in (TASK.solution or "").upper()
