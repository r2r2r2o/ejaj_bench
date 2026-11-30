# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=pl-gramatyka-przypadki
# verifier_kind=consistency
# execution_requirement=none
# capability_group=jezyk_instrukcje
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
"""pl-gramatyka-przypadki — Przypadki: odmiana rzeczownika

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import contains_all, Task, register

_T: list[Task] = [
    Task(
        key="pl-gramatyka-przypadki", domain="polski", level=2,
        title="Przypadki: odmiana rzeczownika",
        prompt=(
            "Odmień rzeczownik `kot` przez przypadki (mianownik, dopełniacz, celownik, biernik, narzędnik, "
            "miejscownik, wołacz). Format: `M: ..., D: ..., C: ..., B: ..., N: ..., Ms: ..., W: ...`."
        ),
        max_tokens=250,
        evaluator=contains_all(["kot", "kota", "kotu", "kotem", "kocie"]),
        expect="kot, kota, kotu, kota, kotem, kocie, kocie",
    )
]


def fill() -> None:
    register(_T)
