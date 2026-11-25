"""Regresja F0471: ts-h-wyczerpujaca-unia — if-chain równoważny ze switchem.

Prompt prosi o TECHNIKĘ, a ewaluator wymagał literalnie `switch` i `default`,
więc poprawny łańcuch if-else z never-assertion dostawał 0.5 (FN).
"""
from localbench.quality import _evaluate
from localbench.tasks import get_task

TASK = get_task("ts-h-wyczerpujaca-unia")


def test_wzorzec_przechodzi():
    assert _evaluate(TASK, TASK.solution or "")[0] == 1.0


def test_prompt_ponizej_progu():
    assert _evaluate(TASK, TASK.prompt or "")[0] < 2 / 3


def test_lancuch_if_przechodzi():
    odp = ("Łańcuch if-else: if (s.kind === 'a') {...} else if (s.kind === 'b') {...} "
           "else if (s.kind === 'c') {...} else { assertNever(s); }. W ostatnim else typ "
           "zawęża się do never, więc gdy dojdzie czwarty wariant, kompilator zgłosi "
           "błąd kompilacji.")
    assert _evaluate(TASK, odp)[0] == 1.0


def test_switch_nadal_przechodzi():
    odp = ("Switch po kind z gałęzią default przypisującą do never; nowy wariant "
           "daje błąd kompilacji (exhaustive check).")
    assert _evaluate(TASK, odp)[0] == 1.0


def test_bez_never_nie_przechodzi():
    odp = "Switch po kind z gałęzią default rzucającą błąd wykonania dla nieznanego wariantu."
    assert _evaluate(TASK, odp)[0] < 2 / 3
