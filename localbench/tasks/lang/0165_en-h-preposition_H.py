"""en-h-preposition — English: dependent prepositions (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="en-h-preposition", domain="angielski", difficulty=3, tags=["edge", "statyczna"],
             title="English: dependent prepositions (hard)",
             prompt=(
                 "Uzupełnij: „I'm good ___ maths, depend ___ you, interested ___ art”. Wyjaśnij, dlaczego przyimki są tu problematyczne dla Polaków."
             ),
             max_tokens=500,
             evaluator=must_have([
                 ['good at', 'at maths'],
                 ['depend on', 'on you'],
                 ['interested in', 'in art'],
                 ['brak reguły', 'trzeba zapamiętać', 'zależne od słowa', 'idiomatyczn'],
             ]),
             solution=(
                 "Poprawnie: „good AT maths”, „depend ON you”, „interested IN art”. Przyimki "
                 "zależą od konkretnego słowa (dependent prepositions) i NIE DA SIĘ ich "
                 "wytłumaczyć regułą ani przełożyć z polskiego — trzeba zapamiętać całe zwroty. "
                 "To Idiomatyczne połączenia, dlatego Polak przekłada „zainteresowany sztuką” "
                 "dosłownie i wychodzi „interested with”."
             ),
             expect="at / on / in — zależne od słowa, idiomatyczne, do zapamiętania.")
]


def fill() -> None:
    register(_T)
