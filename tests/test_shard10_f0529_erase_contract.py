"""Regresja F0529: erase — kontrakt zwracanego iteratora.

++i na WAŻNYM iteratorze to osobny błąd (pominięcie), nie ubytek ważności.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("cpp-v-uniewaznienie-iteratora")
NEG = (
    "erase unieważnia (invalidat) iteratory od miejsca usunięcia; elementy za "
    "przesuwają się. Poprawnie: it = v.erase(it) ze zwracanym iteratorem (wynik "
    "erase) i bez i++ w tym obrocie; alternatywa std::remove_if + erase. Podwójny "
    "++i na ważnym iteratorze to osobny błąd (pominięty element, przeskok)."
)


def test_f0529_ref_is_1():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_f0529_prompt_le_half():
    assert _evaluate(TASK, TASK.prompt or "")[0] <= 0.5


def test_f0529_erase_contract_is_1():
    assert _evaluate(TASK, NEG)[0] == 1.0


def test_f0529_old_pattern_accepted():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0
