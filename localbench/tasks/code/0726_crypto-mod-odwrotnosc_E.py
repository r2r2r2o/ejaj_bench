# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=crypto-mod-odwrotnosc
# verifier_kind=consistency
# execution_requirement=none
# capability_group=algorytmy_struktury_krypto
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
"""crypto-mod-odwrotnosc — Kryptografia: element odwrotny modulo m

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _modinv(text: str) -> tuple[float, str]:
    """F0462: akceptuje KAŻDE d spełniające kongruencję 3·d ≡ 1 (mod 40).

    Prompt nie podaje zakresu — 27 i 67 (i każde 27+40k) są poprawne.
    """
    body = text or ""
    if len(body.strip()) < 2:
        return 0.0, "pusta odpowiedź"
    m = re.search(r"\bd\s*=\s*(-?\d+)", body.lower())
    if not m:
        return 0.0, "brak przypisania d = <liczba>"
    d = int(m.group(1))
    ok = (3 * d) % 40 == 1
    return (1.0 if ok else 0.0), f"d={d}: 3d mod 40 = {(3 * d) % 40} {'ok' if ok else 'NIE'}"

_T: list[Task] = [
    Task(key="crypto-mod-odwrotnosc", domain="kryptografia", level=2, lang="pl",
         title="Kryptografia: element odwrotny modulo m",
         prompt=("Znajdź odwrotność modularną 3 modulo 40, czyli d takie, że 3·d ≡ 1 (mod 40). "
                 "Format: `d = <liczba>`."),
         max_tokens=350,
         evaluator=lambda t, _=(""): _modinv(t),
         expect="d = 27 (3·27 = 81 = 2·40 + 1).")
]


def fill() -> None:
    register(_T)
