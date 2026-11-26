"""rx-h-katastrofalny-backtracking — Regex: wzorzec, który się zawiesza

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="rx-h-katastrofalny-backtracking", domain="regex", difficulty=3, tags=["edge", "statyczna"],
             title="Regex: wzorzec, który się zawiesza",
             prompt=(
                 "Prosty z pozoru wzorzec zagnieżdżonych kwantyfikatorów zawiesza walidację na "
                 "długim napisie bez dopasowania. Wyjaśnij, i popraw."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["eksponencjaln", "wykładnicz", "katastrofaln"],
                 ["zagnieżdżon", "nested", "kwantyfikator w kwantyfikatorze"],
                 ["atomow", "possessive", "grupa bez cofania", "bez cofania", "negowana klasa", "[^", "usuń zagnieżdż", "usun zagniezdz", "bez zagnieżdż", "bez zagniezdz", "re2", "^a+$"],
             ]),
             solution=(
                 "To KATASTROFALNY backtracking: zagnieżdżone kwantyfikatory dają EKSPONENCJALNĄ "
                 "liczbę ścieżek, a przy braku dopasowania silnik próbuje ich wszystkie. Im dłuższy "
                 "napis, tym gorzej — zależność nie jest liniowa. Poprawki: zamienić wzorzec tak, by "
                 "nie było ZAGNIEŻDŻENIA (np. negowana klasa znaków zamiast `.*` w środku), użyć "
                 "grup ATOMOWYCH albo kwantyfikatorów POSESSIVE, które nie oddają znaków, a w "
                 "językach, gdzie to dostępne, włączyć limit czasu dopasowania jako siatkę "
                 "bezpieczeństwa."
             ),
             expect="Eksponencjalny backtracking; usunąć zagnieżdżenie lub użyć grup atomowych.")
]


def fill() -> None:
    register(_T)
