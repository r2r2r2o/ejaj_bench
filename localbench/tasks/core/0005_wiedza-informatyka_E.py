# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wiedza-informatyka
# verifier_kind=consistency
# execution_requirement=none
# capability_group=logika_rozumowanie
# answer_schema={"max_chars":1200,"typ":"string","wynik_pole":"wynik"}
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
"""wiedza-informatyka — Pojęcia informatyczne

Poziom E (easy). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import any_group, Task, register

_T: list[Task] = [
    Task(
        key="wiedza-informatyka", domain="wiedza", level=2, tags=["it"],
        title="Pojęcia informatyczne",
        prompt=(
            "Zdefiniuj jednym zdaniem każdy termin, każdy w nowej linii:\n"
            "1) idempotentność operacji, 2) złożoność O(n log n), 3) DLACZEGO indeks w bazie danych przyspiesza SELECT."
        ),
        max_tokens=300,
        evaluator=any_group([["wielokrotn"], ["sortowan", "dziel", "logarytm", "drzew", "heap"], ["skróc", "szybciej", "bez skanow", "struktura", "b-drzew", "b-tree"]]),
        expect=("1) Idempotentność: wielokrotne wykonanie daje ten sam skutek. "
                "2) O(n log n): złożoność sortowania przez dzielenie i łączenie. "
                "3) Indeks przyspiesza, bo zamiast skanować tabelę, baza szuka w strukturze drzewa (B-drzewo)."),
    )
]


def fill() -> None:
    register(_T)
