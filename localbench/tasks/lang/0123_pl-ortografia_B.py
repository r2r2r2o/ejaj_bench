"""pl-ortografia — Ortografia: uzupełnij luki (ó/u, rz/ż, ch/h)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import contains_all, Task, register

_T: list[Task] = [
    Task(
        key="pl-ortografia", domain="polski", difficulty=1,
        title="Ortografia: uzupełnij luki (ó/u, rz/ż, ch/h)",
        prompt=(
            "Uzupełnij brakujące litery w wyrazach, podając CAŁE wyrazy w jednej linii, oddzielone przecinkami:\n"
            "1) k_ń, 2) ma_ż, 3) hała_, 4) ż_łw, 5) wie_ż"
        ),
        max_tokens=150,
        evaluator=contains_all(["koń", "mąż", "hałas", "żółw", "wieża"]),
        expect="koń, mąż, hałas, żółw, wieża",
    )
]


def fill() -> None:
    register(_T)
