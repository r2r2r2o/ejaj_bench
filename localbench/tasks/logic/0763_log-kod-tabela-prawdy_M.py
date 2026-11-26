"""log-kod-tabela-prawdy — Logika: generator tabeli prawdy (kod)

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="log-kod-tabela-prawdy", domain="logika", difficulty=3, lang="pl",
         title="Logika: generator tabeli prawdy (kod)",
         prompt=("Napisz `truth_table(expr)`, która dla wyrażenia w postaci ONP z operatorami and/or/not "
                 "zwraca listę wierszy (a, b, wynik) dla wszystkich kombinacji a, b. "
                 "Format zwracany: lista krotek `(bool, bool, bool)`. Zwróć kod w ```python."),
         max_tokens=900, kind="code",
         test_code="""
def _test():
    rows = truth_table(['a', 'b', 'and'])
    assert len(rows) == 4, rows
    assert all(isinstance(row, tuple) and len(row) == 3 and all(type(x) is bool for x in row) for row in rows), rows
    assert sorted(rows) == [(False, False, False), (False, True, False), (True, False, False), (True, True, True)], rows
    rows2 = truth_table(['a', 'not', 'b', 'or'])
    assert len(rows2) == 4 and all(isinstance(row, tuple) and len(row) == 3 and all(type(x) is bool for x in row) for row in rows2), rows2
    assert sorted(rows2) == [(False, False, True), (False, True, True), (True, False, False), (True, True, True)], rows2
    print('PASS')

_test()
""",
         solution="""
def truth_table(expr):
    rows = []
    for a in (False, True):
        for b in (False, True):
            stack = []
            for tok in expr:
                if tok in ('a', 'b'):
                    stack.append(a if tok == 'a' else b)
                elif tok == 'and':
                    y, x = stack.pop(), stack.pop()
                    stack.append(x and y)
                elif tok == 'or':
                    y, x = stack.pop(), stack.pop()
                    stack.append(x or y)
                elif tok == 'not':
                    stack.append(not stack.pop())
            rows.append((a, b, bool(stack[0])))
    return rows
""")
]


def fill() -> None:
    register(_T)
