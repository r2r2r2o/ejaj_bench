"""u-top-python-hanoi — Algorytmika: Hanoi — liczba ruchów dla n krążków

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="u-top-python-hanoi", domain="algorytmika", difficulty=5,
             title="Algorytmika: Hanoi — liczba ruchów dla n krążków",
             prompt=(
                 "Napisz funkcję `hanoi(n)` zwracającą liczbę ruchów potrzebnych do przeniesienia "
                 "n krążków. Wypisz `hanoi(1)`, `hanoi(10)`, `hanoi(64)` w trzech liniach. "
                 "Odpowiedz w bloku ```python```."
             ),
             max_tokens=600,
             kind="code",
             test_code='\nassert hanoi(0) == 0\nassert hanoi(2) == 3\nassert hanoi(5) == 31\nassert hanoi(1) == 1\nassert hanoi(10) == 1023\nassert hanoi(64) == 18446744073709551615\n',
             expected_stdout=["1", "1023", "18446744073709551615"],
             tags=["code"],
             expect="1, 1023, 18446744073709551615 = 2^n − 1. Wersja z `2**n - 1` jest poprawna; "
                    "`2.0**64` da float i złą końcówkę. Dokładnie o to chodzi w tym zadaniu.",
             solution=(
"def hanoi(n):\n"
                      "    return 2 ** n - 1\n"
                      "print(hanoi(1))\n"
                      "print(hanoi(10))\n"
                      "print(hanoi(64))"))
]


def fill() -> None:
    _JEZYK = {"code": "python", "c": "c", "cpp": "cpp", "sql": "sql"}
    for _t in _T:
        if _t.solution and "```" not in _t.solution:
            _jez = _JEZYK.get(_t.kind)
            if _jez:
                _t.solution = f"```{_jez}\n{_t.solution}\n```"
    register(_T)
