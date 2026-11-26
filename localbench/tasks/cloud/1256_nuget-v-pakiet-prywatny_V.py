"""nuget-v-pakiet-prywatny — NuGet: wewnętrzna biblioteka w publicznym kanale

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="nuget-v-pakiet-prywatny", domain="nuget", difficulty=4,
             tags=["statyczna"],
             title="NuGet: wewnętrzna biblioteka w publicznym kanale",
             prompt=(
                 "Firma ma prywatne biblioteki i obawia się, że trafią do publicznego kanału. "
                 "Opisz zasady bezpiecznego publikowania i kontroli, jakie trzeba mieć."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["wewnętrzn", "wewnetrzn", "feed", "rejestr", "kanał firmow", "kanal firmow"],
                 ["klucz", "token", "poświadczen", "poswiadczen", "uprawnie", "wąski zakres", "waski zakres"],
                 ["zewnętrzn", "zewnetrzn", "nuget.org", "przypadkow", "omyłk", "omylk", "publiczny kanał", "publiczny kanal"],
                 ["przegląd", "przeglad", "recenzj", "zatwierdz", "potok", "pipeline", "kontrola na wyjściu"],
                 ["prefiks", "nazw", "zarezerwowan", "identyfikator", "konwencj", "oznaczen"],
             ]),
             solution=(
                 "Trzy warstwy. (1) PUBLIKACJA tylko do PRYWATNEGO KANAŁU (WEWNĘTRZNEGO feedu), z KLUCZAMI o wąskim "
                 "ZAKRESIE (tylko zapis do tego kanału) i UPRAWNIENIAMI przypisanymi do "
                 "automatyzacji, nie do osób. (2) KONTROLA na wyjściu: publikacja wyłącznie z "
                 "POTOKU, który sprawdza, do jakiego kanału idzie, oraz PRZEGLĄD przed "
                 "wydaniem. (3) NAZWY: używać PREFIKSU firmowego i zarezerwować go w kanale "
                 "publicznym, żeby nikt nie opublikował pakietu podszywającego się pod wasz; "
                 "dodatkowo konwencja identyfikatorów i OZNACZEŃ ułatwia wykrycie pomyłki. "
                 "Częsty scenariusz awarii to przypadkowa publikacja z maszyny dewelopera — "
                 "dlatego klucz publiczny nie powinien w ogóle istnieć w środowisku, w którym "
                 "pracują ludzie. Warto też monitorować obcy kanał pod kątem nazw podobnych."
             ),
             expect="Prywatny kanał i wąskie klucze, kontrola w potoku i przegląd, prefiks nazw zarezerwowany publicznie.")
]


def fill() -> None:
    register(_T)
