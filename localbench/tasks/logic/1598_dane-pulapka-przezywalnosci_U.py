"""dane-pulapka-przezywalnosci — Analiza danych: błąd przeżywalności (ekstremalne)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="dane-pulapka-przezywalnosci", domain="dane", difficulty=5,
             title="Analiza danych: błąd przeżywalności (ekstremalne)",
             prompt=("Po II wojnie analizowano samoloty, które wróciły z misji: najwięcej "
                     "przestrzelin było na skrzydłach i kadłubie, najmniej na jednostkach "
                     "napędowych. Zaproponowano wzmocnić skrzydła. Wyjaśnij, gdzie NAPRAWDĘ trzeba "
                     "wzmocnić, i dlaczego dane mówią odwrotnie, niż wyglądają — odwołaj się do "
                     "maszyn, których w próbce nie ma. Podaj nazwę błędu."),
             max_tokens=550,
             evaluator=must_have([
                 [["silnik", "silniki"]],
                 [["przezywalnosci", "przeżywalności", "survivorship", "ocalal", "ocalał",
                   "wracaj", "powracaj", "ktore wrocily", "które wróciły"]],
                 [["nie wrocily", "nie wróciły", "zestrzelon", "zestrzelone", "spadl", "spadł",
                   "rozbily", "rozbity"]],
             ]),
             expect="Wzmocnić SILNIKI. Próbka to samoloty, które WRÓCIŁY — te z trafionym silnikiem "
                    "nie wróciły, więc nie ma ich w danych. Brak przestrzelin na silnikach nie "
                    "znaczy „tam nie strzelają”, tylko „tam trafienie = brak powrotu”. "
                    "To błąd przeżywalności (survivorship bias).",
             solution="Wzmocnić silniki. Analizowano tylko samoloty, które wróciły — te trafione "
                      "w silnik spadły i nie ma ich w próbce. Brak przestrzelin na silnikach "
                      "oznacza, że takie trafienie jest śmiertelne. To błąd przeżywalności "
                      "(survivorship bias), klasyczny przykład Walda.")
]


def fill() -> None:
    register(_T)
