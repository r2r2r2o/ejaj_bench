# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wiedza-daty
# verifier_kind=consistency
# execution_requirement=none
# capability_group=logika_rozumowanie
# answer_schema={"max_chars":600,"typ":"string","wynik_pole":"wynik"}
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
"""wiedza-daty — Daty historyczne (3 fakty)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import ordered_years, Task, register

_T: list[Task] = [
    Task(
        key="wiedza-daty", domain="wiedza", level=1,
        title="Daty historyczne (3 fakty)",
        prompt=(
            "Podaj same liczby, każdą w nowej linii, bez komentarza:\n"
            "1) Rok przystąpienia Polski do Unii Europejskiej.\n"
            "2) Rok upadku muru berlińskiego.\n"
            "3) Rok lądowania człowieka na Księżycu."
        ),
        max_tokens=150,
        # WADA #79 (ocena zewnętrzna, core.py:28-36): `any_group` dawała 1.0
        # za lata w DOWOLNEJ kolejności (np. odwrócone 1969/1989/2004).
        evaluator=ordered_years(["2004", "1989", "1969"]),
        expect="2004\n1989\n1969",
    )
]


def fill() -> None:
    register(_T)
