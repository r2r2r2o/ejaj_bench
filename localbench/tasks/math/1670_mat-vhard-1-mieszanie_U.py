# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mat-vhard-1-mieszanie
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=reviewed_answerable
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""mat-vhard-1-mieszanie — Matematyka: mieszanie roztworów (ekstremalne)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(key="mat-vhard-1-mieszanie", domain="matematyka", level=6,
             title="Matematyka: mieszanie roztworów (ekstremalne)",
             prompt=("Masz 6 litrów roztworu 40%. Ile litrów czystej wody trzeba dolać, żeby "
                     "otrzymać roztwór 15%? Podaj liczbę litrów."),
             max_tokens=500,
             evaluator=number_is(10.0, tol=0.05),
             expect="10 litrów. Substancji jest 0,40 × 6 = 2,4 l (bez zmian). Ma to być 15% nowej "
                    "objętości: 2,4 / 0,15 = 16 l, więc dolać 16 − 6 = 10 l. Wynik 10 NIE "
                    "występuje w treści — nie da się go odczytać. Pułapka: liczenie procentu "
                    "od 6 l zamiast od nowej objętości (wtedy wychodzi 10,4 — błędnie).",
             solution="Ilość substancji: 0,40 × 6 = 2,4 l — nie zmienia się po dolaniu wody. "
                      "Nowa objętość V spełnia 2,4/V = 0,15, więc V = 16 l. Dolać 16 − 6 = 10 l.")
]


def fill() -> None:
    register(_T)
