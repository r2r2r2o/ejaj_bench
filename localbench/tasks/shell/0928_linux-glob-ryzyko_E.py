"""linux-glob-ryzyko — Pułapka: glob i rm

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="linux-glob-ryzyko", domain="linux", difficulty=2, lang="pl", tags=["edge"],
         title="Pułapka: glob i rm",
         prompt=("Dlaczego `rm *.log` bywa niebezpieczne, gdy katalog jest dokładnie określony przez "
                 "zmienną (np. `rm $DIR/*.log`)? Podaj bezpieczniejszy wariant. Format: dwa zdania + polecenie."),
         max_tokens=400,
         evaluator=kw([("pusta zmienna", ["pust", "nieustawion", "brak zmiennej", "set -u", "${dir:?",
                                          "cudzysłow", "cudzyslow", "glob"]),
                       ("bezpieczniej", ["find", "-delete", "-maxdepth", "nullglob", "test -d", "&& "])]),
         expect="Bez cudzysłowów i przy pustej zmiennej `$DIR` glob rozwinie się w katalog bieżący "
                "(albo w ścieżkę główną). Bezpieczniej: `${DIR:?brak}` w cudzysłowach albo "
                "`find \"$DIR\" -maxdepth 1 -type f -name '*.log' -delete`.")
]


def fill() -> None:
    register(_T)
