"""instr-h-liczba-a-slowo — Instrukcje: „dokładnie 5 słów” i granice liczenia (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="instr-h-liczba-a-slowo", domain="instrukcje", difficulty=3, tags=["edge", "statyczna"],
             title="Instrukcje: „dokładnie 5 słów” i granice liczenia (hard)",
             prompt=(
                 "Polecenie: „napisz dokładnie 5 słów, w tym odpowiedź”. Jak liczyć słowa i co "
                 "zrobić z interpunkcją?"
             ),
             max_tokens=500,
             evaluator=must_have([
                 ['białe znaki', 'biale znaki', 'separatorami', 'ciągi między', 'ciagi miedzy'],
                 ['nie dzieli', 'nie rozdziela', 'przyklejona', 'przylega', 'jedno słowo z kropką'],
                 ['łącznik', 'lacznik', 'dywiz', 'myślnik', 'myslnik'],
                 ['konwencj', 'jednoznaczn', 'sprawdzić przed', 'sprawdzic przed', 'ustalić regułę'],
             ]),
             solution=(
                 "Słowa liczy się po SEPARATORACH, czyli BIAŁE ZNAKI, a każde ciąg znaków "
                 "między spacjami to jedno słowo. INTERPUNKCJA przyklejona do słowa go nie "
                 "dzieli: „tak.” to jedno słowo, nie dwa. Wyjątkiem są ŁĄCZNIKI i MYŚLNIKI — "
                 "„biało-czerwony” bywa liczony jako jedno albo dwa słowa, zależnie od "
                 "konwencji, więc trzeba to ustalić. Najbezpieczniej: pisać tak, żeby LICZYĆ "
                 "można było jednoznacznie, i sprawdzić wynik przed wysłaniem."
             ),
             expect="Słowa po białych znakach; interpunkcja nie dzieli, łącznik bywa sporny.")
]


def fill() -> None:
    register(_T)
