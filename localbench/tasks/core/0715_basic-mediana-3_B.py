# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=basic-mediana-3
# verifier_kind=structured
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":600,"typ":"number","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"number"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=7902699be42c8a8e
# leakage_clean=true
# leakage_shape=liczba
# === TASK-SPEC-V3 END ===
"""basic-mediana-3 — Statystyka: mediana (banalne)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="basic-mediana-3", domain="statystyka", level=1, lang="pl", title="Statystyka: mediana (banalne)",
         # 4 elementy, nie 3: przy nieparzystej liczbie elementów mediana ZAWSZE jest jedną
         # z liczb podanych w treści, więc odpowiedź byłaby widoczna bez liczenia.
         prompt="Mediana zbioru 2, 5, 9, 14 wynosi? Format: `Mediana: <liczba>`.",
         max_tokens=150, evaluator=has_num(7, 1e-9, ["mediana", "7"]), expect="Mediana: 7.")
]


def fill() -> None:
    register(_T)
