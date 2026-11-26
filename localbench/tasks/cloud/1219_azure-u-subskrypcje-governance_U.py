"""azure-u-subskrypcje-governance — Azure: dwadzieścia subskrypcji bez wspólnych zasad

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="azure-u-subskrypcje-governance", domain="azure", difficulty=5,
             tags=["statyczna"],
             title="Azure: dwadzieścia subskrypcji bez wspólnych zasad",
             prompt=(
                 "Firma ma wiele subskrypcji zakładanych przez różne zespoły; jedna nie ma "
                 "diagnostyki, inna otwarty dostęp publiczny. Zaproponuj model ładu i wskaż, "
                 "co trzeba zrobić z zasobami, które już istnieją."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["hierarchi", "grup", "management group", "organizacj", "poziom", "dziedzicz"],
                 ["polityk", "policy", "inicjatyw", "zestaw zasad", "przypisz", "egzekwow"],
                 ["istniejąc", "istniejac", "już utworzon", "juz utworzon", "stan obecn", "remediacj", "napraw"],
                 ["wyjątk", "wyjatk", "odstępstw", "odstepstw", "raport niezgodnoś", "niezgodnos"],
                 ["rol", "uprawnie", "least privilege", "najmniejsz", "dostęp", "dostep", "tożsamośc"],
             ]),
             solution=(
                 "Podstawa to HIERARCHIA GRUP ZARZĄDZANIA: zasady przypisuje się na POZIOMIE i "
                 "DZIEDZICZĄ się w dół, więc nie trzeba ich powtarzać w każdej subskrypcji. "
                 "Zasady: POLITYKI (najlepiej jako INICJATYWA — zestaw przypinany hurtem), które "
                 "EGZEKWUJĄ wymagania: diagnostyka, brak publicznego dostępu, dozwolone regiony, "
                 "wymagane etykiety. Kluczowa część to ISTNIEJĄCE zasoby: polityka działa "
                 "wstecz i pokaże je jako NIEZGODNE, ale sama ich nie naprawi — potrzebna "
                 "REMEDIACJA (zadanie naprawcze z tożsamością i uprawnieniami) albo świadome "
                 "WYJĄTKI z terminem i właścicielem. Bez tego zbioru wyjątków zespół szybko "
                 "wyłączy egzekwowanie i cały model padnie. Dodatkowo: ROLE nadawane na "
                 "poziomie grup, według NAJMNIEJSZYCH UPRAWNIEŃ, żeby nikt nie miał właściciela "
                 "całej organizacji „na wszelki wypadek”."
             ),
             expect="Hierarchia grup i dziedziczenie polityk, remediacja istniejących zasobów, rejestr wyjątków.")
]


def fill() -> None:
    register(_T)
