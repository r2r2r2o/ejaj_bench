"""edge-falsy-zero — Edge case: falsy zero w JS

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw
from localbench.tasks._internal.shard07_review import zero_fallback

_T: list[Task] = [
    Task(key="edge-falsy-zero", domain="javascript", difficulty=3, lang="pl", tags=["edge"],
         title="Edge case: falsy zero w JS",
         prompt=("Funkcja `getCount(cfg)` ma zwrócić `cfg.count`, a jeśli brak — 0. Dlaczego `return cfg.count || 10` "
                 "jest błędne, gdy count może być 0? Podaj poprawną wersję z `??`.\nKod w ```js."),
         max_tokens=350,
         evaluator=zero_fallback(kw([("falsy", ["falsy", "0 jest", "zero jest", "0 ||", "traktuje 0", "0 jako brak", "0 jako falsy"]),
                       ("nullish", ["??", "null", "undefined"]), ("poprawka", ["cfg.count ??", "count ??"])])),
         expect="`||` traktuje 0 jako falsy i zwraca 10. Poprawnie: `return cfg.count ?? 0;`")
]


def fill() -> None:
    register(_T)
