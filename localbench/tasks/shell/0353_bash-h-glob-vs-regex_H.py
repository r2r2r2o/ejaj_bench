"""bash-h-glob-vs-regex — Bash: glob a rozszerzone wzorce (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="bash-h-glob-vs-regex", domain="bash", difficulty=3, tags=["edge", "statyczna"],
             title="Bash: glob a rozszerzone wzorce (hard)",
             prompt=(
                 "Chcesz dopasować pliki kończące się na `.log` lub `.txt`. `ls *.log *.txt` "
                 "wywala błąd, gdy któryś wzorzec nic nie pasuje. Jak to rozwiązać bez błędu?"
             ),
             max_tokens=500,
             evaluator=must_have([
                 ["nullglob", "shopt", "glob null", "brak dopasowań nie jest błędem"],
                 ["failglob", "failglob", "błąd"],
                 ["find", "znajdź", "znajdz", "szukaj"],
                 ["extglob", "rozszerzon", "rozszerzony wzorzec", "+(", "@("],
             ]),
             solution=(
                 "Domyślnie niepasujący glob zostaje w poleceniu jako LITERAŁ (stąd błąd `ls`), "
                 "a nie znika. Włącz `shopt -s nullglob`, żeby niepasujący wzorzec dawał zero "
                 "argumentów. Alternatywy: `find` (nie zależy od globów powłoki) albo `extglob` "
                 "z jednym wzorcem `*.@(log|txt)`. `failglob` robi odwrotnie — wymusza BŁĄD, gdy "
                 "nic nie pasuje."
             ),
             expect="Niepasujący glob zostaje literałem; nullglob/find/extglob rozwiązują problem.")
]


def fill() -> None:
    register(_T)
