"""stat-p-wartosc — Statystyka: p-value

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="stat-p-wartosc", domain="statystyka", difficulty=3, lang="pl", title="Statystyka: p-value",
         prompt=("Co dokładnie oznacza p = 0,03? Podaj poprawną interpretację i dwa najczęstsze błędne odczytania."),
         max_tokens=450,
         # F0441: grupy wymagały współwystępowania słów kluczowych — teza
         # posterior („H0 prawdziwa w 97%") dawała 1,0. Teraz: ogon warunkowy
         # na H0 + jawne odrzucenie obu błędnych odczytań + kontekst decyzji.
         evaluator=kw([("ogon warunkowy", ["ekstremaln", "skrajn", "zaobserwowania", "uzyskania",
                                            "lub bardziej", "co najmniej tak", "takich lub", "takiej lub",
                                            "gdy h0", "gdyby h0", "przy h0", "dane|h0"]),
                       ("odrzucenie posterior", ["nie oznacza", "nie znaczy", "nie jest prawdopodobieństwem",
                                                "nie jest prawdopodobienstwem", "błędne", "bledne",
                                                "odwraca", "nie mówi", "nie mowi"]),
                       ("odrzucenie efektu", ["nie mówi o wielkości", "nie mowi o wielkosci",
                                             "p nie mówi", "p nie mowi", "nie opisuje efektu",
                                             "nie mierzy efektu", "osobno policzyć", "osobno policzyc"]),
                       ("kontekst", ["alfa", "0,05", "0.05", "próg", "prog", "poziom istotności",
                                    "poziom istotnosci", "odrzuc", "decyzj"])]),
         expect="p = 0,03: gdyby H0 była prawdziwa, prawdopodobienstwo zaobserwowania (lub bardziej "
                "ekstremalnego) wyniku jest 3%. Błędne: „3% szans, że hipoteza jest prawdziwa” oraz „efekt "
                "jest duży/ważny” (p nie mówi o wielkości efektu). Przy alfa 0,05 odrzucamy H0, ale to "
                "decyzja proceduralna, nie miara prawdziwości hipotezy.")
]


def fill() -> None:
    register(_T)
