"""en-h-present-perfect-past — English: present perfect vs past simple (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="en-h-present-perfect-past", domain="angielski", difficulty=3, tags=["edge", "statyczna"],
             title="English: present perfect vs past simple (hard)",
             prompt=(
                 'Zdanie „I have seen him yesterday” jest niepoprawne. Wyjaśnij dlaczego i podaj dwie poprawne wersje z różnym znaczeniem.'
             ),
             max_tokens=500,
             evaluator=must_have([
                 ['określony czas', 'konkretny czas', 'finished time', 'zamknięty czas'],
                 ['saw him', 'past simple'],
                 ['have seen', 'present perfect'],
                 ['nie podano kiedy', 'bez czasu', 'nieokreślony', 'doświadczen'],
             ]),
             solution=(
                 "„Yesterday” wskazuje OKREŚLONY, zamknięty czas w przeszłości, a present perfect "
                 "nie łączy się z takimi określeniami. Poprawnie: „I saw him yesterday” (past "
                 "simple z konkretnym czasem). Gdy NIE PODANO KIEDY liczy się doświadczenie: „I "
                 "have seen him” — bez „yesterday”. Różnica: past simple = fakt w zamkniętym "
                 "czasie, present perfect = doświadczenie bez wskazania czasu."
             ),
             expect="Yesterday wyklucza present perfect; „saw” z czasem, „have seen” bez czasu.")
]


def fill() -> None:
    register(_T)
