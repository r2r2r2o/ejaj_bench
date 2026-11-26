"""pl-h-tryb-warunkowy — Polski: tryb warunkowy a rodzaj (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="pl-h-tryb-warunkowy", domain="polski", difficulty=3, tags=["edge", "statyczna"],
             title="Polski: tryb warunkowy a rodzaj (hard)",
             prompt=(
                 "Dlaczego „bym zrobiła” i „bym zrobił” to nie to samo, a „zrobiłbym” da się "
                 "napisać razem? Wyjaśnij zasady zapisu cząstki „-bym”."
             ),
             max_tokens=500,
             evaluator=must_have([
                 ["rodzaj", "rodzaju", "żeńsk", "zensk", "męsk", "mesk"],
                 ["osobow", "osobowa", "końcówk", "koncowk", "1. os"],
                 ["łącznie", "lacznie", "razem", "osobno", "rozdzieln"],
                 ["po czasowniku", "na końcu", "na koncu", "przed czasownikiem"],
             ]),
             solution='Forma „bym zrobiła” vs „bym zrobił” różni się RODZAJEM (żeński vs męski) — cząstka `-bym` sama nie niesie rodzaju, robi to imiesłów. Zapis: po CZASOWNIKU cząstkę pisze się ŁĄCZNIE („zrobiłbym”), a gdy stoi PRZED czasownikiem — OSOBNO („bym zrobił”). Cząstka odmienia się przez OSOBY (bym, byś, by, byśmy, byście), czyli jest ruchomą końcówką osobową, a nie formą rodzajową.',
             expect="Rodzaj niesie imiesłów, nie -bym; po czasowniku łącznie, przed — osobno; -bym odmienia się przez osoby.")
]


def fill() -> None:
    register(_T)
