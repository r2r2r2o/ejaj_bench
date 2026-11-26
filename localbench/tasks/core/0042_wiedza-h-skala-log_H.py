"""wiedza-h-skala-log — Wiedza: skala logarytmiczna (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wiedza-h-skala-log", domain="wiedza", difficulty=3, tags=["edge", "statyczna"],
             title="Wiedza: skala logarytmiczna (hard)",
             prompt=(
                 "Czym różni się głośność 60 dB od 30 dB? Wyjaśnij, co oznacza skala w decybelach "
                 "i jak przeliczać."
             ),
             max_tokens=500,
             evaluator=must_have([
                 ["logarytmiczn", "logarytm", "logarytmiczna"],
                 ["tysiąc", "1000", "tysiąc razy", "tysiac"],
                 ["energia", "moc", "natężenie", "natezenie", "intensywn"],
                 ["3 db", "każde 3 db", "co 3 db", "podwojenie"],
             ]),
             solution=(
                 "Decybele to skala LOGARYTMICZNA, więc różnica 30 dB nie oznacza „dwa razy "
                 "głośniej”. 30 dB to TYSIĄC razy mniejsza MOC/natężenie (każde 10 dB = 10×, "
                 "czyli 3×10 dB = 1000×). Dla poziomu odczuwanego przez człowieka orientacyjnie "
                 "KAŻDE 3 dB oznacza ok. PODWOJENIE głośności subiektywnej (a 10 dB to "
                 "dziesięciokrotność mocy)."
             ),
             expect="Skala logarytmiczna: 30 dB = 1000× mniej mocy; ~3 dB to podwojenie odczuwalne.")
]


def fill() -> None:
    register(_T)
