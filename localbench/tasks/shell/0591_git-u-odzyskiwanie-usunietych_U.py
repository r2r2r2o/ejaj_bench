"""git-u-odzyskiwanie-usunietych — Git: praca zniknęła po operacji przepisującej historię

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="git-u-odzyskiwanie-usunietych", domain="git", difficulty=5,
             title="Git: praca zniknęła po operacji przepisującej historię",
             prompt=(
                 "Po przeniesieniu na nową podstawę i czyszczeniu część gałęzi zniknęła. Opisz, "
                 "gdzie szukać i jak ocenić, czy praca jest jeszcze do uratowania."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["reflog", "log referencji"],
                 ["osiągaln", "unreachable", "nieosiągal"],
                 ["gc", "prune", "garbage", "wyczyszcz"],
                 ["fsck", "dangling", "wisząc"],
                 ["sha", "skrót", "hash"],
                 ["checkout", "branch", "przywróć"],
             ]),
             solution=(
                 "Ratunek zaczyna się od REFLOG, który przez kilkadziesiąt dni trzyma każdy ruch "
                 "wskaźnika — także commity, które wypadły z gałęzi. Znajdujesz tam SKRÓT i "
                 "odtwarzasz gałąź (`checkout`/`branch`). Drugie miejsce to commity OSIĄGALNE "
                 "jeszcze przez inne referencje, a trzecie — obiekty NIEOsiągalne, które widać przez "
                 "`fsck` jako DANGLING. One jednak są usuwane przez `gc`/`prune` (domyślnie po "
                 "dwóch tygodniach), więc im szybciej działasz, tym większa szansa. Gdy obiekt "
                 "zniknął z reflog i został wyczyszczony, nie ma czego odzyskiwać."
             ),
             expect="Reflog trzyma ruchy; potem fsck/dangling; gc może już wyczyścić.")
]


def fill() -> None:
    register(_T)
