"""azure-v-funkcja-zimna — Azure: pierwsze wywołanie funkcji trwa kilka sekund

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="azure-v-funkcja-zimna", domain="azure", difficulty=4,
             tags=["statyczna"],
             title="Azure: pierwsze wywołanie funkcji trwa kilka sekund",
             prompt=(
                 "Bezserwerowa funkcja odpowiada w milisekundach, ale po okresie bezruchu "
                 "pierwsze wywołanie trwa kilka sekund. Wyjaśnij przyczynę i trzy różne "
                 "sposoby jej ograniczenia."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["zimn", "cold start", "uruchomien", "instancj", "nowa instancja"],
                 ["zależnoś", "zaleznos", "pakiet", "wczyt", "import", "bibliotek"],
                 ["plan", "premium", "dedykowan", "minimum instancji", "zawsze gotow", "gotow"],
                 ["ciepł", "ciepl", "keep warm", "ping", "podtrzym", "harmonogram"],
                 ["paczk", "warstw", "zmniejsz", "odchudz", "artefakt"],
             ]),
             solution=(
                 "Przyczyna to ZIMNY START: platforma musi przydzielić NOWĄ INSTANCJĘ, uruchomić "
                 "środowisko i WCZYTAĆ ZALEŻNOŚCI, zanim kod zacznie działać. Sposoby: (1) PLAN "
                 "z minimalną liczbą GOTOWYCH instancji (premium/dedykowany), które nie gasną; "
                 "(2) PODTRZYMYWANIE CIEPŁA — wywołanie z HARMONOGRAMU, żeby instancja nie "
                 "została zwolniona; (3) ODCHUDZENIE ARTEFAKTU: mniejszy PAKIET, mniej "
                 "ZALEŻNOŚCI, cache WARSTW — skraca się czas wczytywania. Pierwszy sposób jest "
                 "jedyny pewny; dwa pozostałe zmniejszają szansę, ale nie gwarantują."
             ),
             expect="Zimny start: alokacja i wczytanie zależności; gotowe instancje, podtrzymywanie, odchudzenie paczki.")
]


def fill() -> None:
    register(_T)
