"""linux-h-null-separator — Linux: nazwy plików z białymi znakami w potoku

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="linux-h-null-separator", domain="linux", difficulty=3, tags=["edge", "statyczna"],
             title="Linux: nazwy plików z białymi znakami w potoku",
             prompt=(
                 "Skrypt przetwarza listę plików przez potok i gubi część z nich, gdy w nazwie jest "
                 "spacja albo znak nowej linii. Wyjaśnij przyczynę i podaj poprawkę."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["zero", "-0", "-z", "null"],
                 ["rozdziela", "separator", "ogranicznik"],
                 ["spacj", "nowej linii", "biale znaki", "białych znaków"],
                 ["xargs", "read", "while"],
             ]),
             solution=(
                 "Domyślnie narzędzia rozdzielają rekordy znakiem nowej linii, więc nazwa ze spacją "
                 "przechodzi w całości, ale nazwa z nową linią rozpada się na kawałki — a `xargs` "
                 "dodatkowo sam dzieli argumenty po spacjach. Poprawka: użyć separatora ZERO "
                 "(`find -print0`, `grep -Z`, `sort -z`) i czytać go przez `xargs -0` albo pętlę "
                 "`while IFS= read -r -d '' plik`. Wtedy separatorem jest bajt zerowy, którego w "
                 "nazwie pliku być nie może, więc każda nazwa zostaje jednym rekordem."
             ),
             expect="Separator NUL: find -print0, xargs -0, read -d ''.")
]


def fill() -> None:
    register(_T)
