# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=js-this
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=web_api_formaty
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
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
"""js-this — JS: `this` i metody

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register

def _this(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    checks = {
        "this przy wywołaniu": any(k in body for k in ("przy wywołaniu", "utrata kontekstu", "traci kontekst", "nie ma this", "undefined")),
        "bind": "bind" in body,
        "arrow": "=>" in body or "arrow" in body or "strzałk" in body or "strzalk" in body,
    }
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())

_T: list[Task] = [
    Task(key="js-this", domain="javascript", level=3, lang="pl", title="JS: `this` i metody",
         prompt=("Dlaczego `const f = obj.metoda; f()` rzuca błąd lub daje `undefined`? Podaj dwa sposoby "
                 "zachowania kontekstu (`bind`, arrow). Kod w ```js."),
         max_tokens=600,
         evaluator=lambda text, _r=(""): _this(text),
         expect="`this` wiąże się przy wywołaniu, nie przy przypisaniu: `f()` traci `obj`. Naprawa: `obj.metoda.bind(obj)` "
                "albo arrow function przechwytująca `this` z otoczenia.")
]


def fill() -> None:
    if not _T[0].solution:
        _T[0].solution = '`this` wiąże się przy wywołaniu, nie przy przypisaniu: `f()` traci `obj`. Naprawa: `obj.metoda.bind(obj)` albo arrow function przechwytująca `this` z otoczenia.'
    register(_T)
