"""msbuild-u-analiza-czasu-budowania — MSBuild: budowanie trwa dwadzieścia minut i nie wiadomo dlaczego

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="msbuild-u-analiza-czasu-budowania", domain="msbuild", difficulty=5,
             tags=["statyczna"],
             title="MSBuild: budowanie trwa dwadzieścia minut i nie wiadomo dlaczego",
             prompt=(
                 "Budowanie całego rozwiązania trwa bardzo długo. Opisz, jak znaleźć przyczynę w "
                 "sposób oparty na pomiarze, i jakie decyzje architektoniczne zwykle dają zysk."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["pomiar", "zmierz", "profil", "czas", "raport", "sumaryczn", "dziennik", "log"],
                 ["krok", "cel", "zadanie", "etap", "najdłuższ", "najdluzsz", "najwięcej", "najwiecej"],
                 ["przyrost", "inkrementaln", "pełn", "peln", "przebudow", "narzędzi", "narzedzi"],
                 ["projekt", "zależnośc", "zaleznos", "graf", "równoległ", "rownolegl", "podział", "podzial"],
                 ["kopiowan", "generowan", "narzędzi zewnętrzn", "narzedzi zewnetrzn", "nadmiar", "duplikacj"],
             ]),
             solution=(
                 "Najpierw POMIAR, nie domysł: szczegółowy RAPORT z czasem każdego CELU i "
                 "ZADANIA pokazuje, gdzie idzie czas; osobno mierzy się PRZYROSTOWE i PEŁNE "
                 "budowanie, bo mają różne przyczyny. Typowe zyski: (1) usunięcie NARZĘDZI "
                 "zewnętrznych uruchamianych bez potrzeby (generatory, kopiowanie, skrypty) — "
                 "często to one dominują; (2) poprawa PRZYROSTOWOŚCI — mniej pełnych przebudów, "
                 "poprawne deklaracje wejść i wyjść; (3) GRAF ZALEŻNOŚCI i podział na "
                 "komponenty, żeby nie budować wszystkiego przy zmianie w jednym miejscu; (4) "
                 "RÓWNOLEGŁOŚĆ — ale tylko przy poprawnych zależnościach; (5) odciążenie przez "
                 "CACHE i zdalne wykonywanie tych samych wejść. Decyzje architektoniczne: "
                 "mniejsze projekty o wąskich kontraktach, brak NAdmiarowych KOPIOWAŃ i "
                 "GENEROWANIA, przeniesienie ciężkich kroków poza ścieżkę deweloperską (na "
                 "serwer, w tło)."
             ),
             expect="Pomiar z raportem per cel, przyrostowe vs pełne, graf zależności i równoległość, zbędne narzędzia i kopiowanie.")
]


def fill() -> None:
    register(_T)
