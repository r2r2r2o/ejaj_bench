"""prob-v-wariancja-iloczynu — Probabilistyka: wariancja iloczynu a niezależność (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='prob-v-wariancja-iloczynu', domain='probabilistyka',
             difficulty=4,
             tags=[],
             title='Probabilistyka: wariancja iloczynu a niezależność (V)',
             prompt='Dwie zmienne niezależne mają wariancje 4 i 9. Ktoś policzył wariancję iloczynu jako 36. Czy to poprawne i jaki jest wzór?',
             max_tokens=950,
             evaluator=must_have([
                 ['nie jest poprawne', 'nie jest poprawne', 'to nie jest poprawne'],
                 ['e[x', 'e[x²', 'e[x^2'],
                 ['e[x²]', 'e[x2]', 'średnich zero', 'srednich zero'],
                 ['61', '16 + 9'],
             ]),
             solution='Nie, to NIE JEST POPRAWNE. Wariancja iloczynu nie jest iloczynem wariancji — ten wzór dotyczy sumy zmiennych niezależnych, nie iloczynu. Poprawny wzór dla niezależnych X i Y: Var(XY) = E[X²]·E[Y²] - (E[X]·E[Y])², a równoważnie Var(XY) = Var(X)·Var(Y) + Var(X)·(E[Y])² + Var(Y)·(E[X])². Przy średnich zero wzory upraszczają się do iloczynu wariancji, ale to szczególny przypadek. Dla wariancji 4 i 9 oraz średnich 1 i 2 wynik to 36 + 4·4 + 9·1 = 36 + 16 + 9 = 61, a nie 36. Wartość 36 to iloczyn wariancji — poprawny tylko przy zerowych średnich.',
             expect='Nie, to NIE JEST POPRAWNE.')
]


def fill() -> None:
    register(_T)
