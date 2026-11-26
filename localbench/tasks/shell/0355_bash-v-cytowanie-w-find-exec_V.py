"""bash-v-cytowanie-w-find-exec — Bash: `find -exec` a znak zachęty (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="bash-v-cytowanie-w-find-exec", domain="bash", difficulty=4, tags=["statyczna"],
             title="Bash: `find -exec` a znak zachęty (very hard)",
             prompt=(
                 "`find . -name '*.log' -exec rm {} \\;` działa, ale z `+` na końcu skrypt się "
                 "wywala przy dużej liczbie plików. Wyjaśnij różnicę i podaj bezpieczne użycie."
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["średnik", "srednik", ";;", "jedno wywołanie na plik", "osobno dla każdego"],
                 ["+", "plus", "wiele plików naraz", "batch", "partiami"],
                 ["argument", "limit", "arg max", "zbyt długa", "za długa", "e2big"],
                 ["xargs", "-n", "-0", "null"],
                 ["cytowanie", "cudzysłow", "cudzyslow", "spacj", "nazwy z"],
             ]),
             solution=(
                 "Z `\\;` polecenie jest wołane OSOBNO dla każdego pliku, z `+` — JEDNO wywołanie "
                 "z wieloma plikami naraz (partiami). To drugie jest szybsze, ale dobija do limitu "
                 "ARG_MAX („zbyt długa lista argumentów”, E2BIG). Bezpieczniej: `xargs -0` z "
                 "`-n` (porcje) albo `find -delete`; a przy nazwach ze spacjami trzeba pilnować "
                 "CYTOWANIA i używać `-print0`, żeby spacja nie rozbiła nazwy."
             ),
             expect="\\; = per plik, + = batch (ryzyko ARG_MAX); bezpieczniej xargs -0 lub -delete.")
]


def fill() -> None:
    register(_T)
