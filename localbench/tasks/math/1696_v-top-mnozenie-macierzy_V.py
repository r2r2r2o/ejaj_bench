"""v-top-mnozenie-macierzy — Macierze: mnożenie i ślad iloczynu

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

_T: list[Task] = [
    Task(key="v-top-mnozenie-macierzy", domain="macierze", difficulty=4,
             title="Macierze: mnożenie i ślad iloczynu",
             prompt=(
                 "Dane są macierze A = [[1, 2], [3, 4]] i B = [[5, 6], [7, 8]]. "
                 "Policz iloczyn C = A·B i wypisz jego ŚLAD (sumę elementów na przekątnej). "
                 "Napisz to w Pythonie bez numpy i wypisz samą liczbę. "
                 "Odpowiedz w bloku ```python```."
             ),
             max_tokens=600,
             kind="code",
             expected_stdout=["69"],
             tags=["code"],
             expect="69. A·B = [[19, 22], [43, 50]], więc ślad (19 + 50) = 69. Pułapka: "
                    "podanie 19 (pierwszy element) albo 50 (ostatni) zamiast sumy przekątnej.",
             solution="A = [[1, 2], [3, 4]]\nB = [[5, 6], [7, 8]]\n"
                      "C = [[sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]\n"
                      "print(C[0][0] + C[1][1])")
]


def fill() -> None:
    _JEZYK = {"code": "python", "c": "c", "cpp": "cpp", "sql": "sql"}
    for _t in _T:
        if _t.solution and "```" not in _t.solution:
            _jez = _JEZYK.get(_t.kind)
            if _jez:
                _t.solution = f"```{_jez}\n{_t.solution}\n```"
    register(_T)
