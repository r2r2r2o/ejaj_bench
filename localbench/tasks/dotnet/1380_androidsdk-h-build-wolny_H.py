"""androidsdk-h-build-wolny — Android SDK: build trwa coraz dłużej

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="androidsdk-h-build-wolny", domain="androidsdk", difficulty=3,
             tags=["edge", "statyczna"],
             title="Android SDK: build trwa coraz dłużej",
             prompt=(
                 "Czas budowania projektu rósł z każdym miesiącem. Podaj, co sprawdzić i jakie "
                 "mechanizmy mają to skrócić."
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["cache", "podręczn", "podreczn", "bufor"],
                 ["konfiguracj", "configuration", "cache konfiguracj", "cache budowania"],
                 ["daemon", "demon", "jvm", "heap", "pamięć dla"],
                 ["inkrementaln", "incrementaln", "przyrostow"],
                 ["profil", "scan", "build scan", "raport", "pomiar"],
             ]),
             solution=(
                 "Najpierw POMIAR — BUILD SCAN/raport pokazuje, które zadania dominują. Typowe "
                 "przyczyny i naprawy: CACHE KONFIGURACJI i CACHE BUDOWANIA (configuration cache, "
                 "build cache) zamiast przeliczania wszystkiego; poprawnie ustawiony DAEMON JVM z "
                 "odpowiednim HEAP; pełne wykorzystanie kompilacji INKREMENTALNEJ (stałe "
                 "adnotacje, unikanie tasków, które zawsze są nieaktualne); ograniczenie liczby "
                 "wariantów produktu, bo każdy mnoży pracę."
             ),
             expect="Build scan, cache konfiguracji i budowania, daemon/heap, inkrementalność.")
]


def fill() -> None:
    register(_T)
