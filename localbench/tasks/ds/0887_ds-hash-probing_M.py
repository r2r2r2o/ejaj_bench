# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ds-hash-probing
# verifier_kind=structured
# execution_requirement=none
# capability_group=algorytmy_struktury_krypto
# answer_schema={"max_chars":2000,"typ":"number","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"number"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e7f6c011776e8db7
# leakage_clean=true
# leakage_shape=liczba
# === TASK-SPEC-V3 END ===
"""ds-hash-probing — Struktury: tablica mieszająca i liniowe próbkowanie

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="ds-hash-probing", domain="struktury_danych", level=3, lang="pl",
         title="Struktury: tablica mieszająca i liniowe próbkowanie",
         prompt=("Tablica rozmiaru 7, h(k) = k mod 7, kolizje przez liniowe próbkowanie. Wstawiasz kolejno "
                 "7, 14, 21. Ile ŁĄCZNIE prób (sondowań) wykonają te trzy wstawienia? "
                 "Format: `Próby: <liczba>`."),
         max_tokens=500,
         evaluator=has_num(6, 1e-9, ["prób", "prob", "sondow", "liniow"]),
         expect="Próby: 6 — 7→indeks 0 (1 próba), 14→0 zajęty, 1 (2), 21→0,1 zajęte, 2 (3).")
]


def fill() -> None:
    register(_T)
