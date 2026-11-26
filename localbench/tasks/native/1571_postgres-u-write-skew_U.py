"""postgres-u-write-skew — PostgreSQL: dwa poprawne odczyty, niepoprawny wynik (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="postgres-u-write-skew", domain="postgres", difficulty=5,
             tags=["edge"],
             title="PostgreSQL: dwa poprawne odczyty, niepoprawny wynik (U)",
             prompt=(
                 "Reguła: co najmniej jeden lekarz musi być na dyżurze. Dwie transakcje sprawdzają "
                 "stan (widzą dwóch), każda zwalnia innego lekarza i każda zatwierdza. Po obu "
                 "dyżurów nie ma nikogo — choć każda transakcja osobno była poprawna. Wyjaśnij "
                 "zjawisko i napraw je."
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["write skew", "odchylenie zapisu", "write-skew", "anomalia zapisu"],
                 ["snapshot", "migawk", "izolacj", "repeatable read", "serializable"],
                 ["serializowaln", "serializ", "ssi", "konflikt", "serialization failure"],
                 ["zapisu", "zapis", "aktualizacj", "modyfikacj", "inny wiersz", "różne wiersze", "rozne wiersze"],
                 ["ponów", "ponow", "retry", "for update", "materializ", "blokad"],
             ]),
             solution=(
                 "To WRITE SKEW — anomalia zapisu: każda transakcja czyta ten sam SNATSHOT, "
                 "aktualizuje INNY WIERSZ, więc nie ma konfliktu zapisu, a mimo to łamany jest "
                 "warunek obejmujący oba wiersze. Poziom REPEATABLE READ (`snapshot isolation`) "
                 "tego NIE łapie, bo pilnuje tylko zapisu do tego samego wiersza. Naprawa: poziom "
                 "SERIALIZABLE (`serializable snapshot isolation`, SSI) — wykrywa konflikt "
                 "odczytu i przerwie jedną transakcję błędem `could not serialize access`, więc "
                 "aplikacja musi PONOWIĆ transakcję. Alternatywy: `SELECT … FOR UPDATE` na "
                 "wszystkich wierszach, których dotyczy warunek (BLOKADA jawna), albo "
                 "MATERIALIZACJA niezmiennika w osobnym wierszu, który się aktualizuje. Uczciwa "
                 "uwaga: samo zwiększenie izolacji bez obsługi PONOWIEŃ przenosi problem na "
                 "użytkownika."
             ),
             expect="Write skew — snapshot isolation nie wykrywa zapisu do różnych wierszy; "
                    "SERIALIZABLE + retry, albo FOR UPDATE na wszystkich istotnych wierszach.")
]


def fill() -> None:
    register(_T)
