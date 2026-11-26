"""mvvm-v-polecenie-nieaktywne — MVVM: przycisk pozostaje nieaktywny, choć warunek już spełniony

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="mvvm-v-polecenie-nieaktywne", domain="mvvm", difficulty=4,
             tags=["statyczna"],
             title="MVVM: przycisk pozostaje nieaktywny, choć warunek już spełniony",
             prompt=(
                 "Przycisk jest aktywny tylko przy spełnionym warunku; warunek zmienia się, a "
                 "przycisk zostaje zablokowany. Wyjaśnij, co trzeba powiadomić i dlaczego to "
                 "częsty błąd."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["można wykon", "mozna wykon", "canexecute", "warunek", "dostępnośc", "dostepnosc"],
                 ["odśwież", "odswiez", "ponown", "sprawdz", "reewaluacj", "przelicz", "zapytaj"],
                 ["powiadomien", "event", "zdarzen", "podnies", "zgłoś", "zglos", "sygnał", "sygnal"],
                 ["nie śledzi", "nie sledzi", "sam nie wie", "nie zna", "trzeba jawnie", "ręczn", "reczn", "brak automat"],
             ]),
             solution=(
                 "Polecenie nie śledzi właściwości samo — o dostępności decyduje metoda WARUNKU "
                 "(canExecute), ale system pyta ją wtedy, gdy coś go o tym POWIADOMI. Po zmianie "
                 "właściwości, od której zależy warunek, trzeba JAWNIE zażądać ODŚWIEŻENIA stanu "
                 "polecenia (podnieść jego zdarzenie zmiany). To częsty błąd, bo wizualnie "
                 "„przycisk sam się zepsół”, a działa tu zasada: brak powiadomienia = brak "
                 "reewaluacji. Rozwiązania: podnosić powiadomienie w setterze właściwości, od "
                 "której zależy warunek; używać polecenia, które przyjmuje dodatkowe warunki i "
                 "nasłuchuje zmian — albo wprost odświeżać wszystkie polecenia po operacji, która "
                 "zmienia wiele właściwości naraz (kosztem prostoty)."
             ),
             expect="canExecute pytane tylko po powiadomieniu; jawnie odświeżać stan polecenia w setterze.")
]


def fill() -> None:
    register(_T)
