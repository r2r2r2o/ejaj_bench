"""Regresja F0461: crypto-rsa-pulapka-phi — kongruencja względem φ, nie λ.

Przy λ(n) = lcm(10, 12) = 60 byłoby d = 43 (7·43 = 301 = 5·60 + 1) —
poprawna odpowiedź na inne pytanie. Prompt doprecyzowano (φ + najmniejsze
dodatnie), a ewaluator wiąże wartości z etykietami.
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("crypto-rsa-pulapka-phi")


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_swiadek_lambda():
    # d = 43 spełnia kongruencję względem λ, ale NIE względem φ.
    assert (7 * 43) % 60 == 1
    assert (7 * 43) % 120 != 1
    assert (7 * 103) % 120 == 1


def test_odpowiedz_lambda_nie_przechodzi():
    assert _evaluate(TASK, "phi = 120, d = 43")[0] < 2 / 3


def test_pulapka_n_minus_1_nie_przechodzi():
    assert _evaluate(TASK, "phi = 142, d = 103")[0] < 2 / 3


def test_prompt_wymienia_kongruencje_phi():
    assert "φ" in (TASK.prompt or "")
