"""java-u-kontekst-ladowania — Java: klasa widzi inną kopię typu niż reszta aplikacji

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="java-u-kontekst-ladowania", domain="java", difficulty=5,
             title="Java: klasa widzi inną kopię typu niż reszta aplikacji",
             prompt=(
                 "W aplikacji uruchomionej pod serwerem aplikacyjnym rzutowanie działa "
                 "wszędzie poza jedną ścieżką, gdzie kończy się błędem niezgodności typów, choć "
                 "nazwy klas są identyczne. Wyjaśnij przyczynę i jak się przed tym zabezpieczyć."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["classloader", "ładując", "ladujac", "ładującego", "ladujacego", "zasięg", "zasieg"],
                 ["dwie kopie", "dwie instancje", "osobn kopi", "nie ten sam", "inna kopia", "parent"],
                 ["tożsamośc typu", "tozsamosc typu", "identyfikowan po", "ten sam obiekt klasy", "pełna nazwa"],
                 ["bibliotek", "wersj", "duplikat", "dependencj", "zależnoś", "zaleznos", "pakiet"],
                 ["interfejs", "api wspóln", "api wspoln", "kontrakt", "wspólny moduł", "wspolny modul", "dostawca"],
             ]),
             solution=(
                 "Typ jest tożsamy tylko wtedy, gdy pochodzi z TEJ SAMEJ KOPII klasy w tym samym "
                 "CLASSLOADERZE. Serwer aplikacyjny ma IZOLOWANE classloadery dla aplikacji, a "
                 "BIBLIOTEKA dostarczana raz przez serwer i raz w paczce aplikacji istnieje jako "
                 "DWIE OSOBNE KOPIE (NIE TEN SAM plik klasy) — więc klasy o identycznej nazwie są RÓŻNYMI "
                 "TYPAMI i rzutowanie zawodzi. Tożsamość typu obejmuje PEŁNĄ NAZWĘ i CLASSLOADER, "
                 "nie tylko napis. Zabezpieczenie: uznać biblioteki platformowe za DOSTARCA i "
                 "wyłączyć je z paczki, pilnować DRZEWA ZALEŻNOŚCI (duplikaty wersji), a na "
                 "granicy modułów komunikować się INTERFEJSEM/KONTRAKTEM dostarczanym przez "
                 "platformę, a nie własną kopią klasy."
             ),
             expect="Dwie kopie klasy w różnych classloaderach to różne typy; wykluczyć biblioteki, używać wspólnego API.")
]


def fill() -> None:
    register(_T)
