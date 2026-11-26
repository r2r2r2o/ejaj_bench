"""tool-umask — Pułapka: umask a uprawnienia nowych plików

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import nums_all

_T: list[Task] = [
    Task(key="tool-umask", domain="narzedzia", difficulty=3, lang="pl", tags=["edge"],
         title="Pułapka: umask a uprawnienia nowych plików",
         prompt=("Przy `umask 022` jakie uprawnienia (ósemkowo) dostanie nowy plik utworzony przez program "
                 "z domyślnym 666, a jaki nowy katalog (777)? Format: `plik: X, katalog: Y`."),
         max_tokens=350,
         evaluator=nums_all([644, 755], labels=[["plik", "katalog"]]),
         expect="plik: 644, katalog: 755 (666 & ~022 = 644; 777 & ~022 = 755).")
]


def fill() -> None:
    register(_T)
