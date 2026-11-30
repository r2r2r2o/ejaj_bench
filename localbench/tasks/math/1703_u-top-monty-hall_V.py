# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=u-top-monty-hall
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""u-top-monty-hall — Probabilistyka: Monty Hall (zmiana czy pozostanie)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(key="u-top-monty-hall", domain="probabilistyka", level=5,
             title="Probabilistyka: Monty Hall (zmiana czy pozostanie)",
             prompt=(
                 "Trzy drzwi, samochód jest jednakowo prawdopodobny za każdymi. Wybierasz drzwi 1. "
                 "Prowadzący zna położenie samochodu, zawsze otwiera inne drzwi z kozą i "
                 "zawsze proponuje zmianę. Jeśli ma dwie możliwości, wybiera między nimi "
                 "równomiernie losowo. Otworzył drzwi 3 i proponuje zmianę na drzwi 2. "
                 "Jakie jest prawdopodobieństwo wygranej, jeśli ZMIENISZ wybór? Podaj w procentach. "
                 "Format: `P: <liczba>%`"
             ),
             max_tokens=400,
             evaluator=number_is(66.67, tol=0.05),
             expect="66,67% (2/3). Prowadzący nie otwiera drzwi losowo — jego wybór jest "
                    "uwarunkowany wiedzą, więc prawdopodobieństwo „skleja się” na pozostałych "
                    "drzwiach. Pozostanie daje 1/3 = 33,33%.",
             solution="P: 66.67%")
]


def fill() -> None:
    register(_T)
