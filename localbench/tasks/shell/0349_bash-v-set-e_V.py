"""bash-v-set-e — Bash: `set -e` i jego dziury (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="bash-v-set-e", domain="bash", difficulty=4, tags=["statyczna"],
             title="Bash: `set -e` i jego dziury (very hard)",
             prompt=(
                 "Skrypt ma `set -euo pipefail`, a jednak kończy się sukcesem mimo "
                 "błędu w środku.\n"
                 "a) Wymień dwie sytuacje, w których `set -e` NIE zadziała.\n"
                 "b) Dlaczego `potok | while` maskuje błąd?\n"
                 "c) Co robi `pipefail` i czego nie naprawia?"
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["jeśli", "if", "warunk", "&&", "||", "list", "lista"],
                 ["podpowłok", "subshell", "()", "pipeline", "potok"],
                 ["ostatni", "ostatniego", "ostatniej"],
                 ["pipefail", "kod wyjścia potoku"],
                 ["test", "warunk", "sprawdzani"],
             ]),
             solution=(
                 'a) `set -e` nie zadziała, gdy polecenie jest: (1) częścią warunku '
                 '(`if cmd`, `while cmd`, `cmd && x`, `cmd || x`) — błąd jest tam legalny; '
                 '(2) w podpowłoce lub w potoku, gdzie kod wyjścia nie propaguje się do '
                 'skryptu.\n'
                 'b) W potoku bez `pipefail` status potoku to status OSTATNIEGO polecenia '
                 '— `błędne | while` daje status `while`, więc błąd znika.\n'
                 'c) `pipefail` zwraca status ostatniego NIEPOWODZENIA w potoku. Nie '
                 'naprawia jednak poleceń w warunkach (`if`) ani podpowłok — tam nadal '
                 'trzeba sprawdzać ręcznie.'
             ),
             expect="if/&&/|| oraz podpowłoki maskują; pipefail bierze najgorszy status.")
]


def fill() -> None:
    register(_T)
