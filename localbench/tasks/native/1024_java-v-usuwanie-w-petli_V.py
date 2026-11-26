"""java-v-usuwanie-w-petli — Java: usuwanie z listy w pętli kończy się wyjątkiem

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="java-v-usuwanie-w-petli", domain="java", difficulty=4,
             title="Java: usuwanie z listy w pętli kończy się wyjątkiem",
             prompt=(
                 "Pętla przechodząca po liście i usuwająca wybrane elementy kończy się błędem "
                 "modyfikacji współbieżnej. Wyjaśnij, skąd ta kontrola się bierze i podaj dwa "
                 "poprawne sposoby usuwania."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["licznik modyfikacj", "modcount", "wersj", "licznik zmian"],
                 ["iterator", "kursor", "przechodz", "następny element", "nastepny element"],
                 ["usuń przez iterator", "iterator.remove", "iteratora", "remove()"],
                 ["usuń jeśli", "removeif", "usuń wszystkie", "usun wszystkie", "kopia", "nowa lista"],
             ]),
             solution=(
                 "Iterator sprawdza LICZNIK MODYFIKACJI: lista podbija go przy każdej zmianie "
                 "struktury, a iterator zapamiętuje wartość z chwili utworzenia. Usunięcie "
                 "bezpośrednio z listy zmienia licznik, więc przy kolejnym kroku iterator "
                 "wykrywa rozjazd i rzuca wyjątek. Poprawnie: (1) USUWAĆ PRZEZ ITERATOR "
                 "(iterator.remove()) — wtedy oba liczniki idą razem; (2) REMOVEIF z warunkiem "
                 "albo przejść po KOPII i usuwać z oryginału. Trzeci wariant — indeks w dół od "
                 "końca — też działa, ale wymaga rozumienia przesuwania elementów."
             ),
             expect="Iterator porównuje licznik modyfikacji; usuwać przez iterator albo removeIf.")
]


def fill() -> None:
    register(_T)
