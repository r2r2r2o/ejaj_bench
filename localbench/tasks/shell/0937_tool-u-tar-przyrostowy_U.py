"""tool-u-tar-przyrostowy — Narzędzia: archiwizacja przyrostowa

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="tool-u-tar-przyrostowy", domain="narzedzia", difficulty=5,
             title="Narzędzia: archiwizacja przyrostowa",
             prompt=(
                 "Korzystasz z GNU tar i --listed-incremental. Potrzebujesz kopii katalogu robionej cyklicznie, tak by druga kopia zawierała tylko "
                 "zmiany. Opisz mechanizm i pułapki."
             ),
             max_tokens=1350,
             evaluator=must_have([
                 ["poziom", "level", "przyrost"],
                 ["snapshot", "plik stanu", "lista", "-g"],
                 ["pełn", "pełna", "baseline", "bazow"],
                 ["usunięt", "skasowan", "znikn", "nie odtwarza"],
                 ["ścieżk", "bezwzględn", "względn", "powtarzaln"],
                 ["uprawnieni", "właściciel", "root", "atrybut"],
             ]),
             solution=("GNU tar --listed-incremental używa pliku snapshot do ustalania zmian od pełnej kopii. "
                       "Odtwarzaj pełną kopię i kolejne przyrosty w odpowiedniej kolejności, w osobnym katalogu. "
                       "Podczas przyrostowego odtwarzania metadane katalogu mogą spowodować usunięcie plików, "
                       "które zniknęły ze źródła, także innych plików w katalogu docelowym — zachowaj ostrożność. "
                       "Utrzymuj spójne ścieżki, uprawnienia i właścicieli; regularnie testuj odtwarzanie."),
             expect="GNU tar: pełna kopia, snapshot i przyrosty; odtwarzanie w kolejności może usuwać pliki; ścieżki i uprawnienia.")
]


def fill() -> None:
    register(_T)
