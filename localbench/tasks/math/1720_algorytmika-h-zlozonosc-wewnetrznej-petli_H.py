# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=algorytmika-h-zlozonosc-wewnetrznej-petli
# verifier_kind=rubric_judge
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""algorytmika-h-zlozonosc-wewnetrznej-petli — Algorytmika: ile naprawdę kosztuje ta podwójna pętla (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="algorytmika-h-zlozonosc-wewnetrznej-petli", domain="algorytmika", level=4,
             tags=["edge"],
             title="Algorytmika: ile naprawdę kosztuje ta podwójna pętla (H)",
             prompt=(
                 "Funkcja ma pętlę `for i in range(n)` i w środku pętlę `for j in range(i)`. "
                 "Kolega mówi „to O(n²), więc dla n = 1 000 000 będzie za wolne”. Drugi mówi, że "
                 "to tylko pół miliona operacji. Kto ma rację — i jak to policzyć bez zgadywania?"
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["n(n-1)/2", "n(n − 1)/2", "n * (n-1) / 2", "n²/2", "n^2/2", "suma", "szereg arytmetyczn"],
                 ["rzędu", "rzedu", "ta sama klasa", "klasa złożoności", "klasa zlozonosci", "o(n²)", "o(n^2)"],
                 ["1000000000000", "10^12", "bilion", "500 miliard", "5·10^11", "5e11", "5 * 10^11"],
                 ["pół miliona", "pol miliona", "500 000", "500000", "milion"],
                 ["stał", "stal", "czynnik", "stała multiplikatywn", "stała multiplikatywn", "dwukrot", "nie zmienia rzędu"],
             ]),
             solution=(
                 "Liczba wykonanych obrotów to 0 + 1 + … + (n−1) = n(n−1)/2, czyli w przybliżeniu "
                 "n²/2. Dla n = 1 000 000 dostajemy około 5·10^11 (500 MILIARDÓW) operacji, a nie "
                 "pół MILIONA — to drugi kolega pomylił się o sześć rzędów wielkości. Oba zdania "
                 "są jednak częściowo prawdziwe: złożoność to O(n²), bo czynnik 1/2 to STAŁA "
                 "MULTIPLIKATYWNA, która nie zmienia KLASY ZŁOŻONOŚCI (o tym mówi notacja O), ale "
                 "zmienia realny czas — stała jest ważna, gdy porównujemy dwa algorytmy tej samej "
                 "klasy. Poprawna metoda: policzyć SUMĘ po wszystkich obrotach (szereg "
                 "arytmetyczny), a nie liczyć obrotów jednej pętli. Wniosek: dla miliona elementów "
                 "to 10^12/2 operacji — za wolno praktycznie, a powód jest ilościowy, nie "
                 "jakościowy."
             ),
             expect="n(n−1)/2 ≈ n²/2 = ~5·10^11 dla miliona; klasa O(n²) bez zmian, ale stała 1/2 "
                    "ma znaczenie praktyczne.")
]


def fill() -> None:
    register(_T)
