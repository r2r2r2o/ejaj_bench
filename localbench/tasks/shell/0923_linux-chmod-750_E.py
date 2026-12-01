# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=linux-chmod-750
# verifier_kind=consistency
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
from localbench.answer_fields import agreed, labelled_values
import re

def _chmod750(text: str) -> tuple[float, str]:
    fields = labelled_values(text, ('uprawnienia',))
    def mode(value):
        match = re.fullmatch(r'([rwx-]{9})(?:\s*\([^()]*\))?', value)
        return match[1] if match else None
    result = agreed(fields.get('uprawnienia', []), mode)
    return float(result == 'rwxr-x---'), f'uprawnienia: {result!r}'

_T: list[Task] = [
    Task(key="linux-chmod-750", domain="linux", level=2, lang="pl",
         title="Linux: chmod 750",
         prompt=("Jakie uprawnienia w zapisie literowym daje `chmod 750 plik`? "
                 "Format: `Uprawnienia: <dziewięć znaków rwx lub ->`."),
         max_tokens=250,
         evaluator=lambda t, _=(""): _chmod750(t),
         expect="Uprawnienia: rwxr-x--- (właściciel rwx, grupa r-x, inni brak dostępu).")
]


def fill() -> None:
    register(_T)
