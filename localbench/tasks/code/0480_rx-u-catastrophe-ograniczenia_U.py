# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rx-u-catastrophe-ograniczenia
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
"""rx-u-catastrophe-ograniczenia — Regex: bezpieczne walidowanie tekstu użytkownika

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="rx-u-catastrophe-ograniczenia", domain="regex", level=6,
             title="Regex: bezpieczne walidowanie tekstu użytkownika",
             prompt=(
                 "Walidator działa na danych od użytkownika, a serwer nie może pozwolić sobie na "
                 "zawieszenie. Opisz, jak zaprojektować sprawdzenie odporne na złośliwe wejście."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["długoś", "limit", "maksymaln", "obetnij"],
                 ["czas", "timeout", "limit czasu", "przerwij"],
                 ["złożonoś", "liniow", "linear"],
                 ["zakazany", "negowana klasa", "bez zagnieżdż"],
                 ["przestrzeń", "backtrack", "cofania"],
                 ["bibliotek", "silnik", "re2", "bez backtracingu"],
             ]),
             solution=(
                 "Pierwsza warstwa to DŁUGOŚĆ: obcięcie wejścia do sensownego maksimum od razu "
                 "ogranicza przestrzeń poszukiwań. Druga to CZAS — limit wykonania dopasowania, "
                 "który przerywa pracę zamiast wieszać wątek. Trzecia, najważniejsza, to sam "
                 "wzorzec: bez ZAGNIEŻDŻONYCH kwantyfikatorów, z NEGOWANYMI klasami zamiast "
                 "kropki, o ZŁOŻONOŚCI liniowej. Czwarta: użyć silnika BEZ cofania (RE2-owe), gdzie "
                 "katastrofalny BACKTRACKING jest niemożliwy z definicji. Regex nie jest też "
                 "właściwym narzędziem do parsowania struktur — dla nich lepszy parsowany format."
             ),
             expect="""Limit długości i czasu, wzorzec liniowy, silnik bez backtrackingu.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: zakazany, negowana klasa, bez zagnieżdż.""")
]


def fill() -> None:
    register(_T)
