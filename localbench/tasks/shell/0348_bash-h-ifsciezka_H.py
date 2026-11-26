"""bash-h-ifsciezka — Bash: `[ ]` a `[[ ]]` (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="bash-h-ifsciezka", domain="bash", difficulty=3, tags=["edge", "statyczna"],
             title="Bash: `[ ]` a `[[ ]]` (hard)",
             prompt=(
                 "Fragment: `if [ $x = \"a b\" ]; then ...`. Przy `x` równym `a b` skrypt "
                 "wywala `too many arguments`.\n"
                 "a) Jaki mechanizm powłoki za to odpowiada?\n"
                 "b) Jak to naprawić — dwie poprawki?\n"
                 "c) Jak zachowuje się alternatywna składnia nawiasów podwójnych?"
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["word splitting", "dzieleni", "dzieli"],
                 ["cudzysłów", "cudzyslow", "quote"],
                 ["[[", "podwójny nawias", "podwojny nawias"],
                 ["nie dzieli", "bez dzielenia", "nie ma dzielenia"],
             ]),
             solution=(
                 'a) Bez cudzysłowów `$x` jest dzielone na słowa (word splitting): '
                 '`a b` daje dwa argumenty, więc `[` dostaje cztery, nie trzy — stąd '
                 '`too many arguments`.\n'
                 'b) Poprawki: (1) ująć zmienną w cudzysłowy `[ "$x" = "a b" ]`, '
                 '(2) użyć `[[ $x = "a b" ]]`.\n'
                 'c) `[[ ]]` nie dzieli słów — nie potrzebuje cudzysłowów wokół zmiennej.'
             ),
             expect="Word splitting; $x w cudzysłowach albo [[ ]]; [[ ]] nie dzieli.")
]


def fill() -> None:
    register(_T)
