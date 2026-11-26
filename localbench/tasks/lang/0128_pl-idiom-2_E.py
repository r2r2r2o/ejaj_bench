"""pl-idiom-2 — Dopasowanie powiedzeń do znaczeń

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import matches, Task, register

_T: list[Task] = [
    Task(
        key="pl-idiom-2", domain="polski", difficulty=2,
        title="Dopasowanie powiedzeń do znaczeń",
        prompt=(
            "Dopasuj powiedzenia do znaczeń (każde z literą):\n"
            "1) 'Bułka z masłem'  2) 'Robić z igły widły'  3) 'Mieć muchy w nosie'\n"
            "A. wyolbrzymiać problem  B. być złym/obrażonym  C. coś bardzo łatwego\n"
            "Format: `1-LITERA, 2-LITERA, 3-LITERA`."
        ),
        max_tokens=200,
        evaluator=matches(r"1\s*[-–]\s*c\s*,?\s*2\s*[-–]\s*a\s*,?\s*3\s*[-–]\s*b"),
        expect="1-C, 2-A, 3-B",
    )
]


def fill() -> None:
    register(_T)
