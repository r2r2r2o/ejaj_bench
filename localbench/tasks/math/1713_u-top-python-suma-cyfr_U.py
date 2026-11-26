"""u-top-python-suma-cyfr — Algorytmika: suma cyfr 2^1000 (wykonanie)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="u-top-python-suma-cyfr", domain="algorytmika", difficulty=5,
             title="Algorytmika: suma cyfr 2^1000 (wykonanie)",
             prompt=(
                 "Napisz w Pythonie program, który policzy sumę cyfr liczby 2^1000 i wypisze ją. "
                 "Nie wpisuj wyniku na sztywno — musi go policzyć. "
                 "Odpowiedz w bloku ```python```."
             ),
             max_tokens=500,
             kind="code",
             expected_stdout=["1366"],
             tags=["code"],
             expect="1366. Najprościej użyć dokładnego całkowitego `2**1000`. "
                    "Float nie jest ogólnie bezpieczny dla dużych liczb całkowitych; "
                    "w tym szczególnym przypadku 2**1000 jest reprezentowalne dokładnie "
                    "w typowym binarnym float i można je przekształcić do int. "
                    "Tekstowa reprezentacja float może używać notacji naukowej.",
             forbid_in_code=["1366"],
             solution=(
"print(sum(int(c) for c in str(2 ** 1000)))"))
]


def fill() -> None:
    _JEZYK = {"code": "python", "c": "c", "cpp": "cpp", "sql": "sql"}
    for _t in _T:
        if _t.solution and "```" not in _t.solution:
            _jez = _JEZYK.get(_t.kind)
            if _jez:
                _t.solution = f"```{_jez}\n{_t.solution}\n```"
    register(_T)
