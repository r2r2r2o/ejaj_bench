# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=v-top-macierz-fibonacci
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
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
"""v-top-macierz-fibonacci — Macierze: 100. potęga macierzy Fibonacciego

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import number_is, Task, register
from localbench.tasks._internal.single_answer import single_answer

_T: list[Task] = [
    Task(key="v-top-macierz-fibonacci", domain="macierze", level=5,
             title="Macierze: 100. potęga macierzy Fibonacciego",
             prompt=(
                 "Dana jest macierz A = [[1, 1], [1, 0]].\n"
                 "Oblicz A^100 i podaj element w lewym górnym rogu (wiersz 1, kolumna 1).\n"
                 "Odpowiedz samą liczbą."
             ),
             max_tokens=600,
             kind="text",
             evaluator=single_answer(number_is(573147844013817084101)),  # karta 146 core-v1
             tags=["macierze", "potegowanie", "fibonacci"],
             expect="573147844013817084101 = F(101). A^n = [[F(n+1), F(n)], [F(n), F(n-1)]], "
                    "więc lewy górny róg A^100 to F(101). Pułapka: ręczne mnożenie 100 razy "
                    "albo podanie F(100) = 354224848179261915075 (to element [0][1]). "
                    "Poprawna droga: szybkie potęgowanie macierzy (O(log n)).",
             # `solution` zadania tekstowego = wzorcowa ODPOWIEDŹ, nie kod
             # (kod w tym polu psułby audyt: kompiluje się jako Python, więc
             #  audyt traktowałby go jak zadanie kodowe i wymagał bloku kodu).
             solution="573147844013817084101")
]


def fill() -> None:
    register(_T)
