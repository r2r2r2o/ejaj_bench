# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=alg-u-union-find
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
"""alg-u-union-find — Algorytmy: spójność zbiorów przy milionach operacji

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="alg-u-union-find", domain="algorytmy", level=6,
             tags=["statyczna"],
             title="Algorytmy: spójność zbiorów przy milionach operacji",
             prompt=(
                 "Potrzebujesz szybko łączyć zbiory i sprawdzać, czy dwa elementy są w tym samym. "
                 "Opisz strukturę, obie optymalizacje i uzyskaną amortyzowaną złożoność. Podaj jej "
                 "nazwę funkcyjną."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["find", "union", "rozłączne", "rozlaczne", "disjoint"],
                 ["kompresj", "kompresja ścieżek", "spłaszcz", "splaszcz", "path compression"],
                 ["rang", "rank", "rozmiar", "union by size", "mniejsz do większ"],
                 ["odwrotn", "inverse ackermann", "alfa", "α(n)", "prawie stał"],
                 ["amortyz", "amortyzowan", "łącznie", "lacznie"],
             ]),
             solution=(
                 "Struktura to zbiory ROZŁĄCZNE z operacjami FIND i UNION. Optymalizacja pierwsza: "
                 "KOMPRESJA ŚCIEŻEK — po znalezieniu korzenia przepinamy po drodze wszystkie "
                 "węzły bezpośrednio do niego. Druga: UNION BY RANK (albo ROZMIAR) — mniejsze "
                 "drzewo podpinamy pod większe, więc wysokość nie rośnie liniowo. Razem dają "
                 "amortyzowaną złożoność O(α(N)) — ODWROTNA FUNKCJA ACKERMANNA, w praktyce "
                 "PRAWIE STAŁA (poniżej 5 dla dowolnych realnych danych)."
             ),
             expect="Find/union, kompresja ścieżek i union by rank; O(α(n)) amortyzowane.")
]


def fill() -> None:
    register(_T)
