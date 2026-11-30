# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=basic-js-typy
# verifier_kind=consistency
# execution_requirement=none
# capability_group=web_api_formaty
# answer_schema={"max_chars":800,"typ":"string","wynik_pole":"wynik"}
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
"""basic-js-typy — JS: typy (banalne)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _typeof(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    checks = {"number": "number" in body, "string": "string" in body, "boolean": "boolean" in body,
              "undefined": "undefined" in body, "object": "object" in body}
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())

_T: list[Task] = [
    Task(key="basic-js-typy", domain="javascript", level=1, lang="pl", title="JS: typy (banalne)",
         prompt="Podaj typ `typeof` dla: `42`, `'abc'`, `true`, `undefined`, `null`. Format: `42: X, 'abc': Y, ...`.",
         max_tokens=200, evaluator=lambda t, _=(""): _typeof(t),
         expect="42: number, 'abc': string, true: boolean, undefined: undefined, null: object (historyczny błąd JS).")
]


def fill() -> None:
    register(_T)
