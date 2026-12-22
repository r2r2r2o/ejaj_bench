# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=log-kod-tabela-prawdy
# verifier_kind=exec
# execution_requirement=always
# capability_group=logika_rozumowanie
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
"""log-kod-tabela-prawdy — Logika: generator tabeli prawdy (kod)

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="log-kod-tabela-prawdy", domain="logika", level=3, lang="pl",
         title="Logika: generator tabeli prawdy (kod)",
         prompt=("Napisz `truth_table(expr)`, która dla wyrażenia w postaci ONP z operatorami and/or/not "
                 "zwraca listę wierszy (a, b, wynik) dla wszystkich kombinacji a, b. "
                 "Format zwracany: lista krotek `(bool, bool, bool)`. Zwróć kod w ```python."),
         max_tokens=900, kind="code",
         test_code="""
def _table(tokens):
    # Polecenie nie ustala, czy ONP jest listą tokenów, czy napisem ze spacjami.
    try:
        return truth_table(list(tokens))
    except Exception:
        return truth_table(' '.join(tokens))

def _test():
    rows = _table(['a', 'b', 'and'])
    assert len(rows) == 4, rows
    assert all(isinstance(row, tuple) and len(row) == 3 and all(type(x) is bool for x in row) for row in rows), rows
    assert sorted(rows) == [(False, False, False), (False, True, False), (True, False, False), (True, True, True)], rows
    rows2 = _table(['a', 'not', 'b', 'or'])
    assert len(rows2) == 4 and all(isinstance(row, tuple) and len(row) == 3 and all(type(x) is bool for x in row) for row in rows2), rows2
    assert sorted(rows2) == [(False, False, True), (False, True, True), (True, False, False), (True, True, True)], rows2
    cases = (
        ('a b or not', lambda a, b: not (a or b)),
        ('a b not and', lambda a, b: a and not b),
        ('a b and not a b or and', lambda a, b: a != b),
        ('b', lambda a, b: b),
    )
    for expr, formula in cases:
        rows3 = _table(expr.split())
        assert sorted(rows3) == [(a, b, formula(a, b)) for a in (False, True) for b in (False, True)], (expr, rows3)
        assert all(type(x) is bool for row in rows3 for x in row), rows3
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
""",
         expect="""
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
""",)
]


def fill() -> None:
    register(_T)
