"""kt-h-zakres-null — Kotlin: zmienna nigdy nie jest pusta, a kod i tak się wywala

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="kt-h-zakres-null", domain="kotlin", difficulty=3,
             tags=["edge"],
             title="Kotlin: zmienna nigdy nie jest pusta, a kod i tak się wywala",
             prompt=(
                 "Kod pobiera wartość z kolekcji par klucz-wartość i wywołuje na niej metodę, "
                 "choć typ jest niepusty. Uruchomienie kończy się błędem braku wartości. "
                 "Wyjaśnij, jak to możliwe, i jak pobierać elementy bez tej pułapki."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["java", "międzyoperacyjn", "miedzyoperacyjn", "platformow", "z zewnątrz", "innego języka"],
                 ["null", "pust", "brak wartości", "brak wartosci"],
                 ["get", "indeks", "operator", "nawias", "klucz nie istnieje", "brak klucza"],
                 ["getorelse", "getvalue", "contains", "sprawdzaj", "sprawdzenie obecnoś", "sprawdzenie obecnos", "wartość zastępcz", "wartosc zastepcz"],
             ]),
             solution=(
                 "Jedna możliwość to typ PLATFORMOWY z JAVY, który może wnieść null "
                 "mimo pozornie niepustego typu. Nie wynika to jednak jednoznacznie "
                 "z opisu. W zwykłej kotlinowej mapie operator GET zwraca V?, gdy "
                 "brak KLUCZA zwróci null; kompilator wymaga obsługi wartości nullable. "
                 "Można użyć bezpiecznego wywołania, GETORELSE lub GETVALUE "
                 "(które dla brakującego klucza zgłasza wyjątek)."
             ),
             expect="Map.get zwraca V?; typ platformowy Javy to osobna możliwa przyczyna.")
]


def fill() -> None:
    register(_T)
