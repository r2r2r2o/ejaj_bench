"""gcp-v-limity-kwoty — GCP: skalowanie zatrzymało się na dwudziestej instancji

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="gcp-v-limity-kwoty", domain="gcp", difficulty=4,
             tags=["statyczna"],
             title="GCP: skalowanie zatrzymało się na dwudziestej instancji",
             prompt=(
                 "Automatyczne skalowanie stanęło na dwudziestu instancjach, choć obciążenie "
                 "rośnie dalej i konfiguracja pozwala na dwieście. Wyjaśnij, gdzie szukać "
                 "ograniczenia i jak je zdjąć bezpiecznie."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["kwot", "quota", "limit", "przydział", "przydzial", "przydziel"],
                 ["projekt", "konto", "organizacj", "per projekt", "region"],
                 ["prośb", "prosb", "wniosek", "zwiększen", "zwiekszen", "podniesien"],
                 ["strefa", "stref", "region", "zasób", "zasob", "cpu", "adres", "dysk", "ile"],
             ]),
             solution=(
                 "Jedną z możliwych przyczyn jest LIMIT platformy: "
                 "KWOTA (quota) jest PRZYDZIELONA PER PROJEKT, REGION i TYP ZASOBU — procesory, "
                 "adresy, dyski, a nawet liczba instancji. Widać ją w konsoli monitoringu kwot. "
                 "Zdjęcie: złożyć WNIOSEK o ZWIĘKSZENIE dla konkretnego zasobu w konkretnym "
                 "regionie i poczekać na akceptację. Inny REGION może mieć osobną pulę, "
                 "ale STREFY tego samego regionu współdzielą kwotę regionalną; zmiana strefy "
                 "może pomóc przy braku fizycznej pojemności. Warto sprawdzić, "
                 "czy nie wyczerpał się ADRES IP albo DYSK, bo one mają osobne limity, i "
                 "zostawić zapas na skalowanie w górę w godzinach szczytu."
             ),
             expect="Kwota per projekt/region/zasób; wniosek o zwiększenie, ewentualnie inny region; zapas.")
]


def fill() -> None:
    register(_T)
