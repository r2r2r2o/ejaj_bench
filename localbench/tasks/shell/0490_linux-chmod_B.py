"""linux-chmod — Linux: uprawnienia

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="linux-chmod", domain="linux", difficulty=1, lang="pl", title="Linux: uprawnienia",
         prompt=("Wyjaśnij `chmod 640 plik` — kto i co może (user/group/other, odczyt/zapis/wykonanie)? "
                 "Podaj dziesiętnie i binarnie. Maksymalnie 3 zdania."),
         max_tokens=300,
         evaluator=kw([("user rw-", ["rw-", "rwx", "czyta i pisze", "odczyt i zapis", "6 (u"]),
                       ("group r", ["grupa tylko czyta", "grupa czyta", "g: r--", "tylko odczyt", "tylko czyta"]),
                       ("other ---", ["reszta nic", "inni nic", "o: ---", "brak uprawnień", "brak uprawnien"])]),
         expect="640 = 6 (u: rw-) 4 (g: r--) 0 (o: ---). Właściciel czyta i pisze, grupa tylko czyta, reszta nic. "
                "Binarnie: 110 100 000.")
]


def fill() -> None:
    register(_T)
