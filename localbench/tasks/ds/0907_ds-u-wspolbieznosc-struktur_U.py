"""ds-u-wspolbieznosc-struktur — Struktury: struktura współdzielona przez wiele wątków

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ds-u-wspolbieznosc-struktur", domain="struktury_danych", difficulty=5,
             title="Struktury: struktura współdzielona przez wiele wątków",
             prompt=(
                 "Ta sama struktura jest używana przez wiele wątków i pojawiają się błędy widoczne "
                 "tylko pod obciążeniem: zgubione elementy i sporadyczne zawieszenia. Opisz "
                 "sposoby rozwiązania i ich koszt."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["blokad", "mutex", "semafor", "krytyczn"],
                 ["właściciel", "wlasciciel", "kolejk", "przekazywan", "komunikat", "niemutowaln", "kopiow", "atomow", "cas"],
                 ["koszt", "rywalizacj", "kontencj", "opóźnien", "opoznien", "pamięc", "pamiec", "wydajnośc", "wydajnosc"],
             ]),
             solution=(
                 "Zgubione elementy i zawieszenia to objawy wyścigu: dwie zmiany naraz albo "
                 "odczyt w trakcie przebudowy. Warianty: (1) BLOKADA (MUTEX/ZAMKNIĘCIE) — prosta, "
                 "ale WĄSKI odcinek krytyczny ogranicza WSPÓŁBIEŻNOŚĆ i przy dużym RYWALIZACJI "
                 "powoduje SPADEK WYDAJNOŚCI; (2) struktura NIEMUTOWALNA — każda zmiana tworzy "
                 "KOPIĘ z poprawką, czytelnicy widzą spójny obraz bez blokad (koszt pamięci i "
                 "kopiowania); (3) JEDEN WŁAŚCICIEL — zmiany idą KOLEJKĄ do wątku, który jako "
                 "POJEDYNCZY modyfikuje strukturę i PRZEKAZUJE wynik (prosto i bez wyścigów); (4) "
                 "operacje ATOMOWE (CAS na wskaźniku z WERSJONOWANIEM) — najszybsze w wybranych "
                 "przypadkach, najtrudniejsze w utrzymaniu. Reguła: najpierw zmierzyć, potem "
                 "wybierać; w większości aplikacji wystarczy blokada z krótkim odcinkiem albo "
                 "właściciel, a skomplikowane rozwiązania bez pomiaru przynoszą błędy, nie "
                 "przyspieszenie."
             ),
             expect="Blokada z wąskim odcinkiem, niemutowalne kopie, pojedynczy właściciel z kolejką, operacje atomowe; koszt rywalizacji.")
]


def fill() -> None:
    register(_T)
