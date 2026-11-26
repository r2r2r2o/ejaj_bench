"""tool-ssh-klucze — Narzędzia: SSH — klucze i uprawnienia

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="tool-ssh-klucze", domain="narzedzia", difficulty=2, lang="pl",
         title="Narzędzia: SSH — klucze i uprawnienia",
         prompt=("Dlaczego klucz prywatny musi mieć uprawnienia 600 i co przechowuje `known_hosts`? "
                 "Format: dwa zdania."),
         max_tokens=350,
         evaluator=kw([("600", ["600", "tylko właściciel", "tylko wlasciciel", "chmod 600"]),
                       ("known_hosts", ["known_hosts", "klucz publiczny hosta", "odcisk", "fingerprint",
                                        "mitm", "man in the middle", "man-in-the-middle"])]),
         expect="600, bo SSH odmawia użycia klucza czytelnego dla innych (wyciek = przejęcie konta). "
                "`known_hosts` przechowuje klucze publiczne serwerów — chroni przed MITM.")
]


def fill() -> None:
    register(_T)
