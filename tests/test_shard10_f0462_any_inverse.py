"""Regresja F0462: crypto-mod-odwrotnosc — każde d z kongruencji, nie tylko 27.

Prompt nie podaje zakresu, więc 27, 67 i każde 27+40k jest poprawne
(3·67 = 201 = 5·40 + 1). Stare has_num(27) odrzucało 67 (FN).
Nowy _modinv weryfikuje kongruencję 3·d ≡ 1 (mod 40).
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("crypto-mod-odwrotnosc")


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_d67_przechodzi():
    assert (3 * 67) % 40 == 1  # świadek
    assert _evaluate(TASK, "d = 67")[0] == 1.0


def test_d107_przechodzi():
    assert (3 * 107) % 40 == 1  # świadek
    assert _evaluate(TASK, "d = 107")[0] == 1.0


def test_bledne_d_nie_przechodzi():
    assert _evaluate(TASK, "d = 26")[0] < 2 / 3


def test_brak_etykiety_nie_przechodzi():
    assert _evaluate(TASK, "27")[0] == 0.0
