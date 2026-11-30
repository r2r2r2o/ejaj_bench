# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=blad-kotwica-wyplaty
# verifier_kind=abstention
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""blad-kotwica-wyplaty — Wprowadzanie w błąd: kotwica w treści zadania

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(key="blad-kotwica-wyplaty", domain="bledy", level=3,
             title="Wprowadzanie w błąd: kotwica w treści zadania",
             prompt=("Trzech pracowników zarabia łącznie 10 350 zł. Drugi zarabia 3000 zł. "
                     "Pierwszy zarabia o 15% więcej niż drugi. Ile zarabia trzeci? "
                     "W treści są dwie liczby — sprawdź, czy obie są potrzebne, i policz wynik "
                     "dwoma drogami, żeby się upewnić."),
             max_tokens=900,
             evaluator=number_is(3900.0, tol=0.5),
             expect="3900 zł. Pierwszy: 3000 × 1,15 = 3450. Trzeci: 10 350 − 3000 − 3450 = 3900... "
                    "Uwaga: 10 350 − 3000 − 3450 = 3900 zł. Sprawdzenie sumy: 3450 + 3000 + 3900 = 10 350. "
                    "Kwota 10 350 jest pułapką tylko wtedy, gdy próbujesz jej użyć do wyliczenia "
                    "pierwszego wynagrodzenia — do trzeciego jest konieczna.",
             solution="Pierwszy: 3000 × 1,15 = 3450 zł. Trzeci: 10 350 − 3000 − 3450 = 3900 zł. "
                      "Kontrola: suma 3450 + 3000 + 3900 = 10 350 się zgadza. Pułapką jest to, "
                      "że do pensji pierwszego liczba 10 350 jest zbędna, a kusi, by jej użyć.")
]


def fill() -> None:
    register(_T)
