"""fiz-h-kwh-to-nie-kw — Fizyka: grzejnik 2 kW przez 3 h — kWh czy kW (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="fiz-h-kwh-to-nie-kw", domain="fizyka",
             difficulty=3, tags=["edge"],
             title="Fizyka: grzejnik 2 kW przez 3 h — kWh czy kW (H)",
             prompt=(
                 "Grzejnik ma moc 2 kW i pracuje 3 godziny. Student zapisał zużycie energii jako "
                 "„6 kW” i policzył koszt, mnożąc tę liczbę przez cenę za kilowatogodzinę. "
                 "Co pomylił i ile energii naprawdę zużył grzejnik?"
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["6 kwh", "6 kwh", "sześć kwh", "szesc kwh"],
                 ["moc", "energi"],
                 ["kilowatogodzin", "kwh to", "jednostk"],
                 ["mnożenie", "mnozenie", "iloczyn", "pomnoż", "pomnoz", "razy czas"],
             ]),
             solution=(
                 "Student pomylił MOC z ENERGIĄ. Moc (2 kW) mówi, jak szybko energia płynie; "
                 "energia to moc razy czas, więc 2 kW × 3 h = 6 kWh. Zapis „6 kW” jest błędem "
                 "jednostki: kW to jednostka mocy, a nie ilości energii, i nie da się jej "
                 "pomnożyć przez cenę za kilowatogodzinę — cena dotyczy KILOWATOGODZINY. "
                 "Poprawne obliczenie: mnożenie mocy przez czas daje 6 kWh (czyli ILOCZYN 2 × 3, "
                 "tylko z inną jednostką), a koszt to 6 × cena za 1 kWh. W jednostkach układu SI "
                 "6 kWh = 6 × 3,6 MJ = 21,6 MJ, bo 1 kWh = 3,6 MJ — i dopiero DŻUL (J) jest "
                 "jednostką energii. Praktyczny wniosek: liczba 6 jest poprawna, ale etykieta "
                 "„kW” zamienia wynik w bezsens, tak samo jak napisanie „jadę 90 km” o prędkości."
             ),
             expect="Moc ≠ energia: 2 kW × 3 h = 6 kWh (= 21,6 MJ), nie 6 kW.")
]


def fill() -> None:
    register(_T)
