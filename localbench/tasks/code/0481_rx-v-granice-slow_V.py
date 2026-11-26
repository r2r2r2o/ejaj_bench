"""rx-v-granice-slow — Regex: dopasowanie całego słowa

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="rx-v-granice-slow", domain="regex", difficulty=4,
             title="Regex: dopasowanie całego słowa",
             prompt=(
                 "Wzorzec łapie fragment dłuższego słowa, choć miał łapać tylko samodzielne wyrazy. "
                 "Opisz mechanizm i różnice między podejściami."
             ),
             max_tokens=1250,
             evaluator=must_have([
                 ["granic", "boundary", "\\b"],
                 ["liter", "znak słow", "\\w"],
                 ["podkreśleni", "underscore", "_"],
                 ["unicode", "polski", "diakrytyk", "alfabet"],
                 ["alternatyw", "lookaround", "zerowej", "szerokości"],
             ]),
             solution=(
                 "Granica słowa to miejsce między znakiem SŁOWA a jego brakiem, przy czym do znaków "
                 "słowa należą LITERY, cyfry i PODKREŚLENIE — dlatego wzorzec bez granic łapie "
                 "fragment dłuższego wyrazu. Użycie `\\b` rozwiązuje większość przypadków, ale ma "
                 "dwie pułapki: po pierwsze w wielu silnikach domyślnie działa na zbiorze ASCII, "
                 "więc polskie DIAKRYTYKI traktuje jak znaki spoza słowa; po drugie podkreślenie "
                 "jest znakiem słowa, więc `foo_bar` to jedno słowo. Dokładniejsza alternatywa to "
                 "asercje zerowej SZEROKOŚCI (lookaround), które jawnie mówią, co ma być przed i po."
             ),
             expect="\\b = granica znaków słowa (litery, cyfry, _); Unicode i lookaround.")
]


def fill() -> None:
    register(_T)
