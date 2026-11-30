# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=cs-v-async-void
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_natywny_dotnet
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""cs-v-async-void — C#: async void i wyjątki (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="cs-v-async-void", domain="csharp", level=5, tags=["statyczna"],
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
             expect="""async void = fire-and-forget, wyjątek na kontekst; zmień na async Task; tylko eventy.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: fire and forget, nie można czekać, nie mozna czekac, brak zadania, brak task, nie mozna, nie można.""")
]


def fill() -> None:
    register(_T)
