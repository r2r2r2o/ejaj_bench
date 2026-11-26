"""git-u-repozytorium-czesciowe — Git: praca tylko na fragmencie dużego repozytorium

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="git-u-repozytorium-czesciowe", domain="git", difficulty=5,
             title="Git: praca tylko na fragmencie dużego repozytorium",
             prompt=(
                 "Projekt ma ogromny zbiór wersji i setki tysięcy ścieżek, a zespołowi wystarczy "
                 "jeden katalog. Opisz, jak zmniejszyć ilość ściąganych danych, i jakie to ma skutki."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["sparse", "wybiórcze", "częściow"],
                 ["partial clone", "filtr", "blob:none", "tree"],
                 ["na żądanie", "dociąg", "leniw", "przy pierwszym użyciu"],
                 ["niepełn", "brakuje", "niepełny klon", "dostęp"],
                 ["histor", "skrócon", "shallow", "głębokoś"],
                 ["narzędzi", "nie działa", "kompatybiln", "niekompatybiln"],
             ]),
             solution=(
                 "Dwa niezależne mechanizmy. SPARSE CHECKOUT ogranicza katalog roboczy do wybranych "
                 "ścieżek — reszta nie pojawia się na dysku, choć historia jest cała. PARTIAL CLONE "
                 "z filtrem (`--filter=blob:none`) nie pobiera treści plików od razu, tylko "
                 "DOCIĄGA je NA ŻĄDANIE przy pierwszym użyciu, co radykalnie zmniejsza transfer. "
                 "Trzecia opcja to SKRÓCONA historia (shallow), ale ona ogranicza dostęp do "
                 "przeszłości i psuje operacje, które jej potrzebują. Konsekwencje: narzędzia "
                 "przyzwyczajone do pełnego klonu mogą NIE DZIAŁAĆ albo działać wolno, a część "
                 "operacji wymaga połączenia z siecią."
             ),
             expect="Sparse checkout + partial clone z filtrem; shallow ogranicza historię.")
]


def fill() -> None:
    register(_T)
