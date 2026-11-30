# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=alg-v-lcs-pamiec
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
"""alg-v-lcs-pamiec — Algorytmy: najdłuższy wspólny podciąg na dużych danych

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="alg-v-lcs-pamiec", domain="algorytmy", level=5,
             tags=["statyczna"],
             title="Algorytmy: najdłuższy wspólny podciąg na dużych danych",
             prompt=(
                 "Porównujesz dwa ciągi po milion znaków i potrzebujesz jedynie DŁUGOŚCI "
                 "najdłuższego wspólnego podciągu — pełna macierz nie mieści się w pamięci. "
                 "Wyjaśnij, jak zredukować pamięć i czego wtedy nie odtworzysz."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["dwa wiersze", "dwa rzędy", "dwu wiersz", "poprzedni wiersz", "O(min"],
                 ["mniejsz", "krótsz", "krotsz", "min(n,m)", "krótszy ciąg"],
                 ["pamięć", "pamiec", "O(n)", "O(m)"],
                 ["nie odtworz", "nie zrekonstruuj", "bez rekonstrukcj", "trzeba zapisać",
                  "histori", "wstecz"],
                 ["hirschberg", "dziel i zwycięż", "rekurencyjn", "połow"],
             ]),
             solution=(
                 "Wystarczą DWA WIERSZE macierzy: bieżący i POPRZEDNI, bo przejście zależy tylko "
                 "od nich — pamięć spada z O(N·M) do O(MIN(N,M)), jeśli argumenty zamienimy tak, "
                 "by wymiar wiersza był KRÓTSZY. Cena: nie da się ODTWORZYĆ samego podciągu, bo "
                 "NIE ZAPISALIŚMY historii decyzji. Gdy potrzebna i długość, i treść — dzielimy "
                 "problem na połowy (HIRSCHBERG), licząc długości z obu stron i wybierając punkt "
                 "podziału; pamięć zostaje liniowa, a złożoność czasowa bez zmian."
             ),
             expect="""Dwa wiersze i O(min(n,m)) pamięci; rekonstrukcja wymaga Hirschberga.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: nie odtworz, nie zrekonstruuj, bez rekonstrukcj, trzeba zapisać, histori, wstecz.""")
]


def fill() -> None:
    register(_T)
