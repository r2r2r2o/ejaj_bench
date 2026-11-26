"""alg-onp-kod — Algorytmy: kalkulator ONP (kod)

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="alg-onp-kod", domain="algorytmy", difficulty=2, lang="pl",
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
""")
]


def fill() -> None:
    register(_T)
