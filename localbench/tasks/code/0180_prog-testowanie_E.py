"""prog-testowanie — Testowanie i piramida testów

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import any_group, Task, register

_T: list[Task] = [
    Task(
        key="prog-testowanie", domain="programowanie", difficulty=2, lang="pl",
        title="Testowanie i piramida testów",
        prompt=(
            "Czym różni się test jednostkowy od integracyjnego? Podaj po jednym przykładzie dla każdego "
            "i wyjaśnij, dlaczego nie należy testować jednostkowo warstwy HTTP. Maksymalnie 5 zdań."
        ),
        max_tokens=400,
        evaluator=any_group([["jedn"], ["integra"], ["http", "sieci", "powol", "kruche", "mock"]]),
        expect=("Test jednostkowy sprawdza jedną funkcję w izolacji, np. walidację emaila. Test integracyjny "
                "sprawdza współdziałanie, np. zapis do bazy. Warstwy HTTP nie testujemy jednostkowo, bo jest wolna, "
                "krucha i zależna od sieci."),
    )
]


def fill() -> None:
    register(_T)
