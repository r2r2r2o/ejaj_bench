"""windbg-h-watki-zakleszczenie — WinDbg: aplikacja stoi, a procesor jest bezczynny

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="windbg-h-watki-zakleszczenie", domain="windbg", difficulty=3,
             tags=["edge", "statyczna"],
             title="WinDbg: aplikacja stoi, a procesor jest bezczynny",
             prompt=(
                 "Program przestaje odpowiadać, ale procesor nie jest zajęty. Zrzut nie pokazuje "
                 "gorącej pętli. Wyjaśnij, jakiego rodzaju problem podejrzewać i jak go potwierdzić "
                 "w debuggerze."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["zakleszczen", "zakleszcz", "blokad", "zamek", "mutex", "semafor", "czeka"],
                 ["wątk", "watek", "stos", "ramk", "callstack", "stosy"],
                 ["czekan", "oczekiwan", "wait", "sleep", "bezczynn", "zawieszon"],
                 ["wszystkie", "każd", "kazd", "porownan", "porownan", "zależnośc", "zaleznosc", "cykl"],
             ]),
             solution=(
                 "Bezczynny procesor przy zawieszeniu wskazuje na CZEKANIE, nie na liczenie: "
                 "najczęściej ZAKLESZCZENIE na BLOKADACH (ZAMEK, MUTEX, SEMAFOR) albo czekanie na "
                 "operację, która nigdy się nie zakończy (oczekiwanie na WAIT, uśpienie, "
                 "synchroniczne wezwanie do zablokowanego zasobu). Potwierdzenie: przejrzeć "
                 "STOSY WSZYSTKICH WĄTKÓW (nie tylko bieżącego), znaleźć te w stanie "
                 "OCZEKIWANIA i sprawdzić, na czym CZEKAJĄ. Kluczowe jest PORÓWNANIE "
                 "ZALEŻNOŚCI: wątek A trzyma zamek, którego chce B, a B trzyma ten, którego chce "
                 "A — CYKL w grafie oczekiwań. Wniosek: przy zawieszeniu patrzy się na wszystkie "
                 "wątki naraz i szuka cyklu, a nie na jeden najgorętszy."
             ),
             expect="Czekanie na blokadach, nie gorąca pętla; przejrzeć stosy wszystkich wątków i znaleźć cykl zależności.")
]


def fill() -> None:
    register(_T)
