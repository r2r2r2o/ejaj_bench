# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=linux-chmod-750
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=infra_chmura_devops
# answer_schema={"max_chars":1000,"typ":"string","wynik_pole":"wynik"}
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
"""linux-chmod-750 — Linux: chmod 750

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _chmod750(text: str) -> tuple[float, str]:
    low = (text or "").lower().replace(" ", "")
    if len(low) < 4:
        return 0.0, "pusta odpowiedź"
    if "rwxr-x---" in low:
        return 1.0, "poprawnie rwxr-x---"
    permutations = ["rwxr-x--x", "rwxr-----", "rwxrwxrwx", "rw-r--r--"]
    for bad in permutations:
        if bad in low:
            return 0.0, f"błędne uprawnienia {bad}"
    return 0.0, "oczekiwano rwxr-x---"

_T: list[Task] = [
    Task(key="linux-chmod-750", domain="linux", level=2, lang="pl",
         title="Linux: chmod 750",
         prompt=("Jakie uprawnienia w zapisie literowym daje `chmod 750 plik`? Format: `Uprawnienia: <rwxr-x--->`."),
         max_tokens=250,
         evaluator=lambda t, _=(""): _chmod750(t),
         expect="Uprawnienia: rwxr-x--- (właściciel rwx, grupa r-x, inni brak dostępu).")
]


def fill() -> None:
    register(_T)
