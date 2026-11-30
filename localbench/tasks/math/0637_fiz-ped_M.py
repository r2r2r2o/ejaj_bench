# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=fiz-ped
# verifier_kind=structured
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":2000,"typ":"number","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"number"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=6b86b273ff34fce1
# leakage_clean=true
# leakage_shape=liczba
# === TASK-SPEC-V3 END ===
"""fiz-ped — Fizyka: pęd i zderzenie

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="fiz-ped", domain="fizyka", level=3, lang="pl", title="Fizyka: pęd i zderzenie",
         prompt=("Ciało 2 kg z 3 m/s zderza się niesprężyście z ciałem 4 kg w spoczynku (zlepiają się). "
                 "Jaka jest prędkość po zderzeniu? Format: `v = <liczba> m/s`."),
         max_tokens=700,
         evaluator=has_num(1, 0.01, ["m/s", "pęd", "ped", "1"]),
         expect="v = 1 m/s (2·3 = 6 kg·m/s; m = 6 kg).")
]


def fill() -> None:
    register(_T)
