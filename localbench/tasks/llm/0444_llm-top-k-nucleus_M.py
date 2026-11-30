# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=llm-top-k-nucleus
# verifier_kind=consistency
# execution_requirement=none
# capability_group=jezyk_instrukcje
# answer_schema={"max_chars":1400,"typ":"string","wynik_pole":"wynik"}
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
"""llm-top-k-nucleus — LLM: top-k vs nucleus

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="llm-top-k-nucleus", domain="llm", level=3, lang="pl", title="LLM: top-k vs nucleus",
         prompt=("Model ma rozkład: A=0.5, B=0.3, C=0.15, D=0.05. Dla top_p=0.85 wskaż zbiór tokenów "
                 "dopuszczonych do próbkowania (najmniejszy prefiks) i uzasadnij jednym zdaniem. "
                 "Format: `Zbiór: A, B, ...`."),
         max_tokens=350,
         evaluator=kw([("zbiór", ["a, b, c", "a,b,c", "ab c"]), ("uzasadnienie", ["0.95", "0,95", "0.8", "0,8", "kumulac", "suma"])]),
         expect="Zbiór: A, B, C — skumulowane prawdopodobieństwo A+B = 0.8 < 0.85, więc trzeba dodać C (0.95 ≥ 0.85). "
                "D to już ogon odcięty przez nucleus.")
]


def fill() -> None:
    register(_T)
