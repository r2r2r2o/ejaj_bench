# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rozum-pulapka-wiek
# verifier_kind=consistency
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
"""rozum-pulapka-wiek — Rozumowanie: pułapka wieku (trudne)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register

_T: list[Task] = [
    Task(key="rozum-pulapka-wiek", domain="rozumowanie", level=4,
             title="Rozumowanie: pułapka wieku (trudne)",
             prompt=("Mama jest 4 razy starsza od córki. Za 20 lat będzie od niej 2 razy starsza. "
                     "Ile lat ma córka TERAZ? Uwaga: odpowiedź „5” jest pułapką — sprawdź, "
                     "jakie równanie naprawdę wynika z treści."),
             max_tokens=700,
             evaluator=number_is(10.0, tol=0.01),
             expect="Córka ma 10 lat. Równanie: m = 4c oraz m + 20 = 2(c + 20). Po podstawieniu "
                    "4c + 20 = 2c + 40 → 2c = 20 → c = 10, m = 40. Sprawdzenie: za 20 lat 60 i 30 — "
                    "zgadza się. Dla c = 5 otrzymalibyśmy po 20 latach 40 i 25, a to nie jest stosunek 2:1.",
             solution="m = 4c i m + 20 = 2(c + 20), więc 4c + 20 = 2c + 40, czyli c = 10. "
                      "Córka ma 10 lat, mama 40; za 20 lat 60 i 30 — dokładnie dwa razy. "
                      "Dla 5 lat córki mama miałaby teraz 20, a za 20 lat 40 i 25 — nie dwa razy.")
]


def fill() -> None:
    register(_T)
