# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=log-planowanie-wiezienie
# verifier_kind=consistency
# execution_requirement=none
# capability_group=logika_rozumowanie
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
"""log-planowanie-wiezienie — Logika: planowanie (3 misjonarze)

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _missionaries(text: str) -> tuple[float, str]:
    from localbench.util import numbers

    found = numbers(text or "")
    for v in found:
        if abs(v - 11) < 1e-9:
            return 1.0, "poprawnie 11 przeprawień"
    return 0.0, f"oczekiwano 11, znaleziono {found[:5]}"

_T: list[Task] = [
    Task(key="log-planowanie-wiezienie", domain="logika", level=3, lang="pl",
         title="Logika: planowanie (3 misjonarze)",
         prompt=("Trzech misjonarzy i trzech kanibali ma przeprawić się łodzią mieszczącą 2 osoby. "
                 "Na żadnym brzegu, na którym są misjonarze, kanibale nie mogą przewyższać ich liczebnie. Ile minimalnie "
                 "przeprawień (w obie strony) potrzeba? Format: `Przeprawienia: <liczba>`."),
         max_tokens=700,
         evaluator=lambda t, _=(""): _missionaries(t),
         expect="Przeprawienia: 11 (6 w stronę docelową + 5 powrotów).")
]


def fill() -> None:
    register(_T)
