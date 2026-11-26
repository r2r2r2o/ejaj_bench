"""bash-h-kod-wyjscia-potoku — Bash: kod wyjścia potoku (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="bash-h-kod-wyjscia-potoku", domain="bash", difficulty=3, tags=["edge", "statyczna"],
             title="Bash: kod wyjścia potoku (hard)",
             prompt=(
                 "Skrypt sprawdza `if polecenie | grep wzor; then`, ale wynik jest zawsze "
                 "pozytywny. Wyjaśnij, czyj kod wyjścia widzi `if`."
             ),
             max_tokens=500,
             evaluator=must_have([
                 ['ostatniego polecenia', 'status ostatniego', 'prawostronn', 'rightmost'],
                 ['pierwszy niezerowy', 'pierwszy blad', 'pierwszy niezerowy status'],
                 ['pipefail', 'set -o pipefail'],
                 ['kod wyjscia', 'exit code', 'status potoku'],
             ]),
             solution=(
                 "W potoku status bierze się z OSTATNIEGO polecenia — tu z `grep`, a nie z tego "
                 "pierwszego. Jeśli chcesz status prawostronnego, ale wykrywać błąd wcześniejszego, "
                 "włącz `set -o pipefail`: wtedy potok zwraca pierwszy niezerowy status. Bez "
                 "`pipefail` `if` widzi tylko kod wyjścia `grep`."
             ),
             expect="Potok zwraca status ostatniego; pipefail daje pierwszy błąd.")
]


def fill() -> None:
    register(_T)
