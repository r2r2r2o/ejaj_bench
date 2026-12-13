# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=zagadka-slimaki
# verifier_kind=consistency
# execution_requirement=none
# capability_group=logika_rozumowanie
# answer_schema={"max_chars":1200,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""zagadka-slimaki — Zagadka: ślimak na studni

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register
from localbench.tasks._internal.single_answer import single_answer

_T: list[Task] = [
    Task(
        key="zagadka-slimaki", domain="logika", level=3, lang="pl", tags=["zagadka"],
        title="Zagadka: ślimak na studni",
        prompt=(
            "Ślimak wspina się po ścianie studni głębokiej na 10 m. W ciągu dnia wchodzi 3 m, w nocy zsuwa się "
            "2 m. Po ilu dniach wyjdzie ze studni? Format: `Dni: <liczba>`."
        ),
        max_tokens=300,
        evaluator=single_answer(number_is(8)),
        expect="8 dni (7 dni po 1 m + dzień 8: 3 m)",
    )
]


def fill() -> None:
    register(_T)
