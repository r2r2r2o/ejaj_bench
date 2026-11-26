"""orm-h-zapytanie-w-petli — ORM: lista z powiązaniami generuje setki zapytań

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="orm-h-zapytanie-w-petli", domain="orm", difficulty=3,
             tags=["edge", "statyczna"],
             title="ORM: lista z powiązaniami generuje setki zapytań",
             prompt=(
                 "Widok listy wykonuje tyle zapytań, ile jest wierszy plus jedno. Wyjaśnij "
                 "mechanizm i podaj dwa sposoby ograniczenia liczby zapytań."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["odroczon", "leniw", "lazy", "przy dostępie", "przy dostepie", "na żądanie", "na zadanie"],
                 ["n+1", "po jednym", "osobn", "każdego wiersza", "kazdego wiersza", "petla", "pętla"],
                 ["zaciąg", "zaciag", "jednym zapytaniem", "łączen", "laczen", "join", "include", "wczytaj razem"],
                 ["parti", "porcj", "wsad", "kilka naraz", "kilku zapytań", "pakiet"],
             ]),
             solution=(
                 "Powiązania są domyślnie ODROCZONE: ładują się PRZY DOSTĘPIE do każdego "
                 "elementu osobno, stąd wzorzec N+1 — jedno zapytanie na listę i po JEDNYM na "
                 "KAŻDY wiersz. Sposoby: (1) ZACIĄGNĄĆ powiązania razem z listą JEDNYM "
                 "zapytaniem (łączenie/wczesne wczytanie); (2) wczytywać PARTIAMI, żeby "
                 "ograniczyć liczbę rund do kilku. Dodatkowo: przy stronicowaniu łączenie "
                 "kolekcji może mnożyć wiersze i ucinać wynik — wtedy lepiej dwa kroki: "
                 "identyfikatory strony, potem dane. Miara: licznik zapytań, bo na małym zbiorze "
                 "problem jest niewidoczny."
             ),
             expect="Odroczone ładowanie daje N+1; wczesne wczytanie jednym zapytaniem albo partie.")
]


def fill() -> None:
    register(_T)
