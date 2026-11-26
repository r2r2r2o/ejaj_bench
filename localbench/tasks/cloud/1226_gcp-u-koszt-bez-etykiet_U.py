"""gcp-u-koszt-bez-etykiet — GCP: połowa kosztów bez właściciela

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="gcp-u-koszt-bez-etykiet", domain="gcp", difficulty=5,
             tags=["statyczna"],
             title="GCP: połowa kosztów bez właściciela",
             prompt=(
                 "Dział IT płaci za chmurę, ale nie potrafi przypisać połowy kosztów do zespołów "
                 "ani produktów. Zaproponuj plan naprawy i wskaż, dlaczego samo dodanie etykiet "
                 "nie wystarczy."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["etykiet", "label", "tag", "oznaczen", "metadan"],
                 ["egzekwow", "wymusz", "polityk", "policy", "odrzuc", "blokuj", "walidacj"],
                 ["wyjątk", "wyjatk", "nieoznaczon", "brak etykiet", "rozdziel", "przypis"],
                 ["wspóln", "wspoln", "alokacj", "podział", "podzial", "klucz", "proporcj"],
                 ["proces", "właściciel", "wlasciciel", "przegląd", "przeglad", "raport", "cykliczn"],
             ]),
             solution=(
                 "Etykiety są warunkiem koniecznym, ale nie wystarczą, bo: (1) nikt ich nie "
                 "nakłada konsekwentnie — potrzebna jest POLITYKA, która ODRZUCA utworzenie "
                 "zasobu bez wymaganych etykiet (walidacja w pipeline, nie dobra wola), oraz "
                 "automatyczne uzupełnianie przy tworzeniu; (2) zasoby już istnieją i część "
                 "zostanie NIEoznaczona na zawsze — trzeba z góry ustalić WYJĄTKI i sposób "
                 "ROZDZIELENIA kosztów wspólnych (klucz podziału według zużycia lub liczby "
                 "użytkowników); (3) etykieta pokazuje, KTO płaci, ale nie KTO jest "
                 "WŁAŚCICIELEM decyzji — potrzebny proces: cykliczny RAPORT, przegląd z "
                 "zespołami i właściciel budżetu; (4) część usług rozlicza się inaczej (stawki "
                 "za jednostkę, koszty sieci), więc sam podział po etykiecie nie pokryje "
                 "całości. Sukces mierzy się ODSETKIEM kosztu przypisanego, nie liczbą etykiet."
             ),
             expect="Polityka egzekwująca etykiety, wyjątki dla istniejących, klucz podziału wspólnych, proces raportowania.")
]


def fill() -> None:
    register(_T)
