"""vec-h-suma-trojkat — Wektory: nierówność trójkąta (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have
from localbench.tasks._internal.vector_review import vector_review

_T: list[Task] = [
    Task(key="vec-h-suma-trojkat", domain="wektory", difficulty=3, tags=["edge", "statyczna"],
             title="Wektory: nierówność trójkąta (hard)",
             prompt=(
                 "Dwa wektory mają długości 3 i 5. Jaki może być zakres długości ich sumy "
                 "i różnicy? Uzasadnij."
             ),
             max_tokens=500,
             evaluator=vector_review(must_have([
                 ["2", "8", "od 2 do 8"],
                 ["nierówność trójkąta", "nierownosc trojkata", "triangle inequality", "trójkąta"],
                 ["przeciwn", "przeciwne", "różnic", "roznicy"],
                 ["zgodne", "ten sam kierunek", "współliniow", "wspolliniow"],
             ]), 'range'),
             solution=(
                 "Długość sumy mieści się w zakresie OD 2 DO 8 (|3−5| ≤ |a+b| ≤ 3+5) — to "
                 "NIERÓWNOŚĆ TRÓJKĄTA. Maksimum jest przy wektorach ZGODNYCH (ten sam kierunek "
                 "i zwrot), minimum — gdy są PRZECIWNE. Dla RÓŻNICY |a−b| zakres jest ten sam, "
                 "tylko role się zamieniają: minimum przy zgodnych, maksimum przy przeciwnych."
             ),
             expect="|a+b| ∈ [2, 8]; max przy zgodnych, min przy przeciwnych (nierówność trójkąta).")
]


def fill() -> None:
    register(_T)
