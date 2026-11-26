"""kt-h-funkcja-rozszerzajaca — Kotlin: własna funkcja dla typu nie jest widoczna w innym pliku

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="kt-h-funkcja-rozszerzajaca", domain="kotlin", difficulty=3,
             tags=["edge"],
             title="Kotlin: własna funkcja dla typu nie jest widoczna w innym pliku",
             prompt=(
                 "W jednym pliku działa wywołanie funkcji, która wygląda jak metoda obcego "
                 "typu, w innym ten sam kod się nie kompiluje. Wyjaśnij regułę widoczności i "
                 "jak to naprawić."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["import", "importow", "wciągn", "wciagn", "wciągnięc", "wciagniec"],
                 ["rozszerzen", "extension", "dopis", "dodatkow", "obca funkcja"],
                 ["statyczn", "nie modyfikuje", "nie zmienia klasy", "nie dodaje do typu", "nie jest członkiem", "nie jest czlonkiem"],
                 ["pakiec", "moduł", "modul", "kompilacj", "deklaracj"],
             ]),
             solution=(
                 "Funkcja ROZSZERZAJĄCA to zwykła funkcja najwyższego poziomu z dodatkowym "
                 "parametrem odbiorcy — nie jest członkiem typu i nie trafia do jego "
                 "definicji. Widzi ją tylko ten plik, do którego została WCIĄGNIĘTA przez "
                 "IMPORT; w innych PLIKACH trzeba ją JAWNIE IMPORTować (albo trzymać w tym "
                 "samym PAKIECIE). Kolejna konsekwencja: rozszerzenie jest rozstrzygane STATYCZNIE i "
                 "NIE modyfikuje klasy — nie da się nim przesłonić istniejącej metody, a przez "
                 "referencję typu bazowego wywoła się wersja zadeklarowana dla tego typu."
             ),
             expect="Rozszerzenie to funkcja zewnętrzna wymagająca importu; rozstrzygana statycznie, nie zmienia klasy.")
]


def fill() -> None:
    register(_T)
