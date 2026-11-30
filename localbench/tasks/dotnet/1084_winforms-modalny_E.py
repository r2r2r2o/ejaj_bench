# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=winforms-modalny
# verifier_kind=consistency
# execution_requirement=none
# capability_group=kod_natywny_dotnet
# answer_schema={"max_chars":1800,"typ":"string","wynik_pole":"wynik"}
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
"""winforms-modalny — WinForms: ShowDialog vs Show

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="winforms-modalny", domain="winforms", level=2, tags=STATIC,
             title="WinForms: ShowDialog vs Show",
             prompt="Czym różni się `ShowDialog()` od `Show()` w WinForms?",
             max_tokens=450,
             evaluator=must_have([["showdialog", "modaln", "modal"], ["show", "niemodaln", "niemodal"]]),
             expect="`ShowDialog()` otwiera okno modalnie (blokuje okno nadrzędne, zwraca "
                    "`DialogResult`), `Show()` niemodalnie (nie blokuje).")
]


def fill() -> None:
    register(_T)
