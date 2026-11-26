"""aws-h-region-vs-az — AWS: region a strefa dostępności (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="aws-h-region-vs-az", domain="aws", difficulty=3, tags=["edge", "statyczna"],
             title="AWS: region a strefa dostępności (hard)",
             prompt=(
                 "Architekt proponuje „replikację między strefami dostępności, żeby przetrwać "
                 "awarię regionu”. Co jest w tym rozumowaniu błędne?"
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["region", "regionie", "regionu"],
                 ["strefa dostępności", "strefy dostępności", "strefach dostępności", "az", "availability zone"],
                 ["awaria regionu", "awarii regionu", "cały region", "caly region", "region pada"],
                 ["inny region", "drugi region", "cross-region", "między regionami", "replikacja do innego"],
             ]),
             solution=(
                 "Strefy dostępności leżą w JEDNYM regionie, więc replikacja między nimi chroni "
                 "tylko przed awarią pojedynczej strefy (AZ), a nie przed awarią regionu. Żeby "
                 "przetrwać awarię regionu, trzeba replikować do innego regionu (cross-region) — "
                 "strefy dostępności to izolowane centra danych, ale w tym samym regionie."
             ),
             expect="AZ są w jednym regionie; awaria regionu wymaga replikacji cross-region.")
]


def fill() -> None:
    register(_T)
