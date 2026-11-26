"""tool-h-ssh-klucz-uprawnienia — Narzędzia: odmowa klucza SSH

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="tool-h-ssh-klucz-uprawnienia", domain="narzedzia", difficulty=3, tags=["edge", "statyczna"],
             title="Narzędzia: odmowa klucza SSH",
             prompt=(
                 "Połączenie z kluczem kończy się odmową, choć klucz publiczny jest u celu. "
                 "Wskaż najczęstsze przyczyny po stronie uprawnień i konfiguracji."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["0600", "600", "400"],
                 ["0700", "700"],
                 ["uprawnieni", "chmod", "tryb"],
                 ["verbose", "-vvv", "log", "diag"],
             ]),
             solution=(
                 "Najczęstsza przyczyna: plik klucza prywatnego ma zbyt szerokie UPRAWNIENIA — "
                 "musi być `0600` (albo `0400`), a katalog `~/.ssh` w trybie `0700`. Druga: zły "
                 "właściciel pliku. Trzecia: agent podstawia inny klucz niż myślisz, więc serwer "
                 "odrzuca ofertę. Czwarta: `~/.ssh/authorized_keys` ma zły tryb albo zły właściciel "
                 "po stronie docelowej. Diagnostyka zawsze przez tryb `-vvv`, który pokazuje, "
                 "które klucze były oferowane i na jakim etapie uwierzytelnianie padło."
             ),
             expect="0600 na kluczu, 0700 na katalogu; -vvv pokazuje oferowane klucze.")
]


def fill() -> None:
    register(_T)
