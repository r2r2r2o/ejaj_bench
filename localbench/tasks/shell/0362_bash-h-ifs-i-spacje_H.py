"""bash-h-ifs-i-spacje — Bash: IFS a spacje w nazwach plików (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='bash-h-ifs-i-spacje', domain='bash', difficulty=3, tags=["edge"],
             title='Bash: IFS a spacje w nazwach plików (H)',
             prompt='Pętla for f in $(ls *.txt) gubi pliki z odstępami w nazwie. Dlaczego i jak to naprawić?',
             max_tokens=900,
             evaluator=must_have([
                 ['ifs', 'rozdziela', 'dzieli na słowa', 'word splitting'],
                 ['glob', 'globowanie', 'nie dzieli nazw', 'podstaw glob'],
                 ['print0', 'find -print0', 'null', ' -d'],
                 ['mapfile', 'readarray', 'while read', 'xargs -0'],
             ]),
             solution="PRZYCZYNA: wynik $(ls *.txt) jest najpierw dzielony na słowa według IFS (domyślnie spacja, tabulator, nowa linia), a potem każdy kawałek podlega globowaniu. Plik „moj plik.txt” staje się dwoma elementami „moj” i „plik.txt”, a żaden z nich nie istnieje — pętla dostaje śmieci. Naprawa najprostsza: nie używaj ls, podstaw GLOB bezpośrednio w „for f in *.txt” — powłoka robi globowanie, ale NIE dzieli nazw na słowa. Gdy lista pochodzi z find, użyj „find . -name '*.txt' -print0” i „while IFS= read -r -d '' f”, albo mapfile -d ''; dla xargs odpowiednikiem jest -0. Reguła: dane (nazwy) i sterowanie nie mogą iść przez ten sam strumień tekstowy bez separatora, którego nie ma w danych.",
             expect="IFS dzieli wynik $(ls) na słowa, więc nazwy ze spacją pękają. Naprawa: glob bezpośrednio w for, a z find — -print0 + read -d ''/mapfile.")
]


def fill() -> None:
    register(_T)
