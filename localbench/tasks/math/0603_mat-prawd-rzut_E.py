# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mat-prawd-rzut
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":1400,"typ":"string","wynik_pole":"wynik"}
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
"""mat-prawd-rzut — Matematyka: rzuty kostką

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re
from localbench.tasks._internal.ext import num

def _dice_probability(text: str) -> tuple[float, str]:
    body = text or ""
    fractions = re.findall(r"(?<![\d])([0-9]+)\s*/\s*([0-9]+)(?![\d])", body)
    fraction_ok = any(int(den) and abs(int(num) / int(den) - 1 / 6) < 1e-9
                      for num, den in fractions)
    percents = [float(x.replace(",", ".")) for x in re.findall(r"(?<![\d.,])([0-9]+(?:[.,][0-9]+)?)\s*%", body)]
    percent_ok = bool(percents) and all(abs(x - 100 / 6) <= 0.07 for x in percents)
    return (int(bool(fraction_ok)) + int(percent_ok)) / 2, f"ułamek={'ok' if fraction_ok else 'NIE'} | procent={'ok' if percent_ok else 'NIE'}"

_T: list[Task] = [
    Task(key="mat-prawd-rzut", domain="matematyka", level=2, lang="pl", title="Matematyka: rzuty kostką",
         prompt=("Rzucamy dwiema kostkami. Jakie jest prawdopodobieństwo, że suma oczek wyniesie 7? "
                 "Podaj ułamek i procent. Format: `P = <ułamek> = <procent>%`."),
         max_tokens=350,
         evaluator=lambda t, _="": _dice_probability(t),
         expect="P = 1/6 ≈ 16,7% (6 sprzyjających z 36).")
]


def fill() -> None:
    register(_T)
