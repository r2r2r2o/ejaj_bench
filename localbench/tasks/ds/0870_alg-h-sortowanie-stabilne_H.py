# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=alg-h-sortowanie-stabilne
# verifier_kind=rubric_judge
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""alg-h-sortowanie-stabilne — Algorytmy: stabilność sortowania w praktyce

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="alg-h-sortowanie-stabilne", domain="algorytmy", level=4,
             tags=["edge", "statyczna"],
             title="Algorytmy: stabilność sortowania w praktyce",
             prompt=(
                 "Sortujesz listę rekordów po jednym polu, a potem wynik sortujesz po drugim. "
                 "Okazuje się, że pierwsze sortowanie przestało mieć znaczenie. Wyjaśnij dlaczego "
                 "i wskaż, którego algorytmu użyć, by zachować oba porządki. Podaj nazwy."
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["stabiln", "stabilność"],
                 ["zachowuje kolejność", "zachowana", "remis", "równych", "rownych"],
                 ["merge", "scalanie", "timsort", "insertion", "wstawianie"],
                 ["quick", "szybkie", "heapsort", "kopcowanie", "niestabiln"],
             ]),
             solution=(
                 "To kwestia STABILNOŚCI sortowania. Algorytm stabilny zachowuje pierwotną "
                 "kolejność elementów o RÓWNYCH kluczach, więc drugie sortowanie nie niszczy "
                 "pierwszego porządku. SORTOWANIE PRZEZ SCALANIE (merge sort), wstawianie "
                 "(insertion sort) i Timsort są stabilne. QUICKSORT i HEAPSORT są NIESTABILNE — "
                 "przy równych kluczach mogą przestawić elementy dowolnie."
             ),
             expect="""Stabilność rozstrzyga; merge sort/Timsort stabilne, quicksort niestabilny.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: zachowuje kolejność, zachowana, remis, równych, rownych.""")
]


def fill() -> None:
    register(_T)
