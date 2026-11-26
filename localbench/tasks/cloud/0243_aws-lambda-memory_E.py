"""aws-lambda-memory — Lambda: dobór zasobów i timeout

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _lambda_cost(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    yes = bool(re.search(r"\btak\b", body[:40]))
    numbers = {n for n in re.findall(r"\d+(?:[.,]\d+)?", body)}
    has_125 = any(abs(float(n.replace(",", ".")) - 1.25) < 0.01 for n in numbers)
    has_11 = any(abs(float(n.replace(",", ".")) - 1.1) < 0.01 for n in numbers)
    score = 0.4 * yes + 0.3 * has_125 + 0.3 * has_11
    return score, f"Tak={yes}, 1.25 GB-s={has_125}, 1.1 GB-s={has_11}"

_T: list[Task] = [
    Task(
        key="aws-lambda-memory", domain="aws", difficulty=2, lang="pl",
        title="Lambda: dobór zasobów i timeout",
        prompt=(
            "Funkcja Lambda przetwarza obraz w 2,5 s przy 512 MB. Przy 1024 MB trwa 1,1 s. "
            "Cena za GB-s jest stała. Czy warto podnieść pamięć? Odpowiedz `Tak`/`Nie` i podaj wyliczony "
            "koszt względny (GB-s) w obu wariantach."
        ),
        max_tokens=350,
        evaluator=lambda text, _r=(""): _lambda_cost(text),
        expect="Tak: 0.5*2.5=1.25 GB-s vs 1*1.1=1.1 GB-s (taniej i szybciej)",
    )
]


def fill() -> None:
    register(_T)
