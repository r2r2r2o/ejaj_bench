# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rx-u-równoważność-automatow
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=web_api_formaty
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
"""rx-u-równoważność-automatow — Regex: dlaczego dwa silniki dają różne wyniki

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="rx-u-równoważność-automatow", domain="regex", level=6,
             title="Regex: dlaczego dwa silniki dają różne wyniki",
             prompt=(
                 "Ten sam wzorzec i ten sam tekst dają różne dopasowania w dwóch bibliotekach. "
                 "Opisz przyczyny wynikające z budowy silników."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["cofani", "backtracking", "zachłann"],
                 ["automat", "deterministyczn", "nfa", "dfa"],
                 ["lewa", "najdłuższ", "pierwsz", "zachłann"],
                 ["dialekt", "składni", "rozszerzen", "wariant"],
                 ["uni", "unicode", "ascii", "kodowan"],
                 ["kotwic", "flag", "tryb", "opcj"],
             ]),
             solution=(
                 "Pierwsza różnica to budowa silnika: jedne używają COFANIA (backtracking) i "
                 "zwracają pierwsze dopasowanie w kolejności prób, inne przetwarzają tekst "
                 "AUTOMATEM w czasie liniowym i mogą zwrócić inny, równoważnie poprawny fragment. "
                 "Druga: kierunek przeglądania — od LEWEJ strony pada inna decyzja o tym, co jest "
                 "NAJDŁUŻSZYM dopasowaniem. Trzecia: DIALEKT i dostępne ROZSZERZENIA składni "
                 "(grup atomowych, lookbehind) — biblioteka, która ich nie zna, potraktuje je "
                 "dosłownie. Czwarta: obsługa UNICODE i klasy znaków — ASCII kontra pełny zbiór "
                 "zmienia wynik dla liter spoza podstawowego zakresu. Piąta: KOTWICE, flagi i tryby "
                 "mają różne nazwy i różne domyślne wartości."
             ),
             expect="""Backtracking vs automat, kierunek, dialekt, Unicode, flagi.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: lewa, najdłuższ, pierwsz, zachłann.""")
]


def fill() -> None:
    register(_T)
