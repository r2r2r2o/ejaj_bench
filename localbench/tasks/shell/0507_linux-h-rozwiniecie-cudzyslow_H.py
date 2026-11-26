"""linux-h-rozwiniecie-cudzyslow — Linux: cudzysłowy a rozwijanie wzorca

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="linux-h-rozwiniecie-cudzyslow", domain="linux", difficulty=3, tags=["edge", "statyczna"],
             title="Linux: cudzysłowy a rozwijanie wzorca",
             prompt=(
                 "Zmienna zawiera wzorzec z gwiazdką. Po podstawieniu raz gwiazdka działa, a raz nie. "
                 "Wyjaśnij, od czego to zależy, i jak wymusić jedno zachowanie."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["podwójn", "double quote"],
                 ["nie rozwija", "dosłown", "literaln", "bez rozwijania"],
                 ["glob", "rozwijani", "wzorc", "gwiazdk"],
                 ["eval", "bash -c", "bez cudzysłowu", "poza cudzysłowem"],
             ]),
             solution=(
                 "W PODWÓJNYCH cudzysłowach podstawiona zmienna jest traktowana DOSŁOWNIE — gwiazdka "
                 "zostaje znakiem gwiazdki i nie działa jako GLOB, bo rozwijanie wzorca nie obejmuje "
                 "wyniku podstawienia. Bez cudzysłowów albo przez `eval` / `bash -c` wynik "
                 "podstawienia jest ponownie analizowany i gwiazdka zaczyna pasować do nazw plików. "
                 "Stąd reguła: cytuj zmienne zawsze, a gdy naprawdę chcesz rozwinąć wzorzec — "
                 "przekaż go osobnym argumentem i pozwól powłoce rozwinąć go przed wywołaniem."
             ),
             expect="W cudzysłowach brak globu; bez nich (albo przez eval) wzorzec się rozwija.")
]


def fill() -> None:
    register(_T)
