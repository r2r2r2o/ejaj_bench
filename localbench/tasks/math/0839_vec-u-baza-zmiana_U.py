"""vec-u-baza-zmiana — Wektory: współrzędne w innej bazie (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have
from localbench.tasks._internal.vector_review import vector_review

_T: list[Task] = [
    Task(key="vec-u-baza-zmiana", domain="wektory", difficulty=5, tags=["statyczna"],
             title="Wektory: współrzędne w innej bazie (ultra hard)",
             prompt=(
                 "Wektor ma współrzędne (2, 1) w bazie standardowej. Jak znaleźć jego "
                 "współrzędne w bazie złożonej z wektorów (1,1) i (1,−1)? Opisz metodę."
             ),
             max_tokens=700,
             evaluator=vector_review(must_have([
                 ["układ równań", "uklad rownan", "rozwiąż", "rozwiaz", "niewiadom"],
                 ["macierz", "macierzy", "odwrotn", "odwrotność"],
                 ["a(1,1)", "α", "alfa", "współczynnik", "wspolczynnik"],
                 ["b(1,−1)", "beta", "β", "drugi współczynnik"],
                 ["3/2", "1,5", "półtora", "poltora"],
                 ["1/2", "0,5", "połow", "polow"],
             ]), 'basis'),
             solution=(
                 "Trzeba rozwiązać UKŁAD RÓWNAŃ: (2,1) = α(1,1) + β(1,−1). Z pierwszej "
                 "współrzędnej α + β = 2, z drugiej α − β = 1. Dodając: 2α = 3, więc α = 3/2 "
                 "(1,5), a β = 1/2 (0,5). Formalnie to mnożenie przez MACIERZ odwrotną bazy. "
                 "Współrzędne w nowej bazie to (3/2, 1/2)."
             ),
             expect="Układ α+β=2, α−β=1 → (α, β) = (3/2, 1/2); formalnie macierz odwrotna bazy.")
]


def fill() -> None:
    register(_T)
