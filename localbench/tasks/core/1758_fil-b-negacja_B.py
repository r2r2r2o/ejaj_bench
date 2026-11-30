# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=fil-b-negacja
# verifier_kind=consistency
# execution_requirement=none
# capability_group=jezyk_instrukcje
# answer_schema={"max_chars":800,"typ":"string","wynik_pole":"wynik"}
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
"""fil-b-negacja — Logika: podwójna negacja

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

_T: list[Task] = [
    Task(key="fil-b-negacja", domain="filozofia", level=1,
             title="Logika: podwójna negacja",
             prompt=(
                 "Zdanie: „Nieprawdą jest, że nie pada”. Podaj, czy wynika z tego, "
                 "że pada. Odpowiedz TAK lub NIE."
             ),
             max_tokens=200,
             evaluator=lambda text, _r="": (1.0, "TAK") if re.match(r"^\s*(?:```[a-z]*\s*)?tak\b", text or "", re.I) else (0.0, "oczekiwano TAK"),
             solution="TAK, pada — podwójna negacja znosi się: ¬¬p ≡ p, więc pada.",
             expect="TAK — pada (podwójna negacja znosi się: ¬¬p ≡ p).")
]


def fill() -> None:
    register(_T)
