# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=stat-hard-3-wartosc-oczekiwana
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":1800,"typ":"string","wynik_pole":"wynik"}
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
"""stat-hard-3-wartosc-oczekiwana — Statystyka: wartość oczekiwana gry (bardzo trudne)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.tasks import number_is, Task, register
from localbench.tasks._internal.single_answer import single_answer

# „Strata 1,67 zł” / „tracisz średnio 1,67 zł” to wygrana netto −1,67 zł.
_LOSS = re.compile(r'\b((?:strat[aąy]|tracisz|traci(?:my|sz)?)\s*(?:średnio\s*|wynosi\s*|to\s*|około\s*|ok\.\s*|~\s*|≈\s*)*)'
                   r'(?=\d)', re.I)


def _signed_loss(text: str) -> str:
    return _LOSS.sub(r'\1-', text)


_T: list[Task] = [
    Task(key="stat-hard-3-wartosc-oczekiwana", domain="statystyka", level=5,
             title="Statystyka: wartość oczekiwana gry (bardzo trudne)",
             prompt=("Gra: płacisz 10 zł, rzucasz kostką. Wypłata to 50 zł przy szóstce, 0 zł "
                     "w pozostałych przypadkach. Jaka jest oczekiwana wygrana netto na jedną grę "
                     "(w złotych, może być ujemna)?"),
             max_tokens=450,
             evaluator=single_answer(number_is(-1.6666667, tol=0.05), normalize=_signed_loss),
             expect="−1,67 zł. Wartość oczekiwana wypłaty: (1/6)·50 = 8,33 zł. Koszt 10 zł, więc "
                    "netto 8,33 − 10 = −1,67 zł. Pułapka: myślenie „50 zł to dużo” bez ważenia "
                    "prawdopodobieństwem.",
             solution="E[wypłata] = (1/6)·50 + (5/6)·0 = 8,33 zł. Koszt gry 10 zł, więc "
                      "E[netto] = 8,33 − 10 = −1,67 zł na grę. Gra jest nieopłacalna — tracisz "
                      "średnio 1,67 zł przy każdym rzucie.")
]


def fill() -> None:
    register(_T)
