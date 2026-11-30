# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wiedza-stolice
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""wiedza-stolice — Stolice państw (4 fakty)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import keyed_pairs, Task, register

_T: list[Task] = [
    Task(
        key="wiedza-stolice", domain="wiedza", level=1,
        title="Stolice państw (4 fakty)",
        prompt=(
            "Podaj stolice następujących państw: Australia, Kanada, Brazylia, Indie.\n"
            "Format: dokładnie cztery linie, każda `Państwo: stolica`."
        ),
        max_tokens=200,
        # WADA #78 (ocena zewnętrzna, core.py:19-27): `any_group` dawała 1.0
        # za odpowiedź przypisującą KAŻDĄ stolicę do złego państwa. Teraz
        # oceniamy relację klucz→wartość, nie obecność słów.
        evaluator=keyed_pairs([
            (["australia"], ["canberra"]),
            (["kanada", "canada"], ["ottawa"]),
            (["brazylia", "brasil", "brazil"], ["brasilia"]),
            (["indie", "india"], ["new delhi", "delhi"]),
        ]),
        expect="Australia: Canberra\nKanada: Ottawa\nBrazylia: Brasília\nIndie: New Delhi",
    )
]


def fill() -> None:
    register(_T)
