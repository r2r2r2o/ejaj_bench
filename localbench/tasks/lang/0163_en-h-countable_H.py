"""en-h-countable — English: countable vs uncountable quantifiers (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="en-h-countable", domain="angielski", difficulty=3, tags=["edge", "statyczna"],
             title="English: countable vs uncountable quantifiers (hard)",
             prompt=(
                 "Popraw zdanie: „She gave me many informations and few advices”. Wyjaśnij regułę "
                 "i podaj poprawną wersję."
             ),
             max_tokens=500,
             evaluator=must_have([
                 ["uncountable", "niepoliczaln", "mass noun", "countable"],
                 ["much information", "little information", "a lot of information", "some information"],
                 ["much advice", "little advice", "a piece of advice", "some advice"],
                 ["nie ma liczby mnogiej", "nie tworzy liczby mnogiej", "no plural", "nieodmienialn"],
             ]),
             solution=(
                 "Rzeczowniki „information” i „advice” są UNCOUNTABLE (niepoliczalne), więc nie "
                 "mają formy mnogiej i nie łączą się z „many”/„few”. Poprawnie: „much information”, "
                 "„little advice” albo „a lot of information”, „some advice”. Mówiąc o jednej "
                 "sztuce: „a piece of advice”. Reguła: przy niepoliczalnych używamy much/little/a "
                 "lot of — nie ma liczby mnogiej."
             ),
             expect="Information/advice są niepoliczalne: much/little, nie many/few; „a piece of advice”.")
]


def fill() -> None:
    register(_T)
