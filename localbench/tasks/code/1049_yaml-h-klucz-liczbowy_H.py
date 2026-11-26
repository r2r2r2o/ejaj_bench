"""yaml-h-klucz-liczbowy — YAML: klucze, które nie są stringami (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="yaml-h-klucz-liczbowy", domain="yaml", difficulty=3, tags=["edge", "statyczna"],
             title="YAML: klucze, które nie są stringami (hard)",
             prompt=(
                 "W YAML jest `on: [deploy]` i `1.0: wartosc`. Potem w kodzie `config['on']` rzuca "
                 "błąd. Wyjaśnij, co się dzieje."
             ),
             max_tokens=500,
             evaluator=must_have([
                 ["true", "boolean", "bool", "logicz"],
                 ["klucz", "klucze", "map"],
                 ["1", "float", "liczba", "number", "1.0"],
                 ["cudzysłow", "cudzyslow", "quote", "string"],
             ]),
             solution=(
                 "YAML 1.1 parsuje `on` jako BOOLEAN `true` (podobnie `yes`, `off`), więc klucz w "
                 "mapie to `True`, a nie `\"on\"`. Analogicznie `1.0` staje się kluczem LICZBOWY "
                 "(float 1.0), nie stringiem — to typowy problem w wersjach zadań/numerach. "
                 "Rozwiązanie: cytować klucze (`\"on\":`, `\"1.0\":`), żeby wymusić STRING."
             ),
             expect="on → True (bool), 1.0 → float; trzeba cytować klucze.")
]


def fill() -> None:
    register(_T)
