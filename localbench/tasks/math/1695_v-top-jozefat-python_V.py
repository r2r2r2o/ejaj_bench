"""v-top-jozefat-python — Algorytmika: problem Józefata (n=41, k=3)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="v-top-jozefat-python", domain="algorytmika", difficulty=4,
             title="Algorytmika: problem Józefata (n=41, k=3)",
             prompt=(
                 "Napisz funkcję `jozefat(n, k)`, która zwraca numer ocalałego (liczony od 1) "
                 "w problemie Józefata: n osób w kręgu, co k-ta jest eliminowana. "
                 "Rozwiązanie iteracyjne O(n), bez listy osób. "
                 "Wypisz `print(jozefat(41, 3))` i `print(jozefat(100, 7))` w dwóch liniach. "
                 "Odpowiedz w bloku ```python```."
             ),
             max_tokens=600,
             kind="code",
             test_code='\nassert jozefat(1, 3) == 1\nassert jozefat(5, 2) == 3\nassert jozefat(7, 3) == 4\nassert jozefat(10, 1) == 10\nassert jozefat(41, 3) == 31\nassert jozefat(100, 7) == 50\n',
             expected_stdout=["31", "50"],
             tags=["code"],
             expect="31 i 50. Rekurencja: J(n,k) = (J(n−1,k) + k) mod n, J(1,k) = 0. "
                    "Klasyczny Józefat (41, 3) daje 31 — historyczna odpowiedź z Józefusa Flawiusza.",
             solution=(
"def jozefat(n, k):\n"
                      "    r = 0\n"
                      "    for i in range(2, n + 1):\n"
                      "        r = (r + k) % i\n"
                      "    return r + 1\n"
                      "print(jozefat(41, 3))\n"
                      "print(jozefat(100, 7))"))
]


def fill() -> None:
    _JEZYK = {"code": "python", "c": "c", "cpp": "cpp", "sql": "sql"}
    for _t in _T:
        if _t.solution and "```" not in _t.solution:
            _jez = _JEZYK.get(_t.kind)
            if _jez:
                _t.solution = f"```{_jez}\n{_t.solution}\n```"
    register(_T)
