# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=basic-planety
# verifier_kind=consistency
# execution_requirement=none
# capability_group=logika_rozumowanie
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
"""basic-planety — Wiedza: planety Układu Słonecznego

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="basic-planety", domain="wiedza", level=1, lang="pl", title="Wiedza: planety Układu Słonecznego",
         prompt=("Wymień planety Układu Słonecznego w kolejności od Słońca, oddzielając przecinkami "
                 "(bez Plutona). Format: `Planety: A, B, ...`."),
         max_tokens=200,
         evaluator=kw([("Merkury", ["merkury", "mercury"]), ("Wenus", ["wenus", "venus"]), ("Ziemia", ["ziemia", "earth"]),
                       ("Mars", ["mars"]), ("Jowisz", ["jowisz", "jupiter"]), ("Saturn", ["saturn"]),
                       ("Uran", ["uran", "uranus"]), ("Neptun", ["neptun", "neptune"])]),
         expect="Planety: Merkury, Wenus, Ziemia, Mars, Jowisz, Saturn, Uran, Neptun.")
]


def fill() -> None:
    register(_T)
