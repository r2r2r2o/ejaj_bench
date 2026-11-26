"""git-h-blokada-indeksu — Git: plik blokady i przerwana operacja

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="git-h-blokada-indeksu", domain="git", difficulty=3, tags=["edge", "statyczna"],
             title="Git: plik blokady i przerwana operacja",
             prompt=(
                 "Polecenie odmawia pracy komunikatem o istniejącym pliku blokady. Pokaż, jak "
                 "ustalić przyczynę i jak bezpiecznie wyjść z sytuacji."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["index.lock", "lock"],
                 ["proces", "działa", "równoległ", "inna sesja"],
                 ["edytor", "merge", "rebase", "przerwan"],
                 ["stash", "nie usuwaj", "sprawdź status", "backup"],
             ]),
             solution=(
                 "Plik `index.lock` tworzy każda operacja, która zmienia indeks — jeśli proces się "
                 "przerwał (albo EDYTOR został otwarty w trakcie `rebase`/`merge`), blokada "
                 "zostaje. Najpierw sprawdź, czy nie działa RÓWNOLEGŁY proces lub INNA SESJA: "
                 "dwa gity naraz to najczęstsza przyczyna, a skasowanie blokady psuje indeks. "
                 "Dopiero gdy masz pewność, że nic nie pracuje, usuń plik. Zanim to zrobisz, "
                 "obejrzyjstan i zrób `stash`/kopię, bo przerwana operacja mogła zostawić "
                 "niedokończone zmiany — NIE usuwaj ich bez sprawdzenia."
             ),
             expect="index.lock po przerwanej operacji; sprawdzić procesy, stash przed usunięciem.")
]


def fill() -> None:
    register(_T)
