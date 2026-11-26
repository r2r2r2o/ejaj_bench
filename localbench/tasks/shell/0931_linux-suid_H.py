"""linux-suid — Pułapka: bit setuid

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="linux-suid", domain="linux", difficulty=3, lang="pl", tags=["edge"],
         title="Pułapka: bit setuid",
         prompt=("Co robi bit setuid na pliku wykonywalnym i dlaczego bywa niebezpieczny? "
                 "Podaj jeden przykład legalnego zastosowania. Format: trzy zdania."),
         max_tokens=400,
         evaluator=kw([("setuid", ["setuid", "suid", "właściciela", "wlasciciela", "uid właściciela",
                                   "uid wlasciciela"]),
                       ("ryzyko", ["eskalacj", "uprawnie", "root", "niebezpieczn", "podatno", "wykorzyst"]),
                       ("przykład", ["passwd", "sudo", "ping", "mount", "su "])]),
         expect="Program z setuid działa z uprawnieniami właściciela pliku (często roota) — błąd w nim "
                "pozwala na eskalację uprawnień. Przykład: `passwd` (musi pisać do /etc/shadow).")
]


def fill() -> None:
    register(_T)
