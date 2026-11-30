# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ds-stos-kolejka
# verifier_kind=consistency
# execution_requirement=none
# capability_group=algorytmy_struktury_krypto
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
"""ds-stos-kolejka — Struktury: stos vs kolejka (banalne)

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import kw

_T: list[Task] = [
    Task(key="ds-stos-kolejka", domain="struktury_danych", level=1, lang="pl",
         title="Struktury: stos vs kolejka (banalne)",
         prompt=("Czym różni się stos od kolejki? Podaj zasadę (LIFO/FIFO) i po jednym przykładzie "
                 "zastosowania dla każdej struktury."),
         max_tokens=650,
         evaluator=kw([("stos LIFO", ["lifo", "last in", "ostatni na wejściu", "ostatni na wejsciu",
                                      "ostatni wchodzi"]),
                       ("kolejka FIFO", ["fifo", "first in", "pierwszy na wejściu", "pierwszy wchodzi"]),
                       ("przykłady", ["undo", "cofnij", "historia", "nawias", "rekurencj", "call stack",
                                      "drukark", "kolejk", "bufor", "bfs", "wszerz", "dfs"])]),
         expect="Stos jest LIFO (np. undo / rekurencja), kolejka FIFO (np. bufor wydruku / BFS).")
]


def fill() -> None:
    register(_T)
