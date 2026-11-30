# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=vb-procedury-zdarzenia
# verifier_kind=consistency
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
"""vb-procedury-zdarzenia — VB.NET: Handles, WithEvents i zdarzenia

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="vb-procedury-zdarzenia", domain="vbnet", kind="text", level=2,
             tags=["statyczna"],
             title="VB.NET: Handles, WithEvents i zdarzenia",
             prompt=("Jak w VB.NET podpiąć zdarzenie przycisku bez ręcznej subskrypcji w kodzie? "
                     "Wyjaśnij rolę deklaracji pola z modyfikatorem i klauzuli przy metodzie, a na "
                     "koniec wskaż odpowiednik z C#."),
             max_tokens=900,
             evaluator=must_have([
                 [["handles"]],
                 [["withevents"]],
                 [["addhandler"]],
                 [["event", "zdarzen"]],
             ]),
             expect="`Private WithEvents btn As Button` + `Private Sub btn_Click(...) Handles btn.Click` "
                    "— kompilator sam dokleja obsługę zdarzenia. W C# nie ma `Handles`; robi się to "
                    "przez `btn.Click += ...`. `AddHandler`/`RemoveHandler` to ręczny odpowiednik.",
             solution="Private WithEvents btn As Button + Private Sub btn_Click(sender As Object, e As "
                      "EventArgs) Handles btn.Click. WithEvents mówi kompilatorowi, że pole ma "
                      "generować obsługę zdarzeń, Handles wskazuje zdarzenie. Ręczny odpowiednik to "
                      "AddHandler btn.Click, AddressOf btn_Click. W C# nie ma Handles — jest "
                      "btn.Click += ....")
]


def fill() -> None:
    register(_T)
