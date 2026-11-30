# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=v-top-bayes-medyczny
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":1600,"typ":"string","wynik_pole":"wynik"}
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
"""v-top-bayes-medyczny — Statystyka: test medyczny o czułości 99%

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(key="v-top-bayes-medyczny", domain="statystyka", level=5,
             title="Statystyka: test medyczny o czułości 99%",
             prompt=(
                 "Chorobę ma 0,1% populacji. Test ma czułość 99% (wykrywa chorobę u chorych) "
                 "i swoistość 99% (daje negatyw u zdrowych). Pacjent z dodatnim wynikiem — jakie jest "
                 "prawdopodobieństwo, że naprawdę jest chory? Podaj w procentach. "
                 "Format: `P: <liczba>%`"
             ),
             max_tokens=400,
             evaluator=number_is(9.02, tol=0.05),
             expect="≈9,02%. Na 100 000 osób: 100 chorych, z tego 99 wykrytych; 99 900 zdrowych, "
                    "z tego 999 fałszywych alarmów. 99/(99+999) ≈ 0,0902. Pułapka: 99% to czułość "
                    "testu, nie prawdopodobieństwo choroby.",
             solution="P: 9.02%")
]


def fill() -> None:
    register(_T)
