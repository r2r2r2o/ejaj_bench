"""logo-v-pozycja-koncowa — Logo: pozycja i kierunek po dwóch ruchach

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="logo-v-pozycja-koncowa", domain="logo", difficulty=4,
             title="Logo: pozycja i kierunek po dwóch ruchach",
             prompt=(
                 "Żółw startuje w początku układu, patrząc w górę ekranu. Idzie sto jednostek, "
                 "skręca w prawo o dziewięćdziesiąt stopni i idzie pięćdziesiąt. Podaj współrzędne "
                 "końcowe i zwrot."
             ),
             max_tokens=600,
             # F0438: krotka (50, 100) już podaje x i y — osobne grupy x=/y=
             # żądały duplikatów. (Bez „w prawo" w g2: prompt zawiera skręt.)
             evaluator=must_have([
                 ["(50, 100)", "(50,100)", "50, 100", "x = 50", "x=50",
                  "y = 100", "y=100"],
                 ["wschód", "wschod", "90 stopni w prawo", "east"],
                 ["kierunek", "zwrot", "patrzy"],
             ]),
             solution=(
                 "Pierwszy ruch idzie w górę, więc y rośnie: y = 100, x zostaje 0. Skręt w prawo o "
                 "90 stopni ustawia żółwia na wschód (w prawo ekranu), więc drugi ruch zmienia "
                 "tylko x: x = 50. Pozycja końcowa to (50, 100), a kierunek to wschód. Uwaga: "
                 "gdyby skręt był w lewo, x byłoby ujemne."
             ),
             expect="(50, 100), patrzy na wschód.")
]


def fill() -> None:
    register(_T)
