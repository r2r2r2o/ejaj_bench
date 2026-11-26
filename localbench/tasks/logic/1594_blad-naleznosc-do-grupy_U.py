"""blad-naleznosc-do-grupy — Wprowadzanie w błąd: dobór próby i porównanie średnich (ekstremalne)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="blad-naleznosc-do-grupy", domain="bledy", difficulty=5,
             title="Wprowadzanie w błąd: dobór próby i porównanie średnich (ekstremalne)",
             prompt=("W dwóch miastach zmierzono średni czas dojazdu. Miasto A: średnia 25 min "
                     "(10 000 osób), miasto B: średnia 35 min (200 osób z bogatej dzielnicy). "
                     "Burmistrz B mówi: „Jesteśmy gorsi, średnia 35 > 25”. Nazwij dwa błędy "
                     "metodologiczne w tym rozumowaniu i powiedz, jakich informacji o rozkładzie "
                     "brakuje, by porównanie było uczciwe."),
             max_tokens=600,
             evaluator=must_have([
                 # "200" jest w treści — wymagamy NAZWY błędu, nie przepisanej liczby
                 [["niereprezentatywn", "niereprezentacyjn", "obciazon", "obciążon",
                   "nie losow", "dobor", "dobór", "probabilistyczn"]],
                 # „z bogatej dzielnicy" JEST w treści — punkt wymaga oceny (to nie miasto)
                 [["wycinek", "segment", "nie cal", "nie cał", "nie reprezentuje miasta",
                   "tylko jedna dzielnica", "jedna dzielnica", "za mala proba", "za mała próba",
                   "nieporownywaln", "nieporównywaln"]],
                 [["agregac", "usrednian", "uśrednian", "srednia grup", "średnia grupowa", "samych przeciętn", "samych przecietn", "zmiennoś", "zmiennos", "niepewnoś", "niepewnos"]],
                 # „rozkład" JEST w treści zadania — punkt wymaga KONKRETU, czego brakuje
                 [["mediany", "kwartyl", "percentyl", "odchylenia standardow",
                   "odchylenie standardow", "histogram", "ogona", "ogona rozkladu",
                   "ksztalt rozkladu", "kształt rozkładu"]],
             ]),
             expect="Błąd 1: próba 200 osób z jednej dzielnicy nie reprezentuje miasta (błąd doboru, "
                    "nieporównywalne populacje). Błąd 2: porównywanie średnich z różnych populacji "
                    "bez rozkładu — średnia ukrywa ogon i wielkość próby. Brakuje mediany/kwantylów, "
                    "odchylenia i porównania tych samych typów obszarów.",
             solution="(1) Próba 200 osób z bogatej dzielnicy to nie miasto — błąd doboru, "
                      "nieporównywalne populacje. (2) Porównanie samych średnich bez rozkładu to "
                      "ograniczenie uśredniania: średnia nie mówi, jak wygląda ogon ani niepewność. Brakuje "
                      "mediany, kwartylów, odchylenia standardowego i porównania jednorodnych "
                      "obszarów.")
]


def fill() -> None:
    register(_T)
