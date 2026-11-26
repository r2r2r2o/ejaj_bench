"""log-planowanie-wiezienie — Logika: planowanie (3 misjonarze)

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _missionaries(text: str) -> tuple[float, str]:
    from localbench.util import numbers

    found = numbers(text or "")
    for v in found:
        if abs(v - 11) < 1e-9:
            return 1.0, "poprawnie 11 przeprawień"
    return 0.0, f"oczekiwano 11, znaleziono {found[:5]}"

_T: list[Task] = [
    Task(key="log-planowanie-wiezienie", domain="logika", difficulty=3, lang="pl",
         title="Logika: planowanie (3 misjonarze)",
         prompt=("Trzech misjonarzy i trzech kanibali ma przeprawić się łodzią mieszczącą 2 osoby. "
                 "Na żadnym brzegu, na którym są misjonarze, kanibale nie mogą przewyższać ich liczebnie. Ile minimalnie "
                 "przeprawień (w obie strony) potrzeba? Format: `Przeprawienia: <liczba>`."),
         max_tokens=700,
         evaluator=lambda t, _=(""): _missionaries(t),
         expect="Przeprawienia: 11 (6 w stronę docelową + 5 powrotów).")
]


def fill() -> None:
    register(_T)
