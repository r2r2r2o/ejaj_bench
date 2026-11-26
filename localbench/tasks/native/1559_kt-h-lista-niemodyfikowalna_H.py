"""kt-h-lista-niemodyfikowalna — Kotlin: lista tylko do odczytu zmienia zawartość

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="kt-h-lista-niemodyfikowalna", domain="kotlin", difficulty=3,
             tags=["edge"],
             title="Kotlin: lista tylko do odczytu zmienia zawartość",
             prompt=(
                 "Funkcja zwraca kolekcję deklarowaną jako nieedytowalna, a wołający dodaje do "
                 "niej element i to działa. Wyjaśnij różnicę i jak zabezpieczyć zwracaną "
                 "kolekcję."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["widok", "tylko do odczytu", "read only", "interfejs", "brak metod", "zestaw metod"],
                 ["rzutowan", "rzutowanie", "rzutowac", "cast", "rzut"],
                 ["kopia", "kopi", "toList", "nowa kolekcja", "nowa lista", "niezmienn", "niemutowaln"],
                 ["referencj", "ta sama instancja", "wskazuje", "ten sam obiekt", "ta sama lista"],
             ]),
             solution=(
                 "Deklaracja tylko do ODCZYTU to WIDOK na kolekcję — ogranicza ZESTAW METOD "
                 "widocznych przez interfejs, ale nie zmienia obiektu pod spodem. Kto ma "
                 "REFERENCJĘ do oryginału (albo zrobi RZUTOWANIE na typ edytowalny), ten "
                 "dodaje elementy, a zwrócony WIDOK je pokaże — to wciąż TA SAMA INSTANCJA. "
                 "Zabezpieczenie: zwracać KOPIĘ (toList) albo kolekcję NIEZMIENNĄ, która nie ma "
                 "edytowalnego odpowiednika. Uwaga: kopiowanie chroni przed mutacją, ale nie "
                 "przed mutacją obiektów w środku — te też muszą być niezmienne."
             ),
             expect="Widok ogranicza metody, nie obiekt; rzutowanie albo referencja omija. Zwracać kopię.")
]


def fill() -> None:
    register(_T)
