"""winforms-h-invoke-async — WinForms: Invoke, BeginInvoke i async/await

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="winforms-h-invoke-async", domain="winforms", difficulty=3, tags=["edge", "statyczna"],
             title="WinForms: Invoke, BeginInvoke i async/await",
             prompt=(
                 "Metoda obsługi zdarzenia robi `await Task.Run(...)`, a po await aktualizuje "
                 "kontrolkę. Raz działa, raz rzuca wyjątek. Wyjaśnij, od czego to zależy, i podaj "
                 "poprawny wzorzec."
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["synchronizationcontext", "kontekst synchronizacji", "context"],
                 ["powrót", "wraca", "kontynuacj", "wznawian"],
                 ["configureawait", "configureawait(false)"],
                 ["invoke", "begininvoke", "invokeasync"],
                 ["wątek ui", "wątku interfejsu", "wątku główn", "ui thread"],
             ]),
             solution=(
                 "Po `await` kontynuacja wraca na ten sam KONTEKST SYNCHRONIZACJI, w którym "
                 "uruchomiono metodę. Jeśli metoda startowała na WĄTKU UI, powrót jest na wątek UI "
                 "i aktualizacja kontrolki jest legalna. Jeśli użyto `ConfigureAwait(False)` albo "
                 "metodę wywołano z wątku tła, kontynuacja leci na wątku puli i pojawia się "
                 "`InvalidOperationException`. Poprawnie: nie używać `ConfigureAwait(False)` w "
                 "kodzie UI, a gdy nie ma wyjścia — wracać przez `Invoke`/`BeginInvoke` lub "
                 "`InvokeAsync`. Sprawdzać też `IsHandleCreated`, żeby nie wywołać na zamkniętym "
                 "formularzu."
             ),
             expect="SynchronizationContext wraca na UI; ConfigureAwait(false) psuje; Invoke.")
]


def fill() -> None:
    register(_T)
