"""azure-h-replikacja-a-odczyt-po-przelaczeniu — Azure: odzyskiwanie danych po awarii regionu (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="azure-h-replikacja-a-odczyt-po-przelaczeniu", domain="azure",
             difficulty=3, tags=["edge", "statyczna"],
             title="Azure: odzyskiwanie danych po awarii regionu (H)",
             prompt=("Aplikacja używa dysku zarządzanego Azure i konta Storage GRS. "
                     "Po awarii regionu przełączono ruch do innego regionu, lecz brakuje części plików. "
                     "Wyjaśnij osobno ograniczenia obu zasobów i wskaż plan odtworzenia."),
             max_tokens=950,
             evaluator=must_have([
                 ["lrs", "zrs"], ["asynchroniczn", "async", "opóźnien", "opoznien", "lag"],
                 ["failover", "przełączen", "przelaczen"],
                 ["kopia", "kopii", "backup", "site recovery", "snapshot"], ["rpo", "utrac", "brak ostatnich"]
             ]),
             solution=("Dyski zarządzane mają redundancję LRS lub ZRS, a nie tryb GRS; "
                       "odtworzenie w innym regionie wymaga osobnej usługi, np. Site Recovery "
                       "lub kopii zapasowej. Konto Storage GRS replikuje między regionami "
                       "asynchronicznie: failover może utracić ostatnie zapisy (RPO). "
                       "Replikacja nie zastępuje backupu; przetestuj odtworzenie i RPO/RTO."),
             expect="Managed disks: LRS/ZRS, nie GRS; odtworzenie przez kopię lub Site Recovery. "
                    "Storage GRS: asynchroniczne, failover i możliwa utrata danych (RPO); test backupu.")
]


def fill() -> None:
    register(_T)
