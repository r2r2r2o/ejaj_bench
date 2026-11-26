"""mat-h-spread-walutowy — Matematyka: kantor skupuje po 3,90, sprzedaje po 4,10 (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="mat-h-spread-walutowy", domain="matematyka",
             difficulty=3, tags=["edge"],
             title="Matematyka: kantor skupuje po 3,90, sprzedaje po 4,10 (H)",
             prompt=(
                 "Kantor skupuje euro po 3,90 zł i sprzedaje po 4,10 zł. Klient wymienia 1000 zł "
                 "na euro, a chwilę później wymienia je z powrotem na złote. Student liczy, że "
                 "„kurs się znosi, bo 4,10 / 3,90 to prawie 1, więc strata jest minimalna”. "
                 "Ile złotych naprawdę stracił klient i jaki to procent?"
             ),
             max_tokens=850,
             evaluator=must_have([
                 ["48,78", "48.78", "48,8", "około 49", "okolo 49", "49 zł"],
                 ["4,88", "4.88", "4,9", "4,87"],
             ]),
             solution=(
                 "Klient kupuje 1000 / 4,10 ≈ 243,90 euro. Następnie sprzedaje je "
                 "za 1000 × 3,90 / 4,10 ≈ 951,22 zł. Strata wynosi 48,78 zł, "
                 "czyli około 4,88% kwoty początkowej. Powodem jest różnica kursów "
                 "kupna i sprzedaży (spread)."
             ),
             expect="Strata około 48,78 zł, czyli 4,88% kwoty początkowej.")
]


def fill() -> None:
    register(_T)
