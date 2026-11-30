# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=winforms-watki-ui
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
"""winforms-watki-ui — WinForms: aktualizacja UI z innego wątku

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

STATIC = ["statyczna"]

_T: list[Task] = [
    Task(key="winforms-watki-ui", domain="winforms", level=3, tags=STATIC,
             title="WinForms: aktualizacja UI z innego wątku",
             prompt=("Dlaczego aktualizacja kontrolki WinForms z innego wątku rzuca wyjątek? "
                     "Jak to poprawnie zrobić (`Invoke`/`BeginInvoke`)?"),
             max_tokens=900,
             evaluator=must_have([["invoke"], ["watek", "thread"], ["isrequireinvoke", "cross-thread", "krzyzow",
                                                                   "inny watek", "innego watku"]]),
             expect="Kontrolki mają powinowactwo wątku (UI thread). Z innego wątku trzeba "
                    "`kontrolka.Invoke(() => ...)` lub `BeginInvoke`, najlepiej po sprawdzeniu "
                    "`InvokeRequired`.")
]


def fill() -> None:
    register(_T)
