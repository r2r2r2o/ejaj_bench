"""kod-parser-csv — Parser CSV z cudzysłowami

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

PY_ONLY = "Zwróć tylko kod w jednym bloku ```python, bez wyjaśnień."

_T: list[Task] = [
    Task(
        key="kod-parser-csv", domain="kod", difficulty=2, lang="pl",
        title="Parser CSV z cudzysłowami",
        prompt=(
            "Napisz `parse_csv(line)` dzielące linię CSV na pola. Obsłuż pola w cudzysłowach zawierające "
            "przecinki i podwójne cudzysłowy (`\"\"` to jeden znak `\"`).\n" + PY_ONLY
        ),
        max_tokens=900, kind="code",
        test_code="""
def _test():
    assert parse_csv('a,b,c') == ['a', 'b', 'c']
    assert parse_csv('"a,b",c') == ['a,b', 'c']
    q = chr(34)
    assert parse_csv(q + 'ma ' + q + q + 'cytat' + q + q + q + ',x') == ['ma ' + q + 'cytat' + q, 'x']
    assert parse_csv('') == ['']
    assert parse_csv('a,,c') == ['a', '', 'c']
    print('PASS')

_test()
""",
        solution="""
def parse_csv(line):
    out, field, in_q, i = [], '', False, 0
    while i < len(line):
        ch = line[i]
        if in_q:
            if ch == '"':
                if i + 1 < len(line) and line[i + 1] == '"':
                    field += '"'; i += 1
                else:
                    in_q = False
            else:
                field += ch
        elif ch == '"':
            in_q = True
        elif ch == ',':
            out.append(field); field = ''
        else:
            field += ch
        i += 1
    out.append(field)
    return out
""",
        expect="obsługa cudzysłowów",
    )
]


def fill() -> None:
    register(_T)
