"""vb-v-event-handles — VB.NET: zdarzenia i wyciek pamięci (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="vb-v-event-handles", domain="vbnet", difficulty=4, tags=["statyczna"],
             title="VB.NET: zdarzenia i wyciek pamięci (very hard)",
             prompt=(
                 "Klasa A subskrybuje zdarzenie klasy B przez `AddHandler`. Obiekty A są "
                 "zwalniane, ale pamięć rośnie.\n"
                 "a) Dlaczego obiekty nie są zwalniane?\n"
                 "b) Jak to naprawić?\n"
                 "c) Czym `Handles` różni się od `AddHandler`?\n"
                 "d) Jak sprawdzić, czy wyciek istnieje?"
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["referencj", "trzyma", "korze", "root", "delegat"],
                 ["removehandler", "odsubskryb", "odpinaj", "unsubscribe"],
                 ["deklaracj", "compile", "kompilator", "statyczn"],
                 ["profil", "pamię", "pamie", "leak", "dotmemory", "windbg"],
             ]),
             solution=(
                 'a) B (dłużej żyjący) trzyma delegat, a delegat REFERENCJĘ do A — więc '
                 'A jest osiągalne i GC go nie zwolni.\n'
                 'b) `RemoveHandler` przy zwalnianiu/wypisaniu, albo subskrypcja ze słabą '
                 'referencją (WeakEventManager), albo rozłączenie w Dispose.\n'
                 'c) `Handles` to deklaracja kompilacyjna (powiązanie przy kompilacji, '
                 'typowo dla WithEvents); `AddHandler` jest dynamiczny — można go dodać '
                 'i USUNĄĆ w runtime.\n'
                 'd) Sprawdzić profilerem pamięci (dotMemory, Windbg), liczyć wystąpienia '
                 'typów i sprawdzić ścieżki do korzenia GC.'
             ),
             expect="Delegat trzyma referencję; RemoveHandler; Handles kompilacyjny, AddHandler dynamiczny.")
]


def fill() -> None:
    register(_T)
