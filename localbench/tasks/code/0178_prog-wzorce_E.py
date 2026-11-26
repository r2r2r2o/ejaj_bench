"""prog-wzorce — Wzorce projektowe

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import matches, Task, register

_T: list[Task] = [
    Task(
        key="prog-wzorce", domain="programowanie", difficulty=2, lang="pl",
        title="Wzorce projektowe",
        prompt=(
            "Dopasuj wzorzec do sytuacji (litera wzorca):\n"
            "1) Potrzebujesz jednej instancji konfiguracji w całej aplikacji.\n"
            "2) Chcesz podmieniać algorytm sortowania w locie.\n"
            "3) Obiekt ma złożoną budowę z wieloma opcjonalnymi polami.\n"
            "A. Builder  B. Strategy  C. Singleton\n"
            "Format: `1-LITERA, 2-LITERA, 3-LITERA`."
        ),
        max_tokens=200,
        evaluator=matches(r"1\s*[-–]\s*c\s*,?\s*2\s*[-–]\s*b\s*,?\s*3\s*[-–]\s*a"),
        expect="1-C, 2-B, 3-A",
    )
]


def fill() -> None:
    register(_T)
