# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wiedza-h-jednostki-ciśnienie
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=logika_rozumowanie
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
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
"""wiedza-h-jednostki-ciśnienie — Wiedza: jednostki ciśnienia (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wiedza-h-jednostki-ciśnienie", domain="wiedza", level=4, tags=["edge", "statyczna"],
             title="Wiedza: jednostki ciśnienia (hard)",
             prompt=(
                 'Jedna jednostka ciśnienia równa się stu tysiącom paskali i około 0,987 atmosfery — o jakiej jednostce mowa? Skąd biorą się różne jednostki ciśnienia i w jakiej dziedzinie używa się skali z przedrostkiem hekto?'
             ),
             max_tokens=500,
             evaluator=must_have([
                 ['bar', 'jednostka to bar', 'mowa o barze'],
                 ['100 000 pa', '100000 pa', '10^5 pa'],
                 ['0,987', 'atm'],
                 ['meteorolog', 'prognoz', 'pogod'],
             ]),
             solution=(
                 "1 bar = 100 000 Pa (10^5 Pa) ≈ 0,987 ATM, czyli prawie jedna ATMOSFERA. "
                 "Pochodzenie: PASKAL to jednostka SI (N/m²), a bar i atmosfera to jednostki "
                 "praktyczne z historii (ciśnienie powietrza na poziomie morza). Dziś w prognozie "
                 "POGODY używa się HEKTOPASKALI (hPa) — 1013 hPa to typowe ciśnienie, a barometry "
                 "pokazują właśnie hPa."
             ),
             expect="1 bar = 100 000 Pa ≈ 0,987 atm; hPa w meteorologii.")
]


def fill() -> None:
    register(_T)
