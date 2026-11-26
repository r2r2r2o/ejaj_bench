"""cpp-v-uniewaznienie-iteratora — C++: iterator unieważniony w środku pętli (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="cpp-v-uniewaznienie-iteratora", domain="cpp", difficulty=4,
             tags=["edge"],
             title="C++: iterator unieważniony w środku pętli (V)",
             prompt=(
                 "Pętla przechodzi po `std::vector` i przy spełnieniu warunku usuwa element przez "
                 "`erase`. Po zmianie zbiór wyników jest niepoprawny, a czasem program się wywala. "
                 "Wyjaśnij, jaki kontrakt został złamany i jak to napisać poprawnie."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["unieważn", "uniewazn", "invalidat", "przestaje być ważn", "przestaje byc wazn"],
                 ["erase", "usuwan", "usunięc", "usuniec"],
                 ["przesun", "przenies", "realloc", "realokac", "zmiana rozmiaru", "elementy za"],
                 ["i++", "++i", "podwójn", "podwojn", "pominięt", "pominiety", "przeskocz"],
                 ["zwracan", "zwraca iterator", "wynik erase", "wartość zwrócon", "wartosc zwrocon"],
             ]),
             solution=(
                 "`erase` UNIEWAŻNIA iteratory: elementy ZA usuwanym PRZESUWAJĄ się o jedno miejsce "
                 "(a przy `realloc` przenosi się cały bufor), więc iterator wskazuje już inny "
                 "element. Pętla z `i++` po `erase` dodatkowo PRZESKAKUJE następny element — stąd "
                 "niepoprawny zbiór wyników, nie tylko wywrotka. Poprawnie: użyć WARTOŚCI "
                 "ZWRACANEJ przez `erase` (zwraca iterator na następny element) i nie robić `++` "
                 "w tym obrocie: `it = v.erase(it);`. Albo przejść od końca (`rbegin`, `erase` nie "
                 "psuje iteratorów przed bieżącym), albo `std::remove_if` + `erase`. To samo dotyczy "
                 "`push_back`, które przy realokacji unieważnia WSZYSTKIE iteratory i referencje. "
                 "Uwaga o mechanice: samo `++i` na WAŻNYM iteratorze to osobny błąd (POMINIĘTY "
                 "element, PRZESKOK), nie ubytek ważności — ITERATOR po `erase` traci ważność "
                 "(INVALIDAT), dopiero jego użycie jest PODWÓJNYM grzechem."
             ),
             expect="erase unieważnia iteratory i przesuwa elementy; i++ dodatkowo przeskakuje; "
                    "poprawnie it = v.erase(it) lub remove_if.")
]


def fill() -> None:
    register(_T)
