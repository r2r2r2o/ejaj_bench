"""linux-dysk — Linux: zajętość dysku

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="linux-dysk", domain="linux", difficulty=1, lang="pl", title="Linux: zajętość dysku",
         prompt=("Dysk jest pełny, ale `du -sh *` nie pokazuje dużych plików. Podaj 3 rzeczy do sprawdzenia "
                 "(np. usunięte-ale-otwarte pliki, inny mount) — po jednym punkcie na linię, z poleceniem."),
         max_tokens=400,
         evaluator=kw([("usunięte otwarte", ["deleted", "usunięt", "usuniet", "lsof", "otwart"]),
                       ("mount/inne systemy", ["df -h", "mount", "inny system", "tmpfs", "overlay"]),
                       ("dziennik/inode", ["inode", "df -i", "journal", "journald", "log"])]),
         expect="(1) `lsof +L1` — pliki usunięte, ale trzymane przez proces; (2) `df -h` / `findmnt` — pełny "
                "może być inny montowany system; (3) `df -i` (wyczerpane inody) i `journalctl --disk-usage`.")
]


def fill() -> None:
    register(_T)
