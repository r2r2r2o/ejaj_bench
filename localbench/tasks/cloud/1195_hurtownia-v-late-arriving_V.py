"""hurtownia-v-late-arriving — Hurtownia: dane spóźnione (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="hurtownia-v-late-arriving", domain="hurtownia", difficulty=4, tags=["statyczna"],
             title="Hurtownia: dane spóźnione (very hard)",
             prompt=(
                 "Fakt dotarł trzy dni po zamknięciu okresu. Co się dzieje z kostką i jak "
                 "zaprojektować ładowanie, żeby raporty nie kłamały?"
             ),
             max_tokens=600,
             evaluator=must_have([
                 ['dopisać', 'dopisujemy', 'dopisac', 'uzupełniamy', 'uzupelniamy', 'wstawiamy'],
                 ['właściwego okresu', 'wlasciwego okresu', 'okresu sprzedaży', 'do okresu', 'data zdarzenia'],
                 ['przeliczen', 'przelicz', 'reproces', 'ponowne ładowanie', 'ponowne ladowanie'],
                 ['idempotent', 'idempotentn'],
                 ['flaga', 'oznacz', 'komunikat', 'informuj', 'nieostateczn'],
             ]),
             solution=(
                 "Fakt spóźniony trzeba DOPISAĆ do właściwego okresu (nie do dnia załadunku), więc "
                 "agregaty tego okresu przestają być prawdziwe — wymagają PRZELICZENIA (reprocessing) "
                 "dotkniętej partycji. Projektowo: ładowanie idempotentne, partycje przeliczalne, "
                 "a raporty po zamknięciu okresu powinny oznaczać, że dane mogą się zmienić "
                 "(flaga albo komunikat), aby odbiorca nie porównywał liczb z dwóch odczytów."
             ),
             expect="Dopisać do okresu + przeliczyć partycję + oznaczyć okres jako nieostateczny.")
]


def fill() -> None:
    register(_T)
