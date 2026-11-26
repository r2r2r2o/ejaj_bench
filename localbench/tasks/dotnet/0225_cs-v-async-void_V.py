"""cs-v-async-void — C#: async void i wyjątki (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="cs-v-async-void", domain="csharp", difficulty=4, tags=["statyczna"],
             title="C#: async void i wyjątki (very hard)",
             prompt=(
                 "Metoda `async void ProcessAsync()` rzuca wyjątek — aplikacja się "
                 "wywala, a `try/catch` wokół wywołania nic nie łapie.\n"
                 "a) Dlaczego wyjątek nie jest łapany?\n"
                 "b) Jak poprawić sygnaturę?\n"
                 "c) Kiedy `async void` jest jedynym wyborem?\n"
                 "d) Co jeszcze idzie nie tak przy `async void`?"
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["fire and forget", "nie można czekać", "nie mozna czekac", "brak zadania", "brak task"],
                 ["task", "async task", "zwraca"],
                 ["event", "zdarzeni", "handler", "obsług"],
                 ["synchronizationcontext", "kontekst", "wątk", "watk"],
                 ["nie da się", "nie mozna", "nie można"],
             ]),
             solution=(
                 'a) `async void` nie zwraca `Task`, więc nie ma czego czekać (fire and forget) — wywołanie '
                 'jest fire-and-forget, a wyjątek leci na kontekst synchronizacji '
                 '(SynchronizationContext) i wywala proces, zamiast trafić do `catch`.\n'
                 'b) Zmienić na `async Task` i `await ProcessAsync()`.\n'
                 'c) `async void` jest jedynym wyborem dla procedur obsługi zdarzeń '
                 '(event handler), bo ich sygnatura wymaga `void`.\n'
                 'd) Nie da się czekać na zakończenie ani poznać wyniku, więc trudno '
                 'testować i skoordynować kolejność.'
             ),
             expect="async void = fire-and-forget, wyjątek na kontekst; zmień na async Task; tylko eventy.")
]


def fill() -> None:
    register(_T)
