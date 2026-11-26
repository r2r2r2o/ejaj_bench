"""androidsdk-u-macierz-mac — Android SDK: macierz wariantów w CI

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="androidsdk-u-macierz-mac", domain="androidsdk", difficulty=5,
             tags=["statyczna"],
             title="Android SDK: macierz wariantów w CI",
             prompt=(
                 "Potok ma budować cztery warianty produktu na trzech poziomach API. Opisz, jak "
                 "zorganizować macierz zadań, by nie budować wszystkiego wszędzie i nie utracić "
                 "pokrycia."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["macierz", "matrix", "równoleg", "rownoleg", "parallel"],
                 ["zależnoś", "zaleznos", "graf", "dag", "etap"],
                 ["cache", "podręczn", "podreczn", "artefakt", "współdziel"],
                 ["smoke", "test dymny", "krytyczn", "priorytet", "pełn", "pelen"],
                 ["emulator", "urządzen", "urządzen", "device", "api poziom"],
             ]),
             solution=(
                 "Nie budujemy pełnego iloczynu: dzielimy pracę na DAG ETAPÓW, gdzie kompilacja i "
                 "testy jednostkowe idą raz (na jednym poziomie API), a macierz EMULATORÓW dostaje "
                 "tylko warianty KRYTYCZNE i SMOKE-testy; pełna macierz uruchamiana nocą lub przed "
                 "wydaniem. Współdzielony CACHE ARTEFAKTÓW eliminuje powieloną kompilację, a wyniki "
                 "są RÓWNOLEGŁE z limitem współbieżności. Efekt: POKRYCIE zostaje, a liczba "
                 "zbędnych przebiegów spada."
             ),
             expect="DAG etapów, cache artefaktów, smoke na macierzy emulatorów, pełne nocą.")
]


def fill() -> None:
    register(_T)
