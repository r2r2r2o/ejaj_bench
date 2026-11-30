# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=stat-hard-4-rozklad-dwumianowy
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":1800,"typ":"string","wynik_pole":"wynik"}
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
"""stat-hard-4-rozklad-dwumianowy — Statystyka: prawdopodobieństwo co najmniej jednego sukcesu

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(key="stat-hard-4-rozklad-dwumianowy", domain="statystyka", level=5,
             title="Statystyka: prawdopodobieństwo co najmniej jednego sukcesu",
             prompt=("Rzucasz kostką 10 razy. Jakie jest prawdopodobieństwo, że co najmniej raz "
                     "wypadnie szóstka? Podaj wynik w procentach z dokładnością do 0,1 p.p."),
             max_tokens=450,
             evaluator=number_is(83.8, tol=0.4),
             expect="≈83,8%. Łatwiej liczyć dopełnienie: (5/6)^10 ≈ 0,1615, więc 1 − 0,1615 "
                    "= 0,8385 → 83,8%. Pułapka: 10 × (1/6) = 166% — prawdopodobieństwo nie może "
                    "przekroczyć 100%, a suma zdarzeń się podwójnie liczy.",
             solution="P(co najmniej jedna szóstka) = 1 − P(zero szóstek) = 1 − (5/6)^10 "
                      "= 1 − 0,16151 = 0,8385 → 83,8%. Nie wolno sumować 10·(1/6), bo zdarzenia "
                      "się nakładają.")
]


def fill() -> None:
    register(_T)
