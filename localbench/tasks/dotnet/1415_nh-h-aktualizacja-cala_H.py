"""nh-h-aktualizacja-cala — NHibernate: zapis nadpisuje cudze zmiany bez ostrzeżenia

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="nh-h-aktualizacja-cala", domain="nhibernate", difficulty=3,
             tags=["edge", "statyczna"],
             title="NHibernate: zapis nadpisuje cudze zmiany bez ostrzeżenia",
             prompt=(
                 "Dwie osoby edytują ten sam rekord; zapis drugiej po cichu niszczy zmiany "
                 "pierwszej. Wyjaśnij, czego brakuje, i jak wykryć taką kolizję."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["wersj", "wersjonowan", "licznik", "znacznik", "timestamp", "stempel"],
                 ["konflikt", "kolizj", "równoczesn", "rownoczesn", "sprawdź", "sprawdz"],
                 ["wyjątek", "wyjatek", "błąd", "blad", "zgłoś", "zglos", "poinformuj", "odrzuć", "odrzuc"],
                 ["ostateczn", "ostatni", "nadpis", "wygra", "zgub", "utrac"],
             ]),
             solution=(
                 "Brakuje KONTROLI WERSJI wiersza: każda encja powinna mieć LICZNIK WERSJI (albo "
                 "ZNACZNIK czasu), który rośnie przy każdym zapisie. Warstwa dołącza go do "
                 "warunku aktualizacji, więc jeśli wiersz zmienił się od czasu odczytu, zapis "
                 "dotknie zera rekordów i zostanie zgłoszony KONFLIKT (WYJĄTEK). Bez tego "
                 "obowiązuje zasada „ostatni NADPISUJE” i zmiany pierwszej osoby po cichu "
                 "GINĄ. W aplikacji trzeba to obsłużyć świadomie: pokazać KOMUNIKAT o konflikcie, "
                 "odświeżyć dane i pozwolić użytkownikowi scalić — albo zdecydować, że ostatni "
                 "wygrywa (świadomie, nie przypadkiem). Dla operacji bezstanowych zamiast "
                 "wersji wystarczy warunek na oczekiwaną wartość pola."
             ),
             expect="Brak licznika wersji; konflikt wykrywa się porównaniem wersji i zgłasza zamiast nadpisywać.")
]


def fill() -> None:
    register(_T)
