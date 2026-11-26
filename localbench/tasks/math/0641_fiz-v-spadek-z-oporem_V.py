"""fiz-v-spadek-z-oporem — Fizyka: spadek z oporem powietrza (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="fiz-v-spadek-z-oporem", domain="fizyka", difficulty=4,
             tags=["edge"],
             title="Fizyka: spadek z oporem powietrza (V)",
             prompt=(
                 "Ciało spada z dużej wysokości. Bez oporu prędkość rosłaby bez końca; w powietrzu "
                 "zatrzymuje się na pewnej wartości. Wyjaśnij, dlaczego tak się dzieje, jaka siła "
                 "o tym decyduje i jak zmienia się przyspieszenie w czasie spadku."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["opór", "opor", "oporu powietrza", "opor powietrza"],
                 ["prędkości granicznej", "predkosci granicznej", "prędkość graniczn", "predkosc graniczn",
                  "terminal"],
                 ["proporcjonaln", "v^2", "v²", "kwadrat", "rośnie z prędkością", "rosnie z predkoscia",
                  "zależy od prędkości", "zalezy od predkosci"],
                 ["siła wypadkowa", "siła wypadkow", "wypadkowa", "równoważy", "rownowazy",
                  "równowag", "rownowag"],
             ]),
             solution=(
                 "W powietrzu działa OPÓR POWIETRZA rosnący z prędkością (w przybliżeniu jak v²). "
                 "Na początku przeważa ciężkość, więc ciało przyspiesza, ale im szybciej leci, tym "
                 "większy OPÓR — siła wypadkowa Maleje, więc PRZYSPIESZENIE też maleje i dąży do "
                 "ZERA. Gdy opór zrówna się z ciężkością, siły się RÓWNOWAŻĄ i ciało leci dalej ze "
                 "stałą PRĘDKOŚCIĄ GRANICZNĄ (terminal velocity) — nie przyspiesza już wcale. "
                 "Kluczowe: prędkość nie „zatrzymuje się”, tylko przestaje rosnąć; przyspieszenie "
                 "spada do zera, a nie prędkość."
             ),
             expect="Opór powietrza rośnie z prędkością; przyspieszenie maleje do zera przy "
                    "równowadze sił; prędkość dąży do prędkości granicznej.")
]


def fill() -> None:
    register(_T)
