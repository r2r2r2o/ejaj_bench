"""debug-h-cichy-wyjatek — Debug: połknięty wyjątek (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="debug-h-cichy-wyjatek", domain="debug", difficulty=3, tags=["edge", "statyczna"],
             title="Debug: połknięty wyjątek (hard)",
             prompt=(
                 "Program kończy pracę z pustym wynikiem i bez błędu, choć dane wejściowe są złe. "
                 "W kodzie jest `except Exception: pass`. Jak diagnozować?"
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["połkni", "polkni", "polyka", "przechwytuje i milczy", "cicho", "tłumi", "tlumi"],
                 ["log", "logging", "traceback", "raises", "re-raise", "ponownie rzuc"],
                 ["wąsk", "wask", "konkretny wyjątek", "konkretny wyjatek", "typ wyjątku", "typu wyjątku"],
                 ["debugger", "breakpoint", "pdb", "print", "sledz", "śledź", "sledz"],
             ]),
             solution=(
                 "`except Exception: pass` POŁKNĄŁ wyjątek — program milczy i zwraca puste dane, "
                 "bo błąd został CICHO stłumiony. Diagnostyka: tymczasowo dodać `log`/`traceback` "
                 "albo `raise` (ponownie rzucić), żeby zobaczyć prawdziwą przyczynę; można też "
                 "ustawić breakpoint w `pdb` na wyjątku. Docelowo: łapać WĄSKIE typy wyjątków, a "
                 "nie `Exception`, i zawsze logować."
             ),
             expect="`except: pass` tłumi błąd; dodaj log/re-raise i łap wąskie typy.")
]


def fill() -> None:
    register(_T)
