# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=alg-onp-kod
# verifier_kind=exec
# execution_requirement=always
# capability_group=algorytmy_struktury_krypto
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=kod
# === TASK-SPEC-V3 END ===
"""alg-onp-kod — Algorytmy: kalkulator ONP (kod)

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="alg-onp-kod", domain="algorytmy", level=2, lang="pl",
         title="Algorytmy: kalkulator ONP (kod)",
         prompt=("Napisz `rpn(expr)`, która oblicza wyrażenie w notacji odwrotnej (tokeny oddzielone spacjami, "
                 "operatory + − * /). Zwróć kod w ```python."),
         max_tokens=800, kind="code",
         test_code="""
def _test():
    assert rpn('3 4 + 5 *') == 35
    assert rpn('6 2 / 3 +') == 6
    assert rpn('5') == 5
    assert rpn('2 3 4 * +') == 14
    assert abs(rpn('7 2 /') - 3.5) < 1e-9
    assert rpn('-3 4 +') == 1
    assert rpn('5 3 -') == 2
    assert rpn('3 5 -') == -2
    assert rpn('10 3 - 2 *') == 14
    assert abs(rpn('1 3 /') - 1 / 3) < 1e-9
    assert abs(rpn('1 8 /') - 0.125) < 1e-9
    assert abs(rpn('-7 2 /') + 3.5) < 1e-9
    assert rpn('5 1 2 + 4 * + 3 -') == 14
    assert rpn('100 10 / 5 /') == 2
    print('PASS')

_test()
""",
         solution="""
def rpn(expr):
    stack = []
    for tok in expr.split():
        if tok in ('+', '-', '*', '/'):
            b = stack.pop()
            a = stack.pop()
            if tok == '+':
                stack.append(a + b)
            elif tok == '-':
                stack.append(a - b)
            elif tok == '*':
                stack.append(a * b)
            else:
                stack.append(a / b)
        else:
            stack.append(float(tok) if '.' in tok else int(tok))
    return stack[0]
""",
         expect="""
def rpn(expr):
    stack = []
    for tok in expr.split():
        if tok in ('+', '-', '*', '/'):
            b = stack.pop()
            a = stack.pop()
            if tok == '+':
                stack.append(a + b)
            elif tok == '-':
                stack.append(a - b)
            elif tok == '*':
                stack.append(a * b)
            else:
                stack.append(a / b)
        else:
            stack.append(float(tok) if '.' in tok else int(tok))
    return stack[0]
""",)
]


def fill() -> None:
    register(_T)
