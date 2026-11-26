"""en-h-false-friends — English: false friends in Polish-English pairs (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="en-h-false-friends", domain="angielski", difficulty=3, tags=["edge", "statyczna"],
             title="English: false friends in Polish-English pairs (hard)",
             prompt=("A student means ‘Aktualnie pracuję w Warszawie’ but writes "
                     "‘I actually work in Warsaw’. "
                     "Explain the mistake, give a suitable correction, name the lexical "
                     "phenomenon, and give one more Polish-English example."),
             max_tokens=550,
             evaluator=must_have([
                 ["actually", "actual"],
                 ["currently", "at present", "now"],
                 ["false friend", "false-friend", "fałszywy przyjaciel", "falszywy przyjaciel"],
                 ["eventually", "sympathetic", "eventual", "another pair", "inna para"],
             ]),
             solution=("Here `actually` normally means ‘in fact’, not Polish `aktualnie` "
                       "meaning `currently`. A suitable correction is ‘I currently work in Warsaw.’ "
                       "This is a false-friend lexical trap: similar forms need not share meanings. "
                       "Another example: English `eventually` means ‘in the end’, while Polish "
                       "`ewentualnie` can mean ‘possibly’ or ‘alternatively’."),
             expect="Currently/at present, not actually for aktualnie; false friends; another Polish-English pair.")
]


def fill() -> None:
    register(_T)
