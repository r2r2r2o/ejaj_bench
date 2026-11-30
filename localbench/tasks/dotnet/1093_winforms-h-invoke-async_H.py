# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=winforms-h-invoke-async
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
"""winforms-h-invoke-async — WinForms: Invoke, BeginInvoke i async/await

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="winforms-h-invoke-async", domain="winforms", level=4, tags=["edge", "statyczna"],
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
             expect="""SynchronizationContext wraca na UI; ConfigureAwait(false) psuje; Invoke.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: wątek ui, wątku interfejsu, wątku główn, ui thread.""")
]


def fill() -> None:
    register(_T)
