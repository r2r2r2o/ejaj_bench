# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=alg-h-pamiec-quicksort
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
"""alg-h-pamiec-quicksort — Algorytmy: quicksort bez rekurencji ogonowej

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="alg-h-pamiec-quicksort", domain="algorytmy", level=4,
             tags=["edge", "statyczna"],
             title="Algorytmy: quicksort bez rekurencji ogonowej",
             prompt=(
                 "Implementacja sortowania szybkiego na tablicy 10 mln elementów kończy się "
                 "przepełnieniem stosu, choć teoretycznie głębokość rekurencji powinna być "
                 "logarytmiczna. Wyjaśnij, kiedy głębokość wymyka się spod kontroli i jak to "
                 "naprawić, nie zmieniając algorytmu."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["najgorszym", "pesymistyczn", "zły pivot", "zly pivot", "niezbalansowan"],
                 ["n-1", "liniow", "O(n)", "posortowan"],
                 ["rekurencj", "ogonow", "tail"],
                 ["mniejsz", "krótsz", "krotsz", "pierwsz", "od ogona"],
                 ["stos", "stack", "log(n)", "logarytm"],
             ]),
             solution=(
                 "Głębokość jest logarytmiczna tylko PRZY ZBALANSOWANYM podziale. Przy ZŁYM "
                 "wyborze pivota (np. pierwszy element w danych POSORTOWANYCH) podział jest "
                 "skrajnie NIEZBALANSOWANY: rekurencja schodzi N-1 poziomów, czyli LI NIOWO — "
                 "i to zapełnia STOS. Naprawa bez zmiany algorytmu: rekurencja OGONOWA na "
                 "MNIEJSZEJ części, a większą obsłużyć iteracyjnie — wtedy głębokość jest "
                 "ograniczona przez LOG(N) niezależnie od jakości podziału."
             ),
             expect="""Niezbalansowany podział daje N-1 poziomów; rekurencja na mniejszej części.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: stos, stack, log(n), logarytm.""")
]


def fill() -> None:
    register(_T)
