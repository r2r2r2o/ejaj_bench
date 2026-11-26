"""nuget-u-analiza-zuzycia — NuGet: nie wiadomo, które biblioteki są naprawdę używane

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="nuget-u-analiza-zuzycia", domain="nuget", difficulty=5,
             tags=["statyczna"],
             title="NuGet: nie wiadomo, które biblioteki są naprawdę używane",
             prompt=(
                 "Repozytorium ma setki zależności i nikt nie wie, które są zbędne, a które "
                 "ryzykowne. Opisz, jak uzyskać wiarygodny obraz i jak nim zarządzać w czasie."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["drzew", "graf", "pełn", "peln", "lista", "inwentarz", "spis"],
                 ["bezpośredn", "pośredn", "posredn", "przechodn", "nieużywan", "nieuzywan", "zbędn", "zbedn"],
                 ["podatnośc", "podatnos", "cve", "luk", "bezpieczeństw", "bezpieczenstw", "skan"],
                 ["licencj", "prawn", "warunk", "dozwolon", "zgodnośc", "zgodnosc"],
                 ["cykliczn", "okres", "harmonogram", "przegląd", "przeglad", "regularn", "właściciel", "wlasciciel"],
             ]),
             solution=(
                 "Najpierw pełny INWENTARZ: BEZPOŚREDNIE i PRZECHODNIE zależności z wersjami, "
                 "uzyskany z GRAFU/pliku blokady, a nie z plików projektu (te pokazują tylko "
                 "pierwszy poziom). Dalej trzy równoległe osie: (1) ZBĘDNE — porównać z "
                 "faktycznym użyciem w kodzie i usunąć NIEUŻYWANE, pamiętając, że zależność może "
                 "być potrzebna tylko w czasie działania lub testów; (2) RYZYKO — SKAN "
                 "PODATNOŚCI wg CVE i wiek wersji; (3) PRAWNE — LICENCJE i WARUNKI, bo "
                 "niektóre zobowiązują do ujawnienia kodu. Zarządzanie w czasie: CYKLICZNY "
                 "PRZEGLĄD z HARMONOGRAMEM, WŁAŚCICIEL dla każdej zależności, zasada dodawania "
                 "nowej tylko z uzasadnieniem i przeglądem, automatyczny skan w potoku i "
                 "aktualizacje partiami z testami. Zasada: zależność to dług — ma koszt "
                 "utrzymania i ryzyko, więc każda powinna mieć powód i właściciela."
             ),
             expect="Inwentarz bezpośrednich i przechodnich; zbędne, skan podatności, licencje; cykliczny przegląd z właścicielem.")
]


def fill() -> None:
    register(_T)
