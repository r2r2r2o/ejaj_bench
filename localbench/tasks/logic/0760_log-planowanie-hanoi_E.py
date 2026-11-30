# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=log-planowanie-hanoi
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
"""log-planowanie-hanoi — Logika: wieża Hanoi — liczba ruchów

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _hanoi(text: str) -> tuple[float, str]:
    body = text or ""
    pairs = {(int(a), int(b)) for a, b in re.findall(r"(?<!\d)([34])\s*[:→=]\s*(\d+)(?!\d|\s*\^)", body)}
    has7, has15 = (3, 7) in pairs, (4, 15) in pairs
    return (0.5 * has7 + 0.5 * has15), f"3->7 {'ok' if has7 else 'NIE'} | 4->15 {'ok' if has15 else 'NIE'}"

_T: list[Task] = [
    Task(key="log-planowanie-hanoi", domain="logika", level=2, lang="pl",
         title="Logika: wieża Hanoi — liczba ruchów",
         prompt=("Ile minimalnie ruchów trzeba, aby przełożyć wieżę Hanoi z 3 krążkami? A dla 4 krążków? "
                 "Format: `3: X, 4: Y`."),
         max_tokens=300,
         evaluator=lambda t, _=(""): _hanoi(t),
         expect="3: 7, 4: 15 — wzór 2ⁿ − 1.")
]


def fill() -> None:
    register(_T)
