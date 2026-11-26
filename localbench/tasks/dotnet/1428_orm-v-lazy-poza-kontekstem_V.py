"""orm-v-lazy-poza-kontekstem — ORM: po wyjściu z kontekstu dane powiązane są niedostępne

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="orm-v-lazy-poza-kontekstem", domain="orm", difficulty=4,
             tags=["statyczna"],
             title="ORM: po wyjściu z kontekstu dane powiązane są niedostępne",
             prompt=(
                 "Obiekt pobrany w jednym miejscu jest przekazywany dalej; po zamknięciu "
                 "kontekstu odczyt powiązanej kolekcji kończy się wyjątkiem. Wyjaśnij przyczynę "
                 "i wskaż dwa poprawne rozwiązania."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["pełnomocnik", "pelnomocnik", "proxy", "zaślepk", "zaslepk", "opakowan", "odrocz"],
                 ["kontekst", "sesj", "zamkni", "rozłącz", "rozlacz", "poza", "zakres"],
                 ["wczytaj", "zaciąg", "zaciag", "przed zamknięciem", "przed zamknieciem", "razem"],
                 ["projekcj", "dto", "model odczytu", "tylko potrzebn", "tylko potrzebne", "osobny typ"],
             ]),
             solution=(
                 "Kolekcja to PEŁNOMOCNIK (proxy), który czeka na KONTEKST, żeby dociągnąć dane. "
                 "Po ZAMKNIĘCIU kontekstu nie ma go już, więc odczyt rzuca wyjątek — obiekt "
                 "istnieje, ale nie potrafi się dopełnić. Rozwiązania: (1) WCZYTAĆ powiązania "
                 "PRZED zamknięciem kontekstu (wczesne wczytanie RAZEM z zapytaniem); (2) "
                 "PROJEKCJA na DTO/model odczytu z tylko POTRZEBNYMI polami — najlepsze, bo "
                 "wynik nie zależy od kontekstu i nie ciągnie całego grafu. Trzecie, gorsze: "
                 "wydłużenie kontekstu do całego żądania — działa, ale grozi odroczonym "
                 "ładowaniem w warstwie widoku i trudnymi do przewidzenia zapytaniami. Nie "
                 "wyłączać odroczonego ładowania globalnie: to zamienia błąd w problem "
                 "wydajnościowy."
             ),
             expect="Pełnomocnik wymaga kontekstu; wczesne wczytanie przed zamknięciem albo projekcja na DTO.")
]


def fill() -> None:
    register(_T)
