"""wcf-v-instancja-stan — WCF: licznik w usłudze rośnie inaczej niż oczekiwano

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wcf-v-instancja-stan", domain="wcf", difficulty=4,
             tags=["statyczna"],
             title="WCF: licznik w usłudze rośnie inaczej niż oczekiwano",
             prompt=(
                 "Usługa trzyma licznik w prywatnym polu klasy i jego wartość zachowuje się "
                 "nieprzewidywalnie: raz narasta, a raz przy kolejnym żądaniu zaczyna się od zera. "
                 "Wyjaśnij, od czego zależy, jak długo żyje klasa obsługująca żądanie, i jak "
                 "utrzymać dane między wezwaniami."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["cykl", "życia", "zycia", "instancj", "obiekt"],
                 ["pojedyncz", "wielokrotn", "na wywołanie", "na sesj", "per call", "per session", "tryb"],
                 ["stan", "współdzielon", "wspoldzielon", "pole", "wspoldzielon", "trwa"],
                 ["zależnośc", "zaleznosc", "współbieżn", "wspolbiezn", "zamek", "blokad", "magazyn"],
             ]),
             solution=(
                 "To kwestia CYKLU ŻYCIA: usługa ma tryb INSTANCJOWANIA — obiekt na WYWOŁANIE, "
                 "obiekt na SESJĘ albo jeden WSPÓŁDZIELONY obiekt. Przy trybie na wywołanie każde "
                 "ŻĄDANIE dostaje nowy obiekt, więc POLA zerują się między wywołaniami; przy "
                 "współdzielonym to samo pole żyje długo, ale dostęp musi być bezpieczny "
                 "WSPÓŁBIEŻNIE (ZAMEK/BLOKADA), inaczej licznik gubi inkrementacje. Niezależnie "
                 "od trybu stan biznesowy należy trzymać w MAGAZYNIE zewnętrznym (baza, pamięć "
                 "podręczna współdzielona), a nie w polach usługi — wtedy nie zależy od ŻYCIA "
                 "obiektu i przetrwa restart. Wniosek: stan w polach to pułapka; trzeba jawnie "
                 "wybrać tryb i albo dodać synchronizację, albo przenieść ZALEŻNOŚĆ do magazynu."
             ),
             expect="Tryb instancjonowania (na wywołanie/na sesję/współdzielony) decyduje o polach; stan w magazynie i synchronizacja.")
]


def fill() -> None:
    register(_T)
