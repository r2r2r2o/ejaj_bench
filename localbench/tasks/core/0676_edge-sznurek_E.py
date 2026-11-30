# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=edge-sznurek
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=logika_rozumowanie
# answer_schema={"max_chars":1000,"typ":"string","wynik_pole":"wynik"}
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
"""edge-sznurek — Pułapka: cięcie sznurka

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _rope(text: str) -> tuple[float, str]:
    body = (text or "").lower()
    checks = {"10 kawałków": "10" in body, "9 cięć": re.search(r"\b9\b", body) is not None}
    return sum(checks.values()) / len(checks), " | ".join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())

_T: list[Task] = [
    Task(key="edge-sznurek", domain="logika", level=2, lang="pl", tags=["edge"],
         title="Pułapka: cięcie sznurka",
         prompt=("Masz 100-metrowy sznurek. Tniesz go co 10 metrów. Ile kawałków dostaniesz i ile cięć wykonasz? "
                 "Format: `Kawałki: A, Cięcia: B`."),
         max_tokens=250,
         evaluator=lambda t, _=(""): _rope(t),
         expect="Kawałki: 10, Cięcia: 9 (n kawałków wymaga n−1 cięć).")
]


def fill() -> None:
    register(_T)
