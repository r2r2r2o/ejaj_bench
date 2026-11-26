"""mat-hard-5-procent-skladowany — Matematyka: procent składany i logarytm (bardzo trudne)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(key="mat-hard-5-procent-skladowany", domain="matematyka", difficulty=4,
             title="Matematyka: procent składany i logarytm (bardzo trudne)",
             prompt=("Lokata 5000 zł na 8% rocznie, kapitalizacja roczna. Po ilu PEŁNYCH latach "
                     "saldo przekroczy 7500 zł? Podaj liczbę lat (całkowitą)."),
             max_tokens=450,
             evaluator=number_is(6.0, tol=0.01),
             expect="Po 6 latach. 5000 × 1,08^5 = 7346,64 (za mało), 5000 × 1,08^6 = 7934,37 "
                    "(przekracza 7500). Logarytm: ln(1,5)/ln(1,08) ≈ 5,27 → trzeba 6 PEŁNYCH "
                    "lat. Wynik 6 NIE występuje w treści — żadna podana liczba nim nie jest.",
             solution="Warunek: 5000 × 1,08^n > 7500, czyli 1,08^n > 1,5. n > ln(1,5)/ln(1,08) ≈ 5,27. "
                      "Po 5 latach 7346,64 zł (za mało), po 6 latach 7934,37 zł. Odpowiedź: 6 lat.")
]


def fill() -> None:
    register(_T)
