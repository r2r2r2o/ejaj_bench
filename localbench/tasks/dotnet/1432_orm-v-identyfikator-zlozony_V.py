"""orm-v-identyfikator-zlozony — ORM: encja z kluczem złożonym nie zapisuje się poprawnie

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="orm-v-identyfikator-zlozony", domain="orm", difficulty=4,
             tags=["statyczna"],
             title="ORM: encja z kluczem złożonym nie zapisuje się poprawnie",
             prompt=(
                 "Encja ma identyfikator składający się z dwóch kolumn; zapis i sprawdzanie "
                 "tożsamości zachowują się nieoczekiwanie. Wyjaśnij, co trzeba zdefiniować w "
                 "takim przypadku."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["klucz złożon", "klucz zlozon", "złożon", "zlozon", "composite", "kilku kolumn"],
                 ["równośc", "rownosc", "hashcode", "equals", "porównan", "porownan"],
                 ["generowan", "nadawan", "ręczn", "reczn", "auto", "identity", "sekwencj"],
                 ["kolekcj", "mapowan", "relacj", "identyfik", "wartości", "wartosci"],
             ]),
             solution=(
                 "Klucz ZŁOŻONY wymaga jawnego zdefiniowania, co go tworzy, oraz RÓWNOŚCI i "
                 "SKRÓTU obejmujących wszystkie jego kolumny — inaczej porównanie w kolekcjach i "
                 "sprawdzanie tożsamości działa niepoprawnie. Druga sprawa: klucz złożony "
                 "zwykle jest NADANY, a nie GENEROWANY przez magazyn, więc encja musi go mieć już "
                 "przy tworzeniu. Trzecia: jeśli klucz złożony zawiera powiązanie z inną encją, "
                 "trzeba je jawnie zmapować, a przy kolekcjach używać identyfikatora złożonego w "
                 "definicji relacji. Uwaga praktyczna: klucze złożONE z danych biznesowych są "
                 "kłopotliwe — gdy wartość się zmienia, zmienia się tożsamość; lepiej używać "
                 "sztucznego klucza i unikalnego ograniczenia na danych, chyba że model wymaga "
                 "inaczej."
             ),
             expect="Zdefiniować składniki klucza, równość i skrót; klucz nadawany, mapowanie relacji; sztuczny klucz zwykle lepszy.")
]


def fill() -> None:
    register(_T)
