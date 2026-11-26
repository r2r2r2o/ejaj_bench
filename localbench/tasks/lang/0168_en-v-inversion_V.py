"""en-v-inversion — English: inversion after negative adverbials (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="en-v-inversion", domain="angielski", difficulty=4, tags=["statyczna"],
             title="English: inversion after negative adverbials (very hard)",
             prompt=(
                 "Zdanie „Never I have seen such a thing” jest błędne. Wyjaśnij regułę i podaj "
                 "poprawną formę oraz inne wyzwalacze tej konstrukcji."
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["inwersj", "inversion", "przestawienie", "szyk przestawny"],
                 ["never have i", "never have i seen", "have i seen"],
                 ["operator", "auxiliary", "czasownik posiłkowy", "do/does/did"],
                 ["hardly", "scarcely", "no sooner", "rarely", "seldom", "not only"],
             ]),
             solution=(
                 "Po przysłówku negacyjnym na początku zdania obowiązuje INWERSJA — operator "
                 "(czasownik posiłkowy) staje przed podmiotem: „Never HAVE I seen such a thing”. "
                 "Gdy nie ma operatora, wstawia się `do/does/did`: „Rarely DO I go there”. "
                 "Wyzwalacze: `hardly`, `scarcely`, `no sooner`, `seldom`, `not only`. To szyk "
                 "przestawny, nie zwykłe zdanie oznajmujące."
             ),
             expect="Never have I seen — inwersja z operatorem; także hardly/scarcely/no sooner/seldom.")
]


def fill() -> None:
    register(_T)
