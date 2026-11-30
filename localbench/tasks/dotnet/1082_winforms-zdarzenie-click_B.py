# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=winforms-zdarzenie-click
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
"""winforms-zdarzenie-click — WinForms: obsługa kliknięcia (banalne)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="winforms-zdarzenie-click", domain="winforms", level=1, tags=STATIC,
             title="WinForms: obsługa kliknięcia (banalne)",
             prompt=("Jak w WinForms podpiąć zdarzenie `Click` przycisku do metody obsługi? "
                     "Pokaż kod C# (bez designera)."),
             max_tokens=900,
             evaluator=must_have([["click"], ["+="], ["eventhandler", "sender", "eventargs"]]),
             expect="`przycisk.Click += new EventHandler(Przycisk_Click);` a metoda: "
                    "`private void Przycisk_Click(object sender, EventArgs e) { ... }`. "
                    "Można też `+= (s, e) => {...}`.")
]


def fill() -> None:
    register(_T)
