# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=debug-h-blad-w-warunku
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_python_dane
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
"""debug-h-blad-w-warunku — Debug: warunek zawsze prawdziwy (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="debug-h-blad-w-warunku", domain="debug", level=4, tags=["edge", "statyczna"],
             title="Debug: warunek zawsze prawdziwy (hard)",
             prompt=(
                 "Funkcja zwraca wynik dla wszystkich elementów, choć miała filtrować. W kodzie "
                 "jest `if x >= 0 or x <= 10`. Co jest źle i jak formułować takie warunki?"
             ),
             max_tokens=500,
             evaluator=must_have([
                 ["zawsze prawdziw", "zawsze prawdziwy", "tautolog", "zawsze spełnion", "zawsze spelnion"],
                 # `i` USUNIĘTE: jednoliterowy spójnik trafiał w KAŻDE zdanie
                 # („kontekstu i od wymagań” — 8/8 próbek śmieci). Zostaje `and`,
                 # bo to konkretna konstrukcja, której zadanie dotyczy.
                 ["and", "koniunkcj", "spójnik", "spojnik"],
                 ["zakres", "przedział", "przedzial", "od do", "dolna i górna"],
                 ["negacj", "zanegowan", "poza zakresem", "poza przedzialem", "warunek odwrot"],
             ]),
             solution=(
                 "Warunek `x >= 0 or x <= 10` jest TAUTOLOGIĄ — każda liczba spełnia jedną z "
                 "części, więc `if` jest ZAWSZE PRAWDZIWY. Do sprawdzania, czy wartość mieści "
                 "się w PRZEDZIALE, potrzebna jest KONIUNKCJA (`and`): `0 <= x <= 10`. Jeśli "
                 "chcesz wykluczyć zakres, użyj NEGACJI: `x < 0 or x > 10`."
             ),
             expect="""`or` zamiast `and` daje tautologię; przedział wymaga koniunkcji.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: negacj, zanegowan, poza zakresem, poza przedzialem, warunek odwrot.""")
]


def fill() -> None:
    register(_T)
